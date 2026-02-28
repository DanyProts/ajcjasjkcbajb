import React from 'react'
import './ResultCard.scss'

function ResultCard({ data }) {
  const { community_name, members_count, news_text, prediction } = data
  
  const getDirectionIcon = (direction) => {
    switch (direction) {
      case 'increase':
        return '📈'
      case 'decrease':
        return '📉'
      default:
        return '➡️'
    }
  }

  const getDirectionText = (direction) => {
    switch (direction) {
      case 'increase':
        return 'Рост'
      case 'decrease':
        return 'Снижение'
      default:
        return 'Стабильно'
    }
  }

  const getDirectionClass = (direction) => {
    switch (direction) {
      case 'increase':
        return 'result-card__direction--increase'
      case 'decrease':
        return 'result-card__direction--decrease'
      default:
        return 'result-card__direction--stable'
    }
  }

  const getConfidenceClass = (confidence) => {
    switch (confidence) {
      case 'high':
        return 'result-card__confidence--high'
      case 'medium':
        return 'result-card__confidence--medium'
      default:
        return 'result-card__confidence--low'
    }
  }

  const getConfidenceText = (confidence) => {
    switch (confidence) {
      case 'high':
        return 'Высокая'
      case 'medium':
        return 'Средняя'
      default:
        return 'Низкая'
    }
  }

  return (
    <div className="result-card">
      <div className="result-card__header">
        <h2 className="result-card__title">Результаты анализа</h2>
      </div>

      <div className="result-card__community">
        <div className="result-card__community-info">
          <h3 className="result-card__community-name">{community_name}</h3>
          <p className="result-card__community-members">
            {members_count?.toLocaleString('ru-RU')} подписчиков
          </p>
        </div>
      </div>

      <div className="result-card__news">
        <h4 className="result-card__section-title">Новость</h4>
        <p className="result-card__news-text">{news_text}</p>
      </div>

      <div className="result-card__prediction">
        <div className={`result-card__direction ${getDirectionClass(prediction.direction)}`}>
          <span className="result-card__direction-icon">{getDirectionIcon(prediction.direction)}</span>
          <span className="result-card__direction-text">{getDirectionText(prediction.direction)}</span>
        </div>

        <div className="result-card__metrics">
          <div className="result-card__metric">
            <span className="result-card__metric-label">Изменение</span>
            <span className="result-card__metric-value">
              {prediction.predicted_change_percent > 0 ? '+' : ''}
              {prediction.predicted_change_percent.toFixed(2)}%
            </span>
          </div>
          <div className="result-card__metric">
            <span className="result-card__metric-label">Подписчиков</span>
            <span className="result-card__metric-value">
              {prediction.predicted_change_abs > 0 ? '+' : ''}
              {prediction.predicted_change_abs.toLocaleString('ru-RU')}
            </span>
          </div>
          <div className="result-card__metric">
            <span className="result-card__metric-label">Уверенность</span>
            <span className={`result-card__metric-value ${getConfidenceClass(prediction.confidence)}`}>
              {getConfidenceText(prediction.confidence)}
            </span>
          </div>
        </div>
      </div>

      <div className="result-card__reasoning">
        <h4 className="result-card__section-title">Обоснование</h4>
        <p className="result-card__reasoning-text">{prediction.reasoning}</p>
      </div>

      <div className="result-card__factors">
        <h4 className="result-card__section-title">Ключевые факторы</h4>
        <ul className="result-card__factors-list">
          {prediction.factors.map((factor, index) => (
            <li key={index} className="result-card__factor">
              {factor}
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}

export default ResultCard
