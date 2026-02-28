# VK Channel Analysis - Frontend

Красивый адаптивный UI для анализа VK-каналов с помощью AI.

## Особенности

- ✅ Адаптивный дизайн (desktop, tablet, mobile)
- ✅ Все размеры в rem для корректного масштабирования
- ✅ SCSS модули для каждого компонента
- ✅ Современный UI с анимациями
- ✅ Vite для быстрой разработки

## Установка

```bash
cd pipeline2/frontend
npm install
```

## Запуск

### Development режим

```bash
npm run dev
```

Приложение запустится на `http://localhost:5173`

### Production сборка

```bash
npm run build
```

Собранные файлы будут в папке `dist/`

### Preview production сборки

```bash
npm run preview
```

## Структура проекта

```
frontend/
├── src/
│   ├── components/
│   │   ├── Header/
│   │   │   ├── Header.jsx
│   │   │   └── Header.scss
│   │   ├── AnalysisForm/
│   │   │   ├── AnalysisForm.jsx
│   │   │   └── AnalysisForm.scss
│   │   ├── ResultCard/
│   │   │   ├── ResultCard.jsx
│   │   │   └── ResultCard.scss
│   │   ├── LoadingSpinner/
│   │   │   ├── LoadingSpinner.jsx
│   │   │   └── LoadingSpinner.scss
│   │   └── ErrorMessage/
│   │       ├── ErrorMessage.jsx
│   │       └── ErrorMessage.scss
│   ├── styles/
│   │   └── global.scss
│   ├── App.jsx
│   ├── App.scss
│   └── main.jsx
├── index.html
├── vite.config.js
└── package.json
```

## Компоненты

### Header
Шапка приложения с логотипом и описанием.

### AnalysisForm
Форма для ввода параметров анализа:
- ID сообщества VK
- Текст новости
- Дата новости
- Дата прогноза
- Модель AI

### ResultCard
Карточка с результатами анализа:
- Информация о сообществе
- Направление изменения (рост/снижение/стабильно)
- Метрики (процент, абсолютное значение, уверенность)
- Обоснование прогноза
- Ключевые факторы

### LoadingSpinner
Индикатор загрузки во время анализа.

### ErrorMessage
Сообщение об ошибке с возможностью закрытия.

## Адаптивность

Приложение корректно отображается на всех разрешениях:

- **Desktop** (> 1200px): базовый размер шрифта 16px
- **Laptop** (768px - 1200px): размер шрифта 15px
- **Tablet** (480px - 768px): размер шрифта 14px
- **Mobile** (< 480px): размер шрифта 13px

Все размеры указаны в rem, что обеспечивает пропорциональное масштабирование.

## Стилизация

### Цветовая схема

```scss
--primary-color: #4a90e2;      // Основной цвет
--success-color: #52c41a;      // Успех (рост)
--danger-color: #ff4d4f;       // Опасность (снижение)
--warning-color: #faad14;      // Предупреждение (стабильно)
```

### Тени

```scss
--shadow-sm: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075);
--shadow-md: 0 0.25rem 0.5rem rgba(0, 0, 0, 0.1);
--shadow-lg: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
```

### Скругления

```scss
--radius-sm: 0.375rem;
--radius-md: 0.5rem;
--radius-lg: 0.75rem;
```

## API Integration

Приложение использует Vite proxy для проксирования запросов к backend:

```javascript
// vite.config.js
proxy: {
  '/api': {
    target: 'http://localhost:3000',
    changeOrigin: true,
  }
}
```

Все запросы к `/api/*` автоматически перенаправляются на backend.

## Технологии

- React 18
- Vite 5
- SCSS
- Axios (для HTTP запросов)

## Разработка

При разработке используется hot module replacement (HMR), что позволяет видеть изменения мгновенно без перезагрузки страницы.

## Production

Для production используйте:

```bash
npm run build
npm run preview
```

Или разверните содержимое папки `dist/` на любом статическом хостинге (Vercel, Netlify, GitHub Pages и т.д.).
