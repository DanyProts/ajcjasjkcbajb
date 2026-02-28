import React, { useState, useEffect } from 'react'
import { storage } from '../../utils/storage'
import './SettingsModal.scss'

function SettingsModal({ isOpen, onClose }) {
  const [settings, setSettings] = useState({
    vkToken: '',
    llmProviderHost: 'https://polza.ai',
    llmApiToken: '',
    llmModel: 'openai/gpt-4o-mini'
  })

  useEffect(() => {
    // Загрузка настроек из storage
    const loadSettings = async () => {
      const saved = await storage.get('appSettings')
      if (saved) {
        setSettings(saved)
      }
    }
    loadSettings()
  }, [])

  const handleChange = (e) => {
    const { name, value } = e.target
    setSettings(prev => ({ ...prev, [name]: value }))
  }

  const handleSave = async () => {
    await storage.set('appSettings', settings)
    onClose()
  }

  const handleClear = async () => {
    if (confirm('Очистить все настройки?')) {
      await storage.delete('appSettings')
      setSettings({
        vkToken: '',
        llmProviderHost: 'https://polza.ai',
        llmApiToken: '',
        llmModel: 'openai/gpt-4o-mini'
      })
    }
  }

  if (!isOpen) return null

  return (
    <div className="settings-modal" onClick={onClose}>
      <div className="settings-modal__content" onClick={(e) => e.stopPropagation()}>
        <div className="settings-modal__header">
          <h2 className="settings-modal__title">⚙️ Настройки</h2>
          <button 
            className="settings-modal__close" 
            onClick={onClose}
            aria-label="Закрыть"
          >
            ✕
          </button>
        </div>

        <div className="settings-modal__body">
          <div className="settings-modal__section">
            <h3 className="settings-modal__section-title">VK API</h3>
            
            <div className="settings-modal__field">
              <label className="settings-modal__label" htmlFor="vkToken">
                VK Token
              </label>
              <input
                type="password"
                id="vkToken"
                name="vkToken"
                className="settings-modal__input"
                placeholder="vk1.a.your_token_here"
                value={settings.vkToken}
                onChange={handleChange}
              />
              <span className="settings-modal__hint">
                Получить на <a href="https://vk.com/apps?act=manage" target="_blank" rel="noopener noreferrer">vk.com/apps</a>
              </span>
            </div>
          </div>

          <div className="settings-modal__section">
            <h3 className="settings-modal__section-title">LLM Provider</h3>
            
            <div className="settings-modal__field">
              <label className="settings-modal__label" htmlFor="llmProviderHost">
                Provider Host
              </label>
              <select
                id="llmProviderHost"
                name="llmProviderHost"
                className="settings-modal__select"
                value={settings.llmProviderHost}
                onChange={handleChange}
              >
                <option value="https://polza.ai">Polza AI</option>
                <option value="https://openrouter.ai">OpenRouter</option>
                <option value="https://api.openai.com">OpenAI</option>
                <option value="custom">Другой...</option>
              </select>
              {settings.llmProviderHost === 'custom' && (
                <input
                  type="text"
                  name="llmProviderHost"
                  className="settings-modal__input settings-modal__input--mt"
                  placeholder="https://your-provider.com"
                  onChange={handleChange}
                />
              )}
            </div>

            <div className="settings-modal__field">
              <label className="settings-modal__label" htmlFor="llmApiToken">
                API Token
              </label>
              <input
                type="password"
                id="llmApiToken"
                name="llmApiToken"
                className="settings-modal__input"
                placeholder="pza_your_token_here"
                value={settings.llmApiToken}
                onChange={handleChange}
              />
              <span className="settings-modal__hint">
                Токен вашего LLM провайдера
              </span>
            </div>

            <div className="settings-modal__field">
              <label className="settings-modal__label" htmlFor="llmModel">
                Модель
              </label>
              <input
                type="text"
                id="llmModel"
                name="llmModel"
                className="settings-modal__input"
                placeholder="openai/gpt-4o-mini"
                value={settings.llmModel}
                onChange={handleChange}
              />
              <span className="settings-modal__hint">
                Название модели (например: openai/gpt-4o-mini)
              </span>
            </div>
          </div>
        </div>

        <div className="settings-modal__footer">
          <button 
            className="settings-modal__button settings-modal__button--secondary"
            onClick={handleClear}
          >
            Очистить
          </button>
          <button 
            className="settings-modal__button settings-modal__button--primary"
            onClick={handleSave}
          >
            Сохранить
          </button>
        </div>
      </div>
    </div>
  )
}

export default SettingsModal
