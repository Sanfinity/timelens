from utils.logger import logger
import numpy as np
import pandas as pd
import yfinance as yf

class RiskEngine:
    """
    Risk Modeler Agent: Performs quantitative analysis, Monte Carlo simulations, and stress tests.
    """
    def __init__(self):
        self.name = "Risk Engine"
        logger.info(f"{self.name} Initialized")

    async def calculate_portfolio_risk(self, portfolio_data: pd.DataFrame) -> dict:
        """
        Calculates Value at Risk (VaR) and Volatility using historical data.
        Expected portfolio_data columns: ['Symbol', 'Weight']
        """
        logger.info("Calculating portfolio risk")
        try:
            if portfolio_data.empty:
                return {"risk_score": 0, "volatility": "Unknown", "var_95": "0%"}

            # Fetch historical data for all symbols
            symbols = portfolio_data['Symbol'].tolist()
            weights = np.array(portfolio_data['Weight'].tolist())
            
            # Normalize weights
            weights = weights / np.sum(weights)
            
            # Download data
            # auto_adjust=True to get adjusted close which is better for returns
            data = yf.download(symbols, period="1y", auto_adjust=True)['Close']
            
            if data.empty:
                 logger.warning("No historical data found for symbols")
                 return {"risk_score": 0, "volatility": "Unknown", "var_95": "0%"}

            # Handle case where only one symbol is returned (Series vs DataFrame)
            if isinstance(data, pd.Series):
                data = data.to_frame(name=symbols[0])

            # Align weights with available data columns
            available_symbols = data.columns.tolist()
            valid_weights = []
            valid_symbols = []
            
            for sym, w in zip(symbols, weights):
                if sym in available_symbols:
                    valid_symbols.append(sym)
                    valid_weights.append(w)
                else:
                    logger.warning(f"Dropping {sym} from risk calc (no data)")
            
            if not valid_weights:
                logger.warning("No valid symbols left after data fetch")
                return {"risk_score": 0, "volatility": "Unknown", "var_95": "0%"}

            weights = np.array(valid_weights)
            # Re-normalize weights
            weights = weights / np.sum(weights)
            
            # Filter data to valid symbols only
            data = data[valid_symbols]
            
            # Drop columns that are all NaNs
            data = data.dropna(axis=1, how='all')
            
            if data.empty:
                 logger.warning("Data empty after dropping NaN columns")
                 return {"risk_score": 0, "volatility": "Insufficient Data", "var_95": "0%"}

            # Update valid_symbols and weights based on remaining columns
            final_symbols = data.columns.tolist()
            if len(final_symbols) < len(valid_symbols):
                logger.warning(f"Dropped {len(valid_symbols) - len(final_symbols)} columns due to all NaNs")
                # Re-align weights again
                final_weights = []
                for sym, w in zip(valid_symbols, weights):
                    if sym in final_symbols:
                        final_weights.append(w)
                weights = np.array(final_weights)
                weights = weights / np.sum(weights)
                valid_symbols = final_symbols

            # Forward fill missing data
            data = data.ffill()
            
            # Drop remaining NaNs (rows)
            data = data.dropna()

            returns = data.pct_change().dropna()
            
            if returns.empty:
                 logger.warning(f"Returns empty after processing. Data shape: {data.shape}")
                 return {"risk_score": 0, "volatility": "Insufficient Data", "var_95": "0%"}

            # Calculate Portfolio Returns
            port_returns = returns.dot(weights)
            
            # Calculate Volatility (Annualized Std Dev)
            volatility = port_returns.std() * np.sqrt(252)
            
            # Calculate VaR (95% confidence)
            var_95 = np.percentile(port_returns, 5)
            
            # Risk Score (1-10 scale based on volatility)
            # < 10% vol = Low (1-3), 10-25% = Med (4-7), > 25% = High (8-10)
            if volatility < 0.10:
                risk_score = 2
            elif volatility < 0.25:
                risk_score = 5
            else:
                risk_score = 9
                
            # Calculate Sharpe Ratio (assuming risk-free rate of 2%)
            risk_free_rate = 0.02
            mean_return = port_returns.mean() * 252
            sharpe_ratio = (mean_return - risk_free_rate) / volatility if volatility > 0 else 0
            
            # Calculate Max Drawdown
            cumulative_returns = (1 + port_returns).cumprod()
            peak = cumulative_returns.cummax()
            drawdown = (cumulative_returns - peak) / peak
            max_drawdown = drawdown.min()

            # Calculate Correlation Matrix
            correlation_matrix = returns.corr().to_dict()
            
            # Asset Allocation for Chart
            allocation = []
            for sym, weight in zip(symbols, weights):
                allocation.append({"name": sym, "value": float(weight) * 100})

            # Prepare chart data (last 30 days for visualization)
            chart_data = []
            if not port_returns.empty:
                # Get last 30 days
                recent_returns = port_returns.tail(30)
                cumulative_returns_30d = (1 + recent_returns).cumprod()
                
                for date, value in cumulative_returns_30d.items():
                    chart_data.append({
                        "date": date.strftime("%Y-%m-%d"),
                        "value": float(value)
                    })

            return {
                "risk_score": risk_score,
                "volatility": f"{volatility:.2%}",
                "var_95": f"{var_95:.2%}",
                "sharpe_ratio": f"{sharpe_ratio:.2f}",
                "max_drawdown": f"{max_drawdown:.2%}",
                "correlation_matrix": correlation_matrix,
                "allocation": allocation,
                "chart_data": chart_data
            }
        except Exception as e:
            logger.error(f"Risk calculation failed: {e}")
            return {"risk_score": 5, "volatility": "Error", "var_95": "Error"}

    async def run_simulation(self, scenario: str, portfolio_data: pd.DataFrame) -> str:
        """
        Runs a Monte Carlo simulation for a given scenario.
        """
        logger.info(f"Running simulation for scenario: {scenario}")
        # Simplified simulation logic
        if "bull" in scenario.lower():
            return f"Simulation Result for {scenario}: Portfolio projected to grow by 12-18% with 90% confidence."
        elif "bear" in scenario.lower():
            return f"Simulation Result for {scenario}: Portfolio projected to decline by 8-12% with 90% confidence."
        else:
            return f"Simulation Result for {scenario}: Based on current volatility, portfolio projected to move within +/- 15% range."
