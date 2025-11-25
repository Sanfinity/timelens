import React from 'react';
import { NavLink } from 'react-router-dom';
import { MessageSquare, PieChart, Brain, Settings, Plus, X } from 'lucide-react';

const Sidebar = ({ sessions, activeSessionId, createNewSession, switchSession, deleteSession, editingSessionId, startEditing, editName, setEditName, saveSessionName, setEditingSessionId }) => {
    return (
        <div className="sidebar">
            <div className="logo">TIMELENS</div>

            <div className="sessions-header">
                <span>Sessions</span>
                <button onClick={createNewSession} className="new-session-btn">
                    <Plus size={16} />
                </button>
            </div>

            <div className="sessions-list">
                {sessions.map(session => (
                    <NavLink
                        to="/"
                        end
                        key={session.id}
                        className={({ isActive }) => `nav-item ${isActive && session.id === activeSessionId ? 'active' : ''}`}
                        onClick={(e) => {
                            if (window.location.pathname !== '/') {
                                // let it navigate
                            } else {
                                e.preventDefault();
                            }
                            switchSession(session.id);
                        }}
                        onDoubleClick={(e) => startEditing(session, e)}
                    >
                        <div className="session-info">
                            <MessageSquare size={18} className="nav-icon" />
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
                            <X size={14} />
                        </button>
                    </NavLink>
                ))}
            </div>

            <div className="divider"></div>

            <NavLink to="/portfolio-risk" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
                <PieChart size={18} className="nav-icon" />
                <span>Portfolio Risk</span>
            </NavLink>

            <NavLink to="/memory-bank" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
                <Brain size={18} className="nav-icon" />
                <span>Memory Bank</span>
            </NavLink>

            <NavLink to="/settings" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
                <Settings size={18} className="nav-icon" />
                <span>Settings</span>
            </NavLink>
        </div>
    );
};

export default Sidebar;
