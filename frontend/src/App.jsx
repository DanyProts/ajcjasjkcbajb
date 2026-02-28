import React, { useState } from 'react'
import { storage } from './utils/storage'
import { API_BASE } from './utils/api'
import Header from './components/Header/Header'
import AnalysisForm from './components/AnalysisForm/AnalysisForm'
import ResultCard from './components/ResultCard/ResultCard'
import LoadingSpinner from './components/LoadingSpinner/LoadingSpinner'
import ErrorMessage from './components/ErrorMessage/ErrorMessage'
import SettingsModal from './components/SettingsModal/SettingsModal'
import './App.scss'

function App() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [result, setResult] = useState(null)
  const [settingsOpen, setSettingsOpen] = useState(false)

  const getSettings = async () => {
    return await storage.get('appSettings')
  }

  const handleAnalyze = async (formData) => {
    console.group('[pipeline] Starting analysis')
    console.log('[pipeline] Form data:', formData)

    const settings = await getSettings()

    if (!settings || !settings.vkToken || !settings.llmApiToken) {
      console.warn('[pipeline] Tokens not configured')
      console.groupEnd()
      setError('Пожалуйста, настройте токены в настройках (⚙️)')
      return
    }

    console.log('[pipeline] Settings loaded:', {
      llmProviderHost: settings.llmProviderHost,
      llmModel: settings.llmModel,
      vkTokenSet: !!settings.vkToken,
      llmTokenSet: !!settings.llmApiToken,
    })

    setLoading(true)
    setError(null)
    setResult(null)

    const url = `${API_BASE}/api/analyze-channel`
    console.log('[pipeline] POST', url)

    try {
      const t0 = performance.now()
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-VK-Token': settings.vkToken,
          'X-LLM-Provider-Host': settings.llmProviderHost,
          'X-LLM-API-Token': settings.llmApiToken,
          'X-LLM-Model': settings.llmModel,
        },
        body: JSON.stringify(formData),
      })

      const elapsed = ((performance.now() - t0) / 1000).toFixed(2)
      console.log(`[pipeline] Response: HTTP ${response.status} (${elapsed}s)`)

      if (!response.ok) {
        const errorData = await response.json()
        console.error('[pipeline] Backend error:', errorData)
        throw new Error(errorData.detail || 'Ошибка при анализе канала')
      }

      const data = await response.json()
      console.log('[pipeline] Result:', data)
      console.groupEnd()
      setResult(data)
    } catch (err) {
      console.error('[pipeline] Error:', err.message)
      console.groupEnd()
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <Header onSettingsClick={() => setSettingsOpen(true)} />
      
      <main className="app__main">
        <div className="container">
          <div className="app__content">
            <AnalysisForm onSubmit={handleAnalyze} disabled={loading} />
            
            {loading && <LoadingSpinner />}
            
            {error && <ErrorMessage message={error} onClose={() => setError(null)} />}
            
            {result && <ResultCard data={result} />}
          </div>
        </div>
      </main>

      <SettingsModal 
        isOpen={settingsOpen} 
        onClose={() => setSettingsOpen(false)} 
      />
    </div>
  )
}

export default App
