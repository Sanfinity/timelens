import React, { useState, useEffect } from 'react';
import { Brain, Database, Activity, User, AlertCircle } from 'lucide-react';

const MemoryBank = () => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchMemory = async () => {
            try {
                const response = await fetch('http://localhost:8000/api/memory/overview');
                if (!response.ok) {
                    throw new Error('Failed to fetch memory data');
                }
                const result = await response.json();
                setData(result);
            } catch (err) {
                console.error("Error fetching memory:", err);
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        fetchMemory();
    }, []);

    const handleReset = async () => {
        if (window.confirm("Are you sure you want to reset ALL data? This cannot be undone.")) {
            try {
                const response = await fetch('http://localhost:8000/api/reset', {
                    method: 'POST',
                });
                if (response.ok) {
                    alert("Data reset successfully. The page will reload.");
                    window.location.reload();
                } else {
                    alert("Failed to reset data.");
                }
            } catch (err) {
                console.error("Error resetting data:", err);
                alert("Error resetting data.");
            }
        }
    };

    if (loading) {
        return (
            <div className="page-container">
                <h1 className="page-title">Memory Bank</h1>
                <div className="loading-state">Loading memory context...</div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="page-container">
                <h1 className="page-title">Memory Bank</h1>
                <div className="error-state">
                    <AlertCircle size={24} />
                    <p>Error loading memory: {error}</p>
                </div>
            </div>
        );
    }

    return (
        <div className="page-container">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
                <h1 className="page-title" style={{ marginBottom: 0 }}>Memory Bank</h1>
                <button
                    onClick={handleReset}
                    style={{
                        backgroundColor: '#ef4444',
                        color: 'white',
                        border: 'none',
                        padding: '0.5rem 1rem',
                        borderRadius: '0.5rem',
                        cursor: 'pointer',
                        fontWeight: 'bold'
                    }}
                >
                    Reset Data
                </button>
            </div>

            <div className="memory-grid">
                {/* User Profile Section */}
                <div className="memory-card">
                    <div className="card-header">
                        <User size={24} className="card-icon" />
                        <h2>User Profile</h2>
                    </div>
                    <div className="card-content">
                        {data?.user_profile ? (
                            <div className="profile-details">
                                <div className="detail-item">
                                    <span className="label">Risk Tolerance:</span>
                                    <span className="value">{data.user_profile.risk_tolerance || 'Not set'}</span>
                                </div>
                                <div className="detail-item">
                                    <span className="label">Portfolio Items:</span>
                                    <span className="value">{Object.keys(data.user_profile.portfolio || {}).length} assets</span>
                                </div>
                                <div className="detail-item">
                                    <span className="label">History Length:</span>
                                    <span className="value">{data.user_profile.history?.length || 0} interactions</span>
                                </div>
                            </div>
                        ) : (
                            <p>No profile data available.</p>
                        )}
                    </div>
                </div>

                {/* Semantic Memories Section */}
                <div className="memory-card">
                    <div className="card-header">
                        <Database size={24} className="card-icon" />
                        <h2>Semantic Memories</h2>
                    </div>
                    <div className="card-content">
                        {data?.recent_memories && data.recent_memories.length > 0 ? (
                            <ul className="memory-list">
                                {data.recent_memories.map((mem, index) => (
                                    <li key={index} className="memory-item">
                                        "{mem.substring(0, 100)}..."
                                    </li>
                                ))}
                            </ul>
                        ) : (
                            <p className="empty-text">No semantic memories stored yet.</p>
                        )}
                    </div>
                </div>

                {/* System Events Section */}
                <div className="memory-card">
                    <div className="card-header">
                        <Activity size={24} className="card-icon" />
                        <h2>System Events</h2>
                    </div>
                    <div className="card-content">
                        {data?.system_events && data.system_events.length > 0 ? (
                            <ul className="event-list">
                                {data.system_events.slice(-5).reverse().map((event, index) => (
                                    <li key={index} className="event-item">
                                        <span className="event-time">{new Date(event.timestamp).toLocaleTimeString()}</span>
                                        <span className="event-type">{event.type}</span>
                                    </li>
                                ))}
                            </ul>
                        ) : (
                            <p className="empty-text">No recent system events.</p>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default MemoryBank;
