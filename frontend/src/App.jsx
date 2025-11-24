import { useState, useEffect, useRef } from 'react'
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
    // Ensure the saved active session ID still exists in the current sessions list
    if (savedActiveSessionId && sessions.some(s => s.id === savedActiveSessionId)) {
      return savedActiveSessionId
    }
    return sessions[0].id
  })

  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [editingSessionId, setEditingSessionId] = useState(null)
  const [editName, setEditName] = useState('')
  const messagesEndRef = useRef(null)

  const activeSession = sessions.find(s => s.id === activeSessionId) || sessions[0]
  const messages = activeSession.messages

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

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
      // If deleting the last session, create a new empty one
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

    // Optimistically update UI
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

      // Update with bot response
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
    <div className="app-container">
      <div className="sidebar">
        <div className="logo">TIMELENS</div>

        <div className="sessions-header">
          <span>Sessions</span>
          <button onClick={createNewSession} className="new-session-btn">+</button>
        </div>

        <div className="sessions-list">
          {sessions.map(session => (
            <div
              key={session.id}
              className={`nav-item ${session.id === activeSessionId ? 'active' : ''}`}
              onClick={() => switchSession(session.id)}
              onDoubleClick={(e) => startEditing(session, e)}
            >
              <div className="session-info">
                <span>💬</span>
                {editingSessionId === session.id ? (
                  <input
                    autoFocus
                    value={editName}
                    onChange={(e) => setEditName(e.target.value)}
                    onKeyDown={saveSessionName}
                    onBlur={() => setEditingSessionId(null)}
                    className="session-name-input"
                    onClick={(e) => e.stopPropagation()}
                  />
                ) : (
                  <span className="session-name">{session.name}</span>
                )}
              </div>
              <button
                className="delete-session-btn"
                onClick={(e) => deleteSession(session.id, e)}
                title="Delete Session"
              >
                ×
              </button>
            </div>
          ))}
        </div>

        <div className="divider"></div>

        <div className="nav-item">
          <span>📊</span> Portfolio Risk
        </div>
        <div className="nav-item">
          <span>🧠</span> Memory Bank
        </div>
        <div className="nav-item">
          <span>⚙️</span> Settings
        </div>
      </div>

      <div className="chat-area">
        <div className="chat-header">
          <div className="session-info">
            <h3>TIMELENS</h3>
            <span className="session-badge">{activeSession.name}</span>
          </div>
          <div className="status-indicator">
            <span className="status-dot"></span>
            <span>System Online</span>
          </div>
        </div>

        <div className="chat-messages">
          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.role}`}>
              {msg.content.split('\n').map((line, i) => (
                <p key={i} style={{ margin: '5px 0' }}>{line}</p>
              ))}
            </div>
          ))}
          {isLoading && (
            <div className="message bot">
              <span className="typing-indicator">Analyzing timelines...</span>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <div className="input-area">
          <form onSubmit={handleSubmit} className="input-container">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about your financial future..."
              disabled={isLoading}
            />
            <button type="submit" disabled={isLoading}>
              {isLoading ? 'Scanning...' : 'Send'}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}

export default App
