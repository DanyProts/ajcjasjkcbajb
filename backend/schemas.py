"""Pydantic-схемы для запросов и ответов."""

from datetime import date
from typing import List

from pydantic import BaseModel, Field


class ChannelAnalysisRequest(BaseModel):
    """Запрос на анализ VK-канала."""
    community_id: str = Field(
        ...,
        description="ID или screen_name VK-сообщества",
        examples=["ovsyanochan", "absgman"],
    )
    news_text: str = Field(..., description="Текст новости")
    news_date: date = Field(..., description="Дата новости", examples=["2025-06-01"])
    prediction_date: date = Field(
        ..., description="Дата, на которую нужно предсказание", examples=["2025-07-01"]
    )
    model: str = Field(
        default="openai/gpt-4o-mini",
        description="Название модели Polza AI",
    )


class SubscriberPrediction(BaseModel):
    """Прогноз изменения подписчиков."""
    direction: str = Field(
        ...,
        description="Направление изменения: 'increase', 'decrease' или 'stable'",
    )
    predicted_change_percent: float = Field(
        ..., description="Прогнозируемое изменение подписчиков в процентах"
    )
    predicted_change_abs: int = Field(
        ..., description="Прогнозируемое абсолютное изменение подписчиков"
    )
    reasoning: str = Field(
        ..., description="Обоснование прогноза"
    )
    factors: List[str] = Field(
        ..., description="Ключевые факторы, влияющие на прогноз"
    )
    confidence: str = Field(
        ..., description="Уверенность прогноза: 'high', 'medium' или 'low'"
    )


class ChannelAnalysisResponse(BaseModel):
    """Ответ с результатами анализа канала."""
    community_id: str
    community_name: str | None = None
    members_count: int | None = None
    news_text: str
    news_date: date
    prediction_date: date
    prediction: SubscriberPrediction
