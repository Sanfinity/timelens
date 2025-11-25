import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Chat from './pages/Chat'
import PortfolioRisk from './pages/PortfolioRisk'
import MemoryBank from './pages/MemoryBank'
import Settings from './pages/Settings'
import './App.css'

function App() {
  const [sessions, setSessions] = useState(() => {
    const saved = localStorage.getItem('timelens_sessions')
    if (saved) return JSON.parse(saved)
    return [{
      id: 'session_' + Date.now(),
      name: 'New Session',
      messages: [
        { role: 'bot', content: 'Welcome to TIMELENS. I am your financial foresight engine. How can I help you see the future today?' }
      ]
    }]
  })

  const [activeSessionId, setActiveSessionId] = useState(() => {
    const savedActiveSessionId = localStorage.getItem('timelens_active_session')
    if (savedActiveSessionId && sessions.some(s => s.id === savedActiveSessionId)) {
      return savedActiveSessionId
    }
    return sessions[0].id
  })

  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [editingSessionId, setEditingSessionId] = useState(null)
  const [editName, setEditName] = useState('')

  const activeSession = sessions.find(s => s.id === activeSessionId) || sessions[0]
  const messages = activeSession.messages

  useEffect(() => {
    localStorage.setItem('timelens_sessions', JSON.stringify(sessions))
  }, [sessions])

  useEffect(() => {
    localStorage.setItem('timelens_active_session', activeSessionId)
  }, [activeSessionId])

  const createNewSession = () => {
    const newSession = {
      id: 'session_' + Date.now(),
      name: `Session ${sessions.length + 1}`,
      messages: [
        { role: 'bot', content: 'Welcome to TIMELENS. I am your financial foresight engine. How can I help you see the future today?' }
      ]
    }
    setSessions(prev => [...prev, newSession])
    setActiveSessionId(newSession.id)
  }

  const switchSession = (sessionId) => {
    setActiveSessionId(sessionId)
  }

  const startEditing = (session, e) => {
    e.stopPropagation()
    setEditingSessionId(session.id)
    setEditName(session.name)
  }

  const saveSessionName = (e) => {
    if (e.key === 'Enter') {
      setSessions(prev => prev.map(s =>
        s.id === editingSessionId ? { ...s, name: editName } : s
      ))
      setEditingSessionId(null)
    }
  }

  const deleteSession = (sessionId, e) => {
    e.stopPropagation()
    const newSessions = sessions.filter(s => s.id !== sessionId)

    if (newSessions.length === 0) {
      const newSession = {
        id: 'session_' + Date.now(),
        name: 'New Session',
        messages: [
          { role: 'bot', content: 'Welcome to TIMELENS. I am your financial foresight engine. How can I help you see the future today?' }
        ]
      }
      setSessions([newSession])
      setActiveSessionId(newSession.id)
    } else {
      setSessions(newSessions)
      if (sessionId === activeSessionId) {
        setActiveSessionId(newSessions[0].id)
      }
    }
  }

  const updateActiveSessionMessages = (newMessages) => {
    setSessions(prev => prev.map(session =>
      session.id === activeSessionId
        ? { ...session, messages: newMessages }
        : session
    ))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!input.trim()) return

    const userMessage = { role: 'user', content: input }
    const updatedMessages = [...messages, userMessage]

    updateActiveSessionMessages(updatedMessages)
    setInput('')
    setIsLoading(true)

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: input, session_id: activeSessionId }),
      })

      const data = await response.json()
      const botMessage = { role: 'bot', content: data.response }

      setSessions(prev => prev.map(session =>
        session.id === activeSessionId
          ? { ...session, messages: [...updatedMessages, botMessage] }
          : session
      ))
    } catch (error) {
      console.error('Error:', error)
      const errorMessage = { role: 'bot', content: 'Sorry, I encountered a temporal distortion (Error connecting to backend).' }
      setSessions(prev => prev.map(session =>
        session.id === activeSessionId
          ? { ...session, messages: [...updatedMessages, errorMessage] }
          : session
      ))
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <Router>
      <div className="app-container">
        <Sidebar
          sessions={sessions}
          activeSessionId={activeSessionId}
          createNewSession={createNewSession}
          switchSession={switchSession}
          deleteSession={deleteSession}
          editingSessionId={editingSessionId}
          startEditing={startEditing}
          editName={editName}
          setEditName={setEditName}
          saveSessionName={saveSessionName}
          setEditingSessionId={setEditingSessionId}
        />

        <div className="content-area">
          <Routes>
            <Route path="/" element={
              <Chat
                activeSession={activeSession}
                messages={messages}
                input={input}
                setInput={setInput}
                handleSubmit={handleSubmit}
                isLoading={isLoading}
              />
            } />
            <Route path="/portfolio-risk" element={<PortfolioRisk />} />
            <Route path="/memory-bank" element={<MemoryBank />} />
            <Route path="/settings" element={<Settings />} />
          </Routes>
        </div>
      </div>
    </Router>
  )
}

export default App
