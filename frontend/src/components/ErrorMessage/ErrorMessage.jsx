import React from 'react'
import './ErrorMessage.scss'

function ErrorMessage({ message, onClose }) {
  return (
    <div className="error-message">
      <div className="error-message__content">
        <div className="error-message__icon">⚠️</div>
        <div className="error-message__text">
          <h3 className="error-message__title">Ошибка</h3>
          <p className="error-message__description">{message}</p>
        </div>
        <button 
          className="error-message__close" 
          onClick={onClose}
          aria-label="Закрыть"
        >
          ✕
        </button>
      </div>
    </div>
  )
}

export default ErrorMessage
