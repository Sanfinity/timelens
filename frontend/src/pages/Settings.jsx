import React from 'react';
import { Settings as SettingsIcon } from 'lucide-react';

const Settings = () => {
    return (
        <div className="page-container">
            <h1 className="page-title">Settings</h1>

            <div className="settings-section">
                <h2>Appearance</h2>
                <div className="setting-item">
                    <label>Theme</label>
                    <select defaultValue="dark">
                        <option value="dark">Dark Mode</option>
                        <option value="light">Light Mode</option>
                    </select>
                </div>
            </div>

            <div className="settings-section">
                <h2>API Configuration</h2>
                <div className="setting-item">
                    <label>Gemini API Key</label>
                    <input type="password" placeholder="••••••••••••••••" disabled />
                    <span className="helper-text">Managed via environment variables</span>
                </div>
            </div>
        </div>
    );
};

export default Settings;
