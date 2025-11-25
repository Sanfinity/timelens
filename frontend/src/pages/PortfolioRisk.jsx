import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const PortfolioRisk = () => {
    const [riskData, setRiskData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchRiskData = async () => {
            try {
                const response = await fetch('http://localhost:8000/api/portfolio/risk');
                if (!response.ok) {
                    throw new Error('Failed to fetch risk data');
                }
                const data = await response.json();
                setRiskData(data);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        fetchRiskData();
    }, []);

    if (loading) return <div className="page-container loading">Loading risk analysis...</div>;
    if (error) return <div className="page-container error">Error: {error}</div>;

    return (
        <div className="page-container">
            <h1 className="page-title">Portfolio Risk Analysis</h1>

            <div className="risk-metrics">
                <div className="metric-card">
                    <h3>Risk Score</h3>
                    <div className={`score-value risk-${riskData.risk_score <= 3 ? 'low' : riskData.risk_score <= 7 ? 'med' : 'high'}`}>
                        {riskData.risk_score}/10
                    </div>
                </div>
                <div className="metric-card">
                    <h3>Volatility (Annualized)</h3>
                    <div className="metric-value">{riskData.volatility}</div>
                </div>
                <div className="metric-card">
                    <h3>VaR (95%)</h3>
                    <div className="metric-value">{riskData.var_95}</div>
                </div>
            </div>

            <div className="chart-container">
                <h3>Projected Performance (30 Days)</h3>
                <div className="chart-wrapper">
                    <ResponsiveContainer width="100%" height={400}>
                        <AreaChart data={riskData.chart_data}>
                            <defs>
                                <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8} />
                                    <stop offset="95%" stopColor="#8884d8" stopOpacity={0} />
                                </linearGradient>
                            </defs>
                            <XAxis dataKey="date" stroke="#ccc" />
                            <YAxis stroke="#ccc" />
                            <CartesianGrid strokeDasharray="3 3" stroke="#444" />
                            <Tooltip
                                contentStyle={{ backgroundColor: '#333', border: 'none', color: '#fff' }}
                            />
                            <Area type="monotone" dataKey="value" stroke="#8884d8" fillOpacity={1} fill="url(#colorValue)" />
                        </AreaChart>
                    </ResponsiveContainer>
                </div>
            </div>
        </div>
    );
};

export default PortfolioRisk;
