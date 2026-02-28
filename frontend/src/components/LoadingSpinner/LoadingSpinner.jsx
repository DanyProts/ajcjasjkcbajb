import React from 'react'
import './LoadingSpinner.scss'

function LoadingSpinner() {
  return (
    <div className="loading-spinner">
      <div className="loading-spinner__container">
        <div className="loading-spinner__spinner"></div>
        <p className="loading-spinner__text">Анализируем данные...</p>
      </div>
    </div>
  )
}

export default LoadingSpinner
