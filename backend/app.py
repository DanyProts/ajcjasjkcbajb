"""FastAPI приложение для Pipeline 2 — анализ VK-канала через AI."""

import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from typing import Optional

from config import get_app_host, get_app_port
from database import engine, Base, get_db
from models import Community
from schemas import (
    ChannelAnalysisRequest,
    ChannelAnalysisResponse,
    SubscriberPrediction,
)
from vk_client import get_group_info
from polza_client import call_llm_api

# Логирование
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


# Жизненный цикл приложения
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")
    yield
    # Shutdown
    logger.info("Application shutdown")


app = FastAPI(
    title="VK Channel Analysis Pipeline",
    version="1.0.0",
    description="Анализ VK-канала с помощью LLM (Polza AI)",
    lifespan=lifespan,
)


def get_or_create_community(
    db: Session,
    community_id: str,
    screen_name: str,
    info: dict,
) -> Community:
    """Получает или создает запись о сообществе в БД."""
    community = db.query(Community).filter(
        Community.community_id == community_id
    ).first()

    if community:
        # Обновляем данные
        community.name = info.get("name")
        community.screen_name = screen_name
        community.description = info.get("description")
        community.members_count = info.get("members_count")
        community.photo_url = info.get("photo_200")
        community.status = info.get("status")
        community.activity = info.get("activity")
        community.is_closed = bool(info.get("is_closed", 0))
        community.community_type = info.get("type")
        db.commit()
        db.refresh(community)
        logger.info("Updated community %s", community_id)
    else:
        # Создаем новую запись
        community = Community(
            community_id=community_id,
            name=info.get("name"),
            screen_name=screen_name,
            description=info.get("description"),
            members_count=info.get("members_count"),
            photo_url=info.get("photo_200"),
            status=info.get("status"),
            activity=info.get("activity"),
            is_closed=bool(info.get("is_closed", 0)),
            community_type=info.get("type"),
            platform="vk",
        )
        db.add(community)
        db.commit()
        db.refresh(community)
        logger.info("Created community %s", community_id)

    return community


@app.post("/api/analyze-channel", response_model=ChannelAnalysisResponse)
def analyze_channel(
    body: ChannelAnalysisRequest,
    db: Session = Depends(get_db),
    x_vk_token: Optional[str] = Header(None, alias="X-VK-Token"),
    x_llm_provider_host: Optional[str] = Header(None, alias="X-LLM-Provider-Host"),
    x_llm_api_token: Optional[str] = Header(None, alias="X-LLM-API-Token"),
    x_llm_model: Optional[str] = Header(None, alias="X-LLM-Model"),
):
    """
    Анализирует VK-канал с помощью нейросети.

    1. Получает данные о сообществе через VK API.
    2. Формирует промпт с данными канала, текстом новости, датами.
    3. Просит нейросеть предсказать изменение подписчиков.
    4. Валидирует JSON-ответ и возвращает результат.
    """
    try:
        # 1. Получение данных о канале
        logger.info("Fetching info for community: %s", body.community_id)
        info = get_group_info(
            body.community_id, 
            extended=True, 
            vk_token=x_vk_token
        )
        screen_name = info.get("screen_name", body.community_id)
        community_name = info.get("name", body.community_id)
        members_count = info.get("members_count")
        description = info.get("description", "")
        activity = info.get("activity", "")
        status_text = info.get("status", "")
        community_type = info.get("type", "")
        is_closed = info.get("is_closed", 0)

        # Сохраняем/обновляем в БД
        get_or_create_community(db, body.community_id, screen_name, info)

        # 2. Формирование промпта
        prompt = f"""Ты — аналитик социальных сетей. Проанализируй данные VK-сообщества и новость, затем предскажи, как изменится количество подписчиков.

ДАННЫЕ О СООБЩЕСТВЕ:
- Название: {community_name}
- ID / screen_name: {body.community_id}
- Описание: {description}
- Тип: {community_type}
- Активность: {activity}
- Статус: {status_text}
- Закрытое: {"да" if is_closed else "нет"}
- Текущее количество подписчиков: {members_count}

НОВОСТЬ:
- Дата новости: {body.news_date.isoformat()}
- Текст: {body.news_text}

ДАТА ПРЕДСКАЗАНИЯ: {body.prediction_date.isoformat()}

Ответь СТРОГО в формате JSON (без маркдаун-разметки, без ```json, только чистый JSON-объект) со следующими полями:
{{
  "direction": "increase" | "decrease" | "stable",
  "predicted_change_percent": <число — прогнозируемое изменение в процентах, может быть отрицательным>,
  "predicted_change_abs": <целое число — абсолютное изменение подписчиков, может быть отрицательным>,
  "reasoning": "<обоснование прогноза>",
  "factors": ["<фактор 1>", "<фактор 2>", ...],
  "confidence": "high" | "medium" | "low"
}}

Верни ТОЛЬКО валидный JSON-объект, ничего больше."""

        # 3. Вызов Polza AI
        logger.info("Calling Polza AI for analysis")
        messages = [
            {
                "role": "system",
                "content": (
                    "Ты аналитик социальных сетей. Всегда отвечай ТОЛЬКО валидным JSON-объектом. "
                    "Не добавляй markdown, пояснения или текст вне JSON."
                ),
            },
            {"role": "user", "content": prompt},
        ]
        data = call_llm_api(
            messages,
            model=x_llm_model or body.model,
            temperature=0.4,
            response_format={"type": "json_object"},
            provider_host=x_llm_provider_host,
            api_token=x_llm_api_token,
        )
        raw_content = data["choices"][0]["message"]["content"]
        logger.info("Polza AI response received: %d chars", len(raw_content))

        # 4. Парсинг и валидация JSON
        try:
            prediction_data = json.loads(raw_content)
        except json.JSONDecodeError:
            # Если AI обернул в markdown — извлекаем JSON
            json_start = raw_content.find("{")
            json_end = raw_content.rfind("}") + 1
            if json_start == -1 or json_end <= json_start:
                raise HTTPException(
                    status_code=422,
                    detail=f"AI вернул невалидный JSON: {raw_content[:300]}",
                )
            prediction_data = json.loads(raw_content[json_start:json_end])

        # Валидация через Pydantic
        prediction = SubscriberPrediction(**prediction_data)

        logger.info(
            "Analysis complete: %s %s%%",
            prediction.direction,
            prediction.predicted_change_percent,
        )

        return ChannelAnalysisResponse(
            community_id=body.community_id,
            community_name=community_name,
            members_count=members_count,
            news_text=body.news_text,
            news_date=body.news_date,
            prediction_date=body.prediction_date,
            prediction=prediction,
        )

    except HTTPException:
        raise
    except json.JSONDecodeError as e:
        logger.exception("JSON decode error: %s", e)
        raise HTTPException(
            status_code=422,
            detail=f"Ошибка парсинга ответа AI: {str(e)}",
        )
    except Exception as e:
        logger.exception("Channel analysis error: %s", e)
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка анализа канала: {str(e)}",
        )


@app.get("/health")
def health_check():
    """Проверка работоспособности сервиса."""
    return {"status": "ok", "service": "vk-channel-analysis"}


if __name__ == "__main__":
    import sys
    import uvicorn

    host = get_app_host()
    port = get_app_port()
    is_frozen = getattr(sys, 'frozen', False)
    logger.info("Starting server on %s:%d (frozen=%s)", host, port, is_frozen)

    if is_frozen:
        # В PyInstaller-бинаре строка "app:app" не работает — передаём объект
        uvicorn.run(app, host=host, port=port, reload=False)
    else:
        uvicorn.run("app:app", host=host, port=port, reload=True)
