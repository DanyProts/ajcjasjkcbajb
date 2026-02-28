# Инструкция по сборке .exe

## Подготовка

### 1. Установить зависимости

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install

# Desktop
cd ../desktop
npm install
```

### 2. Проверить работу в dev режиме

```bash
cd desktop
npm run dev
```

## Сборка

### Вариант 1: Простая сборка (Python не встроен)

```bash
cd desktop
npm run dist
```

**Результат:**
- `dist/VK Channel Analysis Setup.exe` (~150 MB)
- Требует установленный Python на компьютере пользователя

### Вариант 2: Полная сборка (со встроенным Python)

#### Шаг 1: Упаковать Python backend с PyInstaller

```bash
cd backend
pip install pyinstaller

# Создать spec файл
pyinstaller --name vk-backend \
  --onefile \
  --hidden-import uvicorn \
  --hidden-import sqlalchemy \
  --add-data "vk_analysis.db;." \
  app.py
```

**Результат:** `backend/dist/vk-backend.exe`

#### Шаг 2: Обновить electron-builder config

В `desktop/package.json` изменить `extraResources`:

```json
"extraResources": [
  {
    "from": "../backend/dist/vk-backend.exe",
    "to": "backend/vk-backend.exe"
  },
  {
    "from": "../backend/vk_analysis.db",
    "to": "backend/vk_analysis.db"
  }
]
```

#### Шаг 3: Обновить main.js

Изменить запуск backend:

```javascript
const backendPath = path.join(
  process.resourcesPath,
  'backend',
  'vk-backend.exe'
);

backendProcess = spawn(backendPath, [], {
  cwd: path.join(process.resourcesPath, 'backend'),
});
```

#### Шаг 4: Собрать Electron

```bash
cd desktop
npm run dist
```

**Результат:**
- `dist/VK Channel Analysis Setup.exe` (~100 MB)
- Не требует Python на компьютере пользователя

## Оптимизация размера

### 1. UPX компрессия

```bash
# Установить UPX
# Windows: скачать с https://upx.github.io/

# Сжать backend
upx --best backend/dist/vk-backend.exe
```

Уменьшает размер на 50-70%.

### 2. Удалить dev зависимости

```bash
cd frontend
npm prune --production
```

### 3. Минимизировать React bundle

В `frontend/vite.config.js`:

```javascript
build: {
  minify: 'terser',
  terserOptions: {
    compress: {
      drop_console: true,
    }
  }
}
```

## Тестирование

### 1. Установить собранное приложение

```bash
dist/VK Channel Analysis Setup.exe
```

### 2. Проверить работу

- Открыть приложение
- Настроить токены (⚙️)
- Выполнить анализ

### 3. Проверить portable версию

```bash
dist/VK Channel Analysis-Portable.exe
```

## Troubleshooting

### Ошибка "Python not found"

Используйте вариант 2 (со встроенным Python).

### Антивирус блокирует .exe

Подпишите приложение сертификатом:

```bash
# Купить сертификат (например, на Comodo)
# Подписать через signtool.exe
signtool sign /f certificate.pfx /p password app.exe
```

### Большой размер файла

- Используйте UPX компрессию
- Удалите неиспользуемые зависимости
- Используйте `--onedir` вместо `--onefile` в PyInstaller

### Backend не запускается

Проверьте логи в:
- Windows: `%APPDATA%/vk-channel-analysis/logs`
- Или запустите с консолью: `vk-backend.exe` вручную

## Автоматизация

Создайте `build.bat` (Windows):

```batch
@echo off
echo Building VK Channel Analysis...

echo Step 1: Building backend...
cd backend
pyinstaller vk-backend.spec
cd ..

echo Step 2: Building frontend...
cd frontend
call npm run build
cd ..

echo Step 3: Building Electron...
cd desktop
call npm run dist
cd ..

echo Done! Check desktop/dist/ folder
pause
```

Запуск: `build.bat`

## Результат

После успешной сборки в `desktop/dist/` будут:

- `VK Channel Analysis Setup.exe` - установщик с NSIS
- `VK Channel Analysis-Portable.exe` - portable версия
- `win-unpacked/` - распакованная версия для тестирования

Размер: ~50-150 MB в зависимости от конфигурации.
