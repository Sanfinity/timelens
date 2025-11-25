import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884d8', '#82ca9d'];

const PortfolioRisk = () => {
    const [riskData, setRiskData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [simulationResult, setSimulationResult] = useState(null);
    const [simulating, setSimulating] = useState(false);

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

    const handleSimulation = async (scenario) => {
        setSimulating(true);
        setSimulationResult(null);
        try {
            const response = await fetch('http://localhost:8000/api/portfolio/simulation', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ scenario }),
            });
            const data = await response.json();
            setSimulationResult(data.result);
        } catch (err) {
            setSimulationResult("Error running simulation.");
        } finally {
            setSimulating(false);
        }
    };

    if (loading) return <div className="page-container loading">Loading risk analysis...</div>;

    if (error) {
        return (
            <div className="page-container">
                <h1 className="page-title">Portfolio Risk Analysis</h1>
                <div className="error-state">
                    <p>Error loading risk data: {error}</p>
                </div>
            </div>
        );
    }

    if (!riskData || riskData.risk_score === null) {
        return (
            <div className="page-container">
                <h1 className="page-title">Portfolio Risk Analysis</h1>
                <div className="empty-state" style={{ textAlign: 'center', padding: '3rem', color: '#6b7280' }}>
                    <h2>No Portfolio Data</h2>
                    <p>Add assets to your portfolio to see risk analysis.</p>
                </div>
            </div>
        );
    }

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
                <div className="metric-card">
                    <h3>Sharpe Ratio</h3>
                    <div className="metric-value">{riskData.sharpe_ratio}</div>
                </div>
                <div className="metric-card">
                    <h3>Max Drawdown</h3>
                    <div className="metric-value" style={{ color: '#ff6b6b' }}>{riskData.max_drawdown}</div>
                </div>
            </div>

            <div className="charts-row" style={{ display: 'flex', gap: '20px', marginTop: '30px', flexWrap: 'wrap' }}>
                <div className="chart-container" style={{ flex: 1, minWidth: '400px' }}>
                    <h3>Projected Performance (30 Days)</h3>
                    <div className="chart-wrapper">
                        <ResponsiveContainer width="100%" height={300}>
                            <AreaChart data={riskData.chart_data}>
                                <defs>
                                    <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                                        <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8} />
                                        <stop offset="95%" stopColor="#8884d8" stopOpacity={0} />
                                    </linearGradient>
                                </defs>
                                <XAxis dataKey="date" stroke="#ccc" tick={{ fontSize: 12 }} />
                                <YAxis stroke="#ccc" tick={{ fontSize: 12 }} />
                                <CartesianGrid strokeDasharray="3 3" stroke="#444" />
                                <Tooltip
                                    contentStyle={{ backgroundColor: '#333', border: 'none', color: '#fff' }}
                                />
                                <Area type="monotone" dataKey="value" stroke="#8884d8" fillOpacity={1} fill="url(#colorValue)" />
                            </AreaChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                <div className="chart-container" style={{ flex: 1, minWidth: '400px' }}>
                    <h3>Asset Allocation</h3>
                    <div className="chart-wrapper">
                        <ResponsiveContainer width="100%" height={300}>
                            <PieChart>
                                <Pie
                                    data={riskData.allocation}
                                    cx="50%"
                                    cy="50%"
                                    innerRadius={60}
                                    outerRadius={100}
                                    fill="#8884d8"
                                    paddingAngle={5}
                                    dataKey="value"
                                >
                                    {riskData.allocation && riskData.allocation.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                    ))}
                                </Pie>
                                <Tooltip contentStyle={{ backgroundColor: '#333', border: 'none', color: '#fff' }} />
                                <Legend />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>

            <div className="scenario-analysis" style={{ marginTop: '30px', padding: '20px', backgroundColor: '#1e1e1e', borderRadius: '8px' }}>
                <h3>Scenario Analysis</h3>
                <p style={{ color: '#aaa', marginBottom: '15px' }}>Simulate how your portfolio might perform under different market conditions.</p>

                <div className="scenario-buttons" style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
                    <button
                        onClick={() => handleSimulation('bull')}
                        disabled={simulating}
                        style={{ padding: '10px 20px', backgroundColor: '#4caf50', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
                    >
                        Bull Market
                    </button>
                    <button
                        onClick={() => handleSimulation('bear')}
                        disabled={simulating}
                        style={{ padding: '10px 20px', backgroundColor: '#f44336', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
                    >
                        Bear Market
                    </button>
                    <button
                        onClick={() => handleSimulation('neutral')}
                        disabled={simulating}
                        style={{ padding: '10px 20px', backgroundColor: '#2196f3', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
                    >
                        Neutral
                    </button>
                </div>

                {simulating && <div className="simulation-loading">Running simulation...</div>}

                {simulationResult && (
                    <div className="simulation-result" style={{ padding: '15px', backgroundColor: '#333', borderRadius: '4px', borderLeft: '4px solid #8884d8' }}>
                        <strong>Simulation Result:</strong> {simulationResult}
                    </div>
                )}
            </div>
        </div>
    );
};

export default PortfolioRisk;
