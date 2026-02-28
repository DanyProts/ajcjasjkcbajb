"""Конфигурация для Pipeline 2 из переменных окружения."""

import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv

# Загрузка .env файла
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)


@lru_cache()
def get_vk_token() -> str:
    """Возвращает токен VK API."""
    token = os.getenv("VK_TOKEN")
    if not token:
        raise ValueError("VK_TOKEN not set in .env")
    return token


@lru_cache()
def get_vk_api_base() -> str:
    """Возвращает базовый URL VK API."""
    return os.getenv("VK_API_BASE", "https://api.vk.com/method")


@lru_cache()
def get_vk_api_version() -> str:
    """Возвращает версию VK API."""
    return os.getenv("VK_API_VERSION", "5.131")


@lru_cache()
def get_llm_provider_host() -> str:
    """Возвращает хост провайдера LLM."""
    host = os.getenv("LLM_PROVIDER_HOST", "https://polza.ai")
    # Убираем trailing slash если есть
    return host.rstrip('/')


@lru_cache()
def get_llm_api_token() -> str:
    """Возвращает токен LLM API."""
    token = os.getenv("LLM_API_TOKEN")
    if not token:
        # Fallback на старое название для обратной совместимости
        token = os.getenv("POLZA_AI_TOKEN")
    if not token:
        raise ValueError("LLM_API_TOKEN not set in .env")
    return token


@lru_cache()
def get_llm_model() -> str:
    """Возвращает модель LLM по умолчанию."""
    model = os.getenv("LLM_MODEL")
    if not model:
        # Fallback на старое название для обратной совместимости
        model = os.getenv("POLZA_AI_MODEL", "openai/gpt-4o-mini")
    return model


# Deprecated: оставлено для обратной совместимости
@lru_cache()
def get_polza_ai_token() -> str:
    """Возвращает токен Polza AI (deprecated, используйте get_llm_api_token)."""
    return get_llm_api_token()


@lru_cache()
def get_polza_ai_model() -> str:
    """Возвращает модель Polza AI по умолчанию (deprecated, используйте get_llm_model)."""
    return get_llm_model()


@lru_cache()
def get_app_host() -> str:
    """Возвращает хост приложения."""
    return os.getenv("APP_HOST", "0.0.0.0")


@lru_cache()
def get_app_port() -> int:
    """Возвращает порт приложения."""
    return int(os.getenv("APP_PORT", "3000"))
