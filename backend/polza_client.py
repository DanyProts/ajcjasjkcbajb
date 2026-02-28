"""Клиент для работы с LLM API (Polza AI, OpenRouter и др.)."""

from __future__ import annotations

import logging
from typing import Any

import httpx

from config import get_llm_provider_host, get_llm_api_token

logger = logging.getLogger(__name__)


def call_llm_api(
    messages: list[dict[str, str]],
    *,
    model: str = "openai/gpt-4o-mini",
    temperature: float = 0.7,
    response_format: dict[str, str] | None = None,
    provider_host: str | None = None,
    api_token: str | None = None,
) -> dict[str, Any]:
    """
    Универсальный вызов LLM API (OpenAI-совместимый формат).
    
    Поддерживает различные провайдеры:
    - Polza AI (https://polza.ai)
    - OpenRouter (https://openrouter.ai)
    - OpenAI (https://api.openai.com)
    - Любой другой OpenAI-совместимый API
    
    Args:
        messages: Список сообщений в формате OpenAI
        model: Название модели
        temperature: Температура генерации (0.0-2.0)
        response_format: Формат ответа, например {"type": "json_object"}
        provider_host: Хост провайдера (если None, берется из .env)
        api_token: API токен (если None, берется из .env)
    
    Returns:
        Ответ API в формате OpenAI
    """
    # Используем переданные параметры или fallback на .env
    if provider_host is None:
        provider_host = get_llm_provider_host()
    else:
        provider_host = provider_host.rstrip('/')
    
    if api_token is None:
        api_token = get_llm_api_token()
    
    # Формируем полный URL
    api_url = f"{provider_host}/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json",
    }
    
    # Для OpenRouter добавляем дополнительные заголовки
    if "openrouter.ai" in provider_host.lower():
        headers["HTTP-Referer"] = "https://github.com/vk-channel-analysis"
        headers["X-Title"] = "VK Channel Analysis"
    
    payload: dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    if response_format:
        payload["response_format"] = response_format

    logger.debug("LLM API request: provider=%s, model=%s, messages=%d", 
                 provider_host, model, len(messages))
    
    with httpx.Client(timeout=120.0) as client:
        resp = client.post(api_url, headers=headers, json=payload)
    
    if resp.status_code not in (200, 201):
        logger.error("LLM API error %d: %s", resp.status_code, resp.text)
        raise RuntimeError(f"LLM API error {resp.status_code}: {resp.text}")
    
    return resp.json()


# Alias для обратной совместимости
call_polza_ai = call_llm_api
