import React from 'react';
import { Brain } from 'lucide-react';

const MemoryBank = () => {
    return (
        <div className="page-container">
            <h1 className="page-title">Memory Bank</h1>
            <div className="empty-state">
                <Brain size={64} className="empty-icon" />
                <h2>Memory Bank Empty</h2>
                <p>Your financial memories and context will appear here.</p>
            </div>
        </div>
    );
};

export default MemoryBank;
