# VK Channel Analysis - Pipeline 2

Анализ VK-каналов с помощью LLM (Polza AI, OpenRouter, OpenAI).

## Версии

### 🌐 Web Version (браузер)
- Backend: FastAPI + SQLite
- Frontend: React + Vite
- Настройки: localStorage

### 💻 Desktop Version (Electron)
- Все в одном приложении
- Автозапуск backend
- Настройки: electron-store
- Сборка в .exe

## Быстрый старт

### Web Version (браузер)

```bash
# Backend
cd backend
pip install -r requirements.txt
python app.py

# Frontend (в другом терминале)
cd frontend
npm install
npm run dev
```

Открыть: `http://localhost:5173`

### Desktop Version (только Electron окно)

```bash
cd desktop
npm install

# Первый запуск: собрать frontend
cd ../frontend
npm install
npm run build

# Запуск desktop
cd ../desktop
npm run dev
```

Откроется десктопное окно (браузер НЕ доступен).

## Структура проекта

```
pipeline2/
├── backend/              # FastAPI + SQLite
│   ├── app.py
│   ├── database.py       # SQLite вместо PostgreSQL
│   ├── vk_analysis.db    # База данных (создается автоматически)
│   └── requirements.txt
├── frontend/             # React UI
│   ├── src/
│   │   ├── components/
│   │   ├── utils/
│   │   │   └── storage.js  # Универсальное хранилище
│   │   └── App.jsx
│   └── package.json
└── desktop/              # Electron обертка
    ├── electron/
    │   ├── main.js
    │   └── preload.js
    └── package.json
```

## Изменения от оригинала

### ✅ Замена PostgreSQL на SQLite
- Файл БД: `backend/vk_analysis.db`
- Не нужна установка PostgreSQL
- Легко упаковать в .exe

### ✅ Electron GUI
- Идентичный UI веб-версии
- Автозапуск backend
- Настройки в electron-store
- Сборка в .exe

### ✅ Универсальное хранилище
- `storage.js` работает в браузере и Electron
- Автоматическое определение окружения

## Сборка .exe

```bash
cd desktop
npm run dist
```

Результат:
- `dist/VK Channel Analysis Setup.exe` - установщик
- `dist/VK Channel Analysis-Portable.exe` - portable

## Особенности

- ✅ Без PostgreSQL (SQLite)
- ✅ Без Redis
- ✅ Без ML моделей (только LLM API)
- ✅ Токены в настройках UI
- ✅ Поддержка любого LLM провайдера
- ✅ Кроссплатформенность (Windows, macOS, Linux)

## Документация

- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
- [Desktop README](desktop/README.md)
- [Setup Guide](SETUP.md)

## Лицензия

MIT
