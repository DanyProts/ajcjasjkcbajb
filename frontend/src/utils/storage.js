/**
 * Универсальное хранилище настроек
 * Работает как в браузере (localStorage), так и в Electron (electron-store)
 */

const isElectron = window.electronAPI?.isElectron || false;

export const storage = {
  async get(key) {
    if (isElectron) {
      return await window.electronAPI.storeGet(key);
    } else {
      const value = localStorage.getItem(key);
      return value ? JSON.parse(value) : null;
    }
  },

  async set(key, value) {
    if (isElectron) {
      await window.electronAPI.storeSet(key, value);
    } else {
      localStorage.setItem(key, JSON.stringify(value));
    }
  },

  async delete(key) {
    if (isElectron) {
      await window.electronAPI.storeDelete(key);
    } else {
      localStorage.removeItem(key);
    }
  },
};
