# Pipeline 2: VK Channel Analysis with AI

Изолированный пайплайн для анализа VK-каналов с помощью LLM (Polza AI). Предсказывает изменение количества подписчиков на основе новостей и данных сообщества.

## Особенности

- ✅ Минимальные зависимости (без Redis, без ML моделей)
- ✅ Конфигурация через `.env` файл
- ✅ Изолированный код (не зависит от основного проекта)
- ✅ REST API с одним эндпоинтом
- ✅ Swagger UI для тестирования

## Требования

- Python 3.11+
- PostgreSQL
- Токен VK API
- Токен Polza AI

## Быстрый старт

### 1. Установка зависимостей

```bash
cd pipeline2
pip install -r requirements.txt
```

### 2. Настройка переменных окружения

```bash
# Скопировать пример
cp .env.example .env

# Отредактировать .env и заполнить:
# - VK_TOKEN (токен VK API)
# - POLZA_AI_TOKEN (токен Polza AI)
# - DB_* (параметры PostgreSQL)
```

### 3. Настройка базы данных

```bash
# Создать пользователя и БД
psql -U postgres -c "CREATE USER admin WITH PASSWORD 'admin';"
psql -U postgres -c "CREATE DATABASE proj OWNER admin;"
```

Таблицы создаются автоматически при первом запуске.

### 4. Запуск приложения

```bash
python app.py
```

Приложение запустится на `http://localhost:3000`

Swagger UI: `http://localhost:3000/docs`

## Использование

### Через curl

```bash
curl -X POST "http://localhost:3000/api/analyze-channel" \
  -H "Content-Type: application/json" \
  -d '{
    "community_id": "ovsyanochan",
    "news_text": "Мы запускаем новый конкурс с призами на 100 000 рублей!",
    "news_date": "2025-06-01",
    "prediction_date": "2025-07-01"
  }'
```

### Через Python

```python
import requests

response = requests.post(
    "http://localhost:3000/api/analyze-channel",
    json={
        "community_id": "ovsyanochan",
        "news_text": "Мы запускаем новый конкурс с призами на 100 000 рублей!",
        "news_date": "2025-06-01",
        "prediction_date": "2025-07-01",
        "model": "openai/gpt-4o-mini"  # опционально
    }
)

result = response.json()
print(f"Направление: {result['prediction']['direction']}")
print(f"Изменение: {result['prediction']['predicted_change_percent']}%")
print(f"Обоснование: {result['prediction']['reasoning']}")
```

### Пример ответа

```json
{
  "community_id": "ovsyanochan",
  "community_name": "Овсянка, сэр!",
  "members_count": 5432901,
  "news_text": "Мы запускаем новый конкурс с призами на 100 000 рублей!",
  "news_date": "2025-06-01",
  "prediction_date": "2025-07-01",
  "prediction": {
    "direction": "increase",
    "predicted_change_percent": 2.5,
    "predicted_change_abs": 135822,
    "reasoning": "Конкурс с крупным призовым фондом привлечет новых подписчиков и повысит вовлеченность существующих. Ожидается вирусный эффект за счет репостов.",
    "factors": [
      "Крупный призовой фонд (100 000 рублей)",
      "Вирусный потенциал конкурса",
      "Активное сообщество с высокой вовлеченностью"
    ],
    "confidence": "high"
  }
}
```

## Структура проекта

```
pipeline2/
├── .env.example          # Пример конфигурации
├── .env                  # Ваша конфигурация (не коммитится)
├── README.md             # Эта документация
├── requirements.txt      # Python зависимости
├── app.py                # FastAPI приложение
├── config.py             # Загрузка конфигурации из .env
├── database.py           # Подключение к PostgreSQL
├── models.py             # SQLAlchemy модели
├── schemas.py            # Pydantic схемы
├── vk_client.py          # Клиент VK API
└── polza_client.py       # Клиент Polza AI
```

## Конфигурация (.env)

| Переменная | Описание | Пример |
|------------|----------|--------|
| `VK_TOKEN` | Токен VK API | `vk1.a.abc123...` |
| `VK_API_BASE` | Базовый URL VK API | `https://api.vk.com/method` |
| `VK_API_VERSION` | Версия VK API | `5.131` |
| `LLM_PROVIDER_HOST` | Хост провайдера LLM | `https://polza.ai` |
| `LLM_API_TOKEN` | Токен LLM API | `pza_xyz789...` |
| `LLM_MODEL` | Модель по умолчанию | `openai/gpt-4o-mini` |
| `DB_HOST` | Хост PostgreSQL | `127.0.0.1` |
| `DB_PORT` | Порт PostgreSQL | `5432` |
| `DB_USERNAME` | Пользователь БД | `postgres` |
| `DB_PASSWORD` | Пароль БД | `postgres` |
| `DB_DATABASE` | Имя БД | `proj` |
| `APP_HOST` | Хост приложения | `0.0.0.0` |
| `APP_PORT` | Порт приложения | `3000` |

### Поддерживаемые LLM провайдеры

Приложение поддерживает любой OpenAI-совместимый API. Примеры:

**Polza AI:**
```env
LLM_PROVIDER_HOST=https://polza.ai
LLM_API_TOKEN=pza_your_token
LLM_MODEL=openai/gpt-4o-mini
```

**OpenRouter:**
```env
LLM_PROVIDER_HOST=https://openrouter.ai
LLM_API_TOKEN=sk-or-v1-your_token
LLM_MODEL=openai/gpt-4o-mini
```

**OpenAI:**
```env
LLM_PROVIDER_HOST=https://api.openai.com
LLM_API_TOKEN=sk-your_token
LLM_MODEL=gpt-4o-mini
```

**Другие провайдеры:**
Любой сервис с OpenAI-совместимым API (Together AI, Groq, локальные модели через LM Studio и т.д.)

## API Endpoints

### `POST /api/analyze-channel`

Анализирует VK-канал и предсказывает изменение подписчиков.

**Параметры запроса:**
- `community_id` (string, required) — ID или screen_name VK-сообщества
- `news_text` (string, required) — текст новости для анализа
- `news_date` (date, required) — дата публикации новости (YYYY-MM-DD)
- `prediction_date` (date, required) — дата прогноза (YYYY-MM-DD)
- `model` (string, optional) — модель Polza AI (по умолчанию из .env)

**Ответ:**
- `community_id` — ID сообщества
- `community_name` — название сообщества
- `members_count` — текущее количество подписчиков
- `news_text` — текст новости
- `news_date` — дата новости
- `prediction_date` — дата прогноза
- `prediction` — объект с прогнозом:
  - `direction` — направление изменения (increase/decrease/stable)
  - `predicted_change_percent` — изменение в процентах
  - `predicted_change_abs` — абсолютное изменение
  - `reasoning` — обоснование прогноза
  - `factors` — ключевые факторы
  - `confidence` — уверенность (high/medium/low)

### `GET /health`

Проверка работоспособности сервиса.

**Ответ:**
```json
{
  "status": "ok",
  "service": "vk-channel-analysis"
}
```

## Как это работает

1. **Получение данных VK**: Запрашивает информацию о сообществе через VK API (название, описание, количество подписчиков и т.д.)

2. **Сохранение в БД**: Сохраняет или обновляет данные о сообществе в PostgreSQL

3. **Формирование промпта**: Создает структурированный промпт с данными канала и новостью

4. **Вызов LLM**: Отправляет запрос к Polza AI с требованием вернуть JSON

5. **Парсинг ответа**: Извлекает и валидирует JSON-ответ от нейросети

6. **Возврат результата**: Возвращает структурированный прогноз

## Зависимости

### Обязательные
- ✅ VK API (токен)
- ✅ Polza AI API (токен)
- ✅ PostgreSQL

### НЕ требуются
- ❌ Redis
- ❌ Локальные ML модели (transformers, torch)
- ❌ Воркеры для фоновых задач

## Получение токенов

### VK API Token
1. Перейти на https://vk.com/apps?act=manage
2. Создать Standalone-приложение
3. Получить сервисный ключ доступа

### LLM API Tokens

**Polza AI:**
1. Зарегистрироваться на https://polza.ai
2. Перейти в раздел API Keys
3. Создать новый ключ (формат: `pza_...`)

**OpenRouter:**
1. Зарегистрироваться на https://openrouter.ai
2. Перейти в Keys
3. Создать новый ключ (формат: `sk-or-v1-...`)

**OpenAI:**
1. Зарегистрироваться на https://platform.openai.com
2. Перейти в API Keys
3. Создать новый ключ (формат: `sk-...`)

## Troubleshooting

### Ошибка "VK_TOKEN not set in .env"
Убедитесь, что файл `.env` существует и содержит `VK_TOKEN=...`

### Ошибка "LLM_API_TOKEN not set in .env"
Убедитесь, что файл `.env` содержит `LLM_API_TOKEN=...` и `LLM_PROVIDER_HOST=...`

### Ошибка подключения к БД
Проверьте параметры `DB_*` в `.env` и убедитесь, что PostgreSQL запущен

### Ошибка "VK API error 5: User authorization failed"
Проверьте корректность токена VK API

### Ошибка "LLM API error 401"
Проверьте корректность токена LLM API и соответствие провайдера

## Лицензия

MIT
