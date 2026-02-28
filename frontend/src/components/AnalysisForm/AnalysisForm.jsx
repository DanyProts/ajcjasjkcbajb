import React, { useState } from 'react'
import './AnalysisForm.scss'

function AnalysisForm({ onSubmit, disabled }) {
  const [formData, setFormData] = useState({
    community_id: '',
    news_text: '',
    news_date: '',
    prediction_date: '',
    model: 'openai/gpt-4o-mini'
  })

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    onSubmit(formData)
  }

  return (
    <form className="analysis-form" onSubmit={handleSubmit}>
      <div className="analysis-form__card">
        <h2 className="analysis-form__title">Параметры анализа</h2>
        
        <div className="analysis-form__grid">
          <div className="analysis-form__field">
            <label className="analysis-form__label" htmlFor="community_id">
              ID или screen_name сообщества
            </label>
            <input
              type="text"
              id="community_id"
              name="community_id"
              className="analysis-form__input"
              placeholder="ovsyanochan"
              value={formData.community_id}
              onChange={handleChange}
              required
              disabled={disabled}
            />
          </div>

          <div className="analysis-form__field analysis-form__field--full">
            <label className="analysis-form__label" htmlFor="news_text">
              Текст новости
            </label>
            <textarea
              id="news_text"
              name="news_text"
              className="analysis-form__textarea"
              placeholder="Мы запускаем новый конкурс с призами на 100 000 рублей!"
              value={formData.news_text}
              onChange={handleChange}
              required
              disabled={disabled}
              rows="4"
            />
          </div>

          <div className="analysis-form__field">
            <label className="analysis-form__label" htmlFor="news_date">
              Дата новости
            </label>
            <input
              type="date"
              id="news_date"
              name="news_date"
              className="analysis-form__input"
              value={formData.news_date}
              onChange={handleChange}
              required
              disabled={disabled}
            />
          </div>

          <div className="analysis-form__field">
            <label className="analysis-form__label" htmlFor="prediction_date">
              Дата прогноза
            </label>
            <input
              type="date"
              id="prediction_date"
              name="prediction_date"
              className="analysis-form__input"
              value={formData.prediction_date}
              onChange={handleChange}
              required
              disabled={disabled}
            />
          </div>

          <div className="analysis-form__field analysis-form__field--full">
            <label className="analysis-form__label" htmlFor="model">
              Модель AI
            </label>
            <select
              id="model"
              name="model"
              className="analysis-form__select"
              value={formData.model}
              onChange={handleChange}
              disabled={disabled}
            >
              <option value="openai/gpt-4o-mini">GPT-4o Mini</option>
              <option value="openai/gpt-4o">GPT-4o</option>
              <option value="openai/gpt-4-turbo">GPT-4 Turbo</option>
            </select>
          </div>
        </div>

        <button 
          type="submit" 
          className="analysis-form__button"
          disabled={disabled}
        >
          {disabled ? 'Анализ...' : 'Анализировать'}
        </button>
      </div>
    </form>
  )
}

export default AnalysisForm
