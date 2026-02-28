/**
 * Базовый URL для API-запросов.
 * В Electron (file://) нет прокси, поэтому используем абсолютный адрес бэкенда.
 * В браузере (dev-сервер Vite) используем относительный путь — Vite проксирует /api.
 */
const isElectron = window.electronAPI?.isElectron || false;

export const API_BASE = isElectron ? 'http://localhost:3000' : '';
