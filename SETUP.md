# Настройка Pipeline 2

## Быстрый старт

### 1. Backend

```bash
cd pipeline2/backend
pip install -r requirements.txt

# Настроить только БД в .env
cp .env.example .env
# Отредактировать DB_* параметры
```

### 2. Frontend

```bash
cd pipeline2/frontend
npm install
npm run dev
```

### 3. Настройка токенов через UI

1. Открыть `http://localhost:5173`
2. Нажать на шестеренку (⚙️) в правом верхнем углу
3. Ввести токены:
   - **VK Token** — токен VK API
   - **Provider Host** — выбрать провайдера (Polza AI, OpenRouter, OpenAI)
   - **API Token** — токен LLM провайдера
   - **Модель** — название модели (например, `openai/gpt-4o-mini`)
4. Нажать "Сохранить"

Токены сохраняются в localStorage браузера и передаются в backend через HTTP заголовки.

## Получение токенов

### VK API Token
1. Перейти на https://vk.com/apps?act=manage
2. Создать Standalone-приложение
3. Получить сервисный ключ доступа

### Polza AI Token
1. Зарегистрироваться на https://polza.ai
2. Перейти в раздел API Keys
3. Создать новый ключ (формат: `pza_...`)

### OpenRouter Token
1. Зарегистрироваться на https://openrouter.ai
2. Перейти в Keys
3. Создать новый ключ (формат: `sk-or-v1-...`)

### OpenAI Token
1. Зарегистрироваться на https://platform.openai.com
2. Перейти в API Keys
3. Создать новый ключ (формат: `sk-...`)

## Безопасность

- Токены хранятся только в localStorage браузера
- Токены НЕ сохраняются на сервере
- Токены передаются через HTTPS заголовки
- Backend не логирует токены

## Архитектура

```
Frontend (React)
  ↓ localStorage
  ↓ HTTP Headers (X-VK-Token, X-LLM-API-Token, etc.)
Backend (FastAPI)
  ↓ Использует токены из заголовков
  ↓ Fallback на .env если заголовки отсутствуют
VK API / LLM API
```

## Преимущества

- ✅ Не нужно хранить токены в .env
- ✅ Каждый пользователь использует свои токены
- ✅ Легко переключаться между провайдерами
- ✅ Токены не коммитятся в git
- ✅ Простая настройка через UI

## Troubleshooting

### Ошибка "Пожалуйста, настройте токены"
Откройте настройки (⚙️) и введите все необходимые токены.

### Токены не сохраняются
Проверьте, что localStorage не заблокирован в браузере.

### Ошибка "VK API error 5"
Проверьте корректность VK токена в настройках.

### Ошибка "LLM API error 401"
Проверьте корректность LLM токена и соответствие провайдера.
