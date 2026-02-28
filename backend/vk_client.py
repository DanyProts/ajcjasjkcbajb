"""Обёртка над VK API с ретраями и rate-limit."""

from __future__ import annotations

import logging
import time
from typing import Any

import httpx

from config import get_vk_token, get_vk_api_base, get_vk_api_version

logger = logging.getLogger(__name__)

# Константы
MAX_RETRIES = 5
BASE_DELAY = 0.35
RATE_LIMIT_DELAY = 1.0
TIMEOUT = 30.0


class VkApiError(Exception):
    """Ошибка VK API."""

    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"VK API error {code}: {message}")


def call_vk_api(
    method: str,
    params: dict[str, Any] | None = None,
    *,
    access_token: str | None = None,
) -> dict:
    """Вызов метода VK API с ретраями."""
    base_url = get_vk_api_base()
    token = access_token or get_vk_token()
    version = get_vk_api_version()

    url = f"{base_url}/{method}"
    payload: dict[str, Any] = {**(params or {}), "access_token": token, "v": version}

    last_exc: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        if attempt > 1:
            time.sleep(BASE_DELAY * attempt)
        else:
            time.sleep(BASE_DELAY)

        try:
            logger.debug("VK API %s attempt=%d", method, attempt)
            with httpx.Client(timeout=TIMEOUT) as client:
                resp = client.post(url, data=payload)
            resp.raise_for_status()
            data = resp.json()
        except httpx.HTTPError as exc:
            logger.warning("HTTP error on %s: %s", method, exc)
            last_exc = exc
            continue

        if "error" in data:
            err = data["error"]
            code = err.get("error_code", 0)
            msg = err.get("error_msg", "unknown")
            logger.warning("VK error %d on %s: %s", code, method, msg)

            if code == 6:  # Too many requests
                time.sleep(RATE_LIMIT_DELAY * attempt)
                continue
            if code == 14:  # Captcha
                raise VkApiError(code, msg)

            last_exc = VkApiError(code, msg)
            continue

        return data.get("response", data)

    raise last_exc or RuntimeError(f"VK API {method}: all retries exhausted")


def get_group_info(group_id: str, *, extended: bool = False, vk_token: str | None = None) -> dict:
    """Получение информации о сообществе VK."""
    params: dict[str, Any] = {"group_id": group_id}
    if extended:
        params["fields"] = (
            "description,members_count,status,activity,"
            "photo_200,is_closed,type"
        )
    resp = call_vk_api("groups.getById", params, access_token=vk_token)
    if isinstance(resp, dict) and "groups" in resp:
        return resp["groups"][0]
    if isinstance(resp, list):
        return resp[0]
    return resp
