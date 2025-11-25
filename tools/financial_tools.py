from typing import Dict, Any
from google.adk.tools.tool_context import ToolContext
import yfinance as yf
import numpy as np
import requests
from bs4 import BeautifulSoup
import logging

from agents.data_scout import DataScout
from agents.risk_engine import RiskEngine
from agents.market_sentinel import MarketSentinel
import pandas as pd
import json

# Initialize Agents
data_scout = DataScout()
risk_engine = RiskEngine()
market_sentinel = MarketSentinel()

# --- Data Scout Tools ---
async def get_stock_price(symbol: str) -> float:
    """
    Fetches the current price of a stock.
    Args:
        symbol: The stock ticker symbol (e.g., AAPL).
    """
    return await data_scout.get_current_price(symbol)

async def get_crypto_price(symbol: str) -> float:
    """
    Fetches the current price of a cryptocurrency.
    Args:
        symbol: The crypto ticker (e.g., BTC, ETH).
    """
    return await data_scout.get_crypto_data(symbol)

async def get_bond_data(symbol: str) -> str:
    """
    Fetches bond ETF data.
    Args:
        symbol: The bond ETF ticker (e.g., AGG).
    """
    data = await data_scout.get_bond_data(symbol)
    return json.dumps(data)

async def get_mutual_fund_data(symbol: str) -> str:
    """
    Fetches Mutual Fund data.
    Args:
        symbol: The mutual fund ticker.
    """
    data = await data_scout.get_mutual_fund_data(symbol)
    return json.dumps(data)

async def get_exchange_rate(base_currency: str, target_currency: str) -> float:
    """
    Fetches the exchange rate between two currencies.
    Args:
        base_currency: The base currency code (e.g., USD).
        target_currency: The target currency code (e.g., INR).
    """
    # Using DataScout's underlying logic or yfinance directly here is fine, 
    # but let's keep it simple as it was working.
    # Ideally DataScout should handle this too, but for now we keep the working implementation
    # or wrap it. Let's wrap it for consistency if we want, but the previous impl was fine.
    # Actually, let's just use the previous implementation for now to minimize risk, 
    # as DataScout doesn't have explicit forex method yet.
    try:
        ticker_symbol = f"{base_currency}{target_currency}=X"
        return await data_scout.get_current_price(ticker_symbol)
    except:
        return 1.0

# --- Risk Engine Tools ---
async def calculate_portfolio_risk(portfolio_json: str) -> str:
    """
    Calculates the risk score for a given portfolio.
    Args:
        portfolio_json: JSON string of portfolio [{"Symbol": "AAPL", "Weight": 0.5}, ...]
    """
    try:
        data = json.loads(portfolio_json)
        df = pd.DataFrame(data)
        result = await risk_engine.calculate_portfolio_risk(df)
        return json.dumps(result)
    except Exception as e:
        return f"Error calculating risk: {str(e)}"

# --- Market Sentinel Tools ---
def search_market_trends(query: str) -> str:
    """
    Searches for current market trends.
    Args:
        query: The search query.
    """
    return market_sentinel.get_market_trends()

def analyze_sentiment(symbol: str) -> str:
    """
    Analyzes sentiment for a stock.
    Args:
        symbol: The stock ticker.
    """
    result = market_sentinel.analyze_sentiment(symbol)
    return json.dumps(result)

# --- Deep Analysis Tools ---
async def get_financial_metrics(symbol: str) -> str:
    """
    Fetches fundamental financial metrics (P/E, Market Cap, EPS, etc.).
    Args:
        symbol: The stock ticker.
    """
    data = await data_scout.get_fundamentals(symbol)
    return json.dumps(data)

async def get_technical_indicators(symbol: str) -> str:
    """
    Calculates technical indicators (RSI, MACD, SMA).
    Args:
        symbol: The stock ticker.
    """
    data = await data_scout.get_technicals(symbol)
    return json.dumps(data)

# --- Investment Recommender Tools ---
from agents.investment_recommender import InvestmentRecommender
investment_recommender = InvestmentRecommender()

def get_investment_recommendations(risk_level: str, goal: str) -> str:
    """
    Provides concrete investment recommendations.
    Args:
        risk_level: "Low", "Medium", or "High".
        goal: "Growth", "Income", or "Safety".
    """
    # Direct mapping for simple recommendations if the agent is too complex or fails
    recommendations = {
        "Low": {
            "Safety": "70% Fixed Deposits, 20% Liquid Funds, 10% Gold",
            "Income": "60% Debt Funds, 30% FDs, 10% Conservative Hybrid Funds",
            "Growth": "50% Conservative Hybrid Funds, 30% Large Cap Index Funds, 20% Debt Funds"
        },
        "Medium": {
            "Safety": "50% Debt Funds, 30% Balanced Advantage Funds, 20% Large Cap Funds",
            "Income": "40% Corporate Bond Funds, 40% Equity Savings Funds, 20% REITs",
            "Growth": "50% Flexi Cap Funds, 30% Large Cap Funds, 20% Gold/Debt"
        },
        "High": {
            "Safety": "Not recommended for High risk. But if needed: 50% Balanced Advantage, 50% Large Cap",
            "Income": "40% Dividend Yield Funds, 40% Mid Cap Funds, 20% REITs",
            "Growth": "40% Mid Cap Funds, 30% Small Cap Funds, 30% Flexi Cap Funds"
        }
    }
    
    # Normalize inputs
    risk = risk_level.capitalize()
    if risk not in ["Low", "Medium", "High"]:
        risk = "Medium"
        
    g = goal.capitalize()
    if g not in ["Safety", "Income", "Growth"]:
        g = "Growth"
        
    return recommendations.get(risk, {}).get(g, "Diversified Equity Fund")

def calculate_compound_interest(principal: float, rate: float, time: float, frequency: int = 1) -> str:
    """
    Calculates compound interest.
    Args:
        principal: Initial amount.
        rate: Annual interest rate (in %).
        time: Time in years.
        frequency: Compounding frequency per year (default 1).
    """
    try:
        amount = principal * (1 + (rate / 100) / frequency) ** (frequency * time)
        interest = amount - principal
        return json.dumps({
            "principal": principal,
            "rate": rate,
            "time": time,
            "amount": round(amount, 2),
            "interest": round(interest, 2)
        })
    except Exception as e:
        return f"Error calculating compound interest: {str(e)}"

# --- Specialized Analyst Tools ---
from agents.fundamental_analyst import FundamentalAnalyst
from agents.technical_analyst import TechnicalAnalyst
from agents.sentiment_analyst import SentimentAnalyst
from agents.fixed_income_analyst import FixedIncomeAnalyst
from agents.commodity_analyst import CommodityAnalyst

fundamental_analyst = FundamentalAnalyst()
technical_analyst = TechnicalAnalyst()
sentiment_analyst = SentimentAnalyst()
fixed_income_analyst = FixedIncomeAnalyst()
commodity_analyst = CommodityAnalyst()

async def analyze_stock_fundamentals(symbol: str) -> str:
    """
    Analyzes stock health (Undervalued/Overvalued) using fundamentals.
    Args:
        symbol: The stock ticker.
    """
    result = await fundamental_analyst.analyze_stock_health(symbol)
    return json.dumps(result)

async def analyze_stock_technicals(symbol: str) -> str:
    """
    Analyzes price action (Bullish/Bearish) using technicals.
    Args:
        symbol: The stock ticker.
    """
    result = await technical_analyst.analyze_price_action(symbol)
    return json.dumps(result)

def analyze_market_sentiment(symbol: str) -> str:
    """
    Analyzes market mood for an asset.
    Args:
        symbol: The stock ticker.
    """
    result = sentiment_analyst.analyze_market_mood(symbol)
    return json.dumps(result)

async def analyze_bond_market(symbol: str = "AGG") -> str:
    """
    Analyzes the bond market via an ETF.
    Args:
        symbol: Bond ETF ticker (default AGG).
    """
    result = await fixed_income_analyst.analyze_bonds(symbol)
    return json.dumps(result)

def get_best_fd_rates() -> str:
    """
    Fetches current Fixed Deposit rates.
    """
    return fixed_income_analyst.get_fd_rates()

async def analyze_commodity_gold() -> str:
    """Analyzes Gold trends."""
    result = await commodity_analyst.analyze_gold()
    return json.dumps(result)

async def analyze_commodity_silver() -> str:
    """Analyzes Silver trends."""
    result = await commodity_analyst.analyze_silver()
    return json.dumps(result)

async def analyze_commodity_oil() -> str:
    """Analyzes Crude Oil trends."""
    result = await commodity_analyst.analyze_oil()
    return json.dumps(result)

from utils.preferences import set_pref, get_pref

# --- Behavioral Mirror Tools ---
def save_user_preference(tool_context: ToolContext, key: str, value: str) -> str:
    """
    Saves a user preference to persistent storage.
    Args:
        key: The preference key (e.g., 'risk_tolerance').
        value: The preference value (e.g., 'low').
    """
    # Save to session state (for immediate context)
    tool_context.state[f"user:{key}"] = value
    
    # Save to persistent file
    set_pref(key, value)
    
    return f"Saved {key}={value} (permanently)"

def get_user_preference(tool_context: ToolContext, key: str) -> str:
    """
    Retrieves a user preference from persistent storage.
    Args:
        key: The preference key.
    """
    # Try session state first
    val = tool_context.state.get(f"user:{key}")
    if val: return val
    
    # Try persistent file
    return get_pref(key, "Not found")

# --- Portfolio Management Tools ---
import os

PORTFOLIO_FILE = "user_portfolio.json"

def manage_portfolio(tool_context: ToolContext, action: str, asset_data: str) -> str:
    """
    Manages the user's investment portfolio.
    Args:
        action: 'add', 'remove', 'view', or 'clear'.
        asset_data: JSON string of asset details (e.g., '{"symbol": "AAPL", "qty": 10, "type": "stock"}'). 
                    For 'view' or 'clear', pass empty string "".
    """
    try:
        # Load existing portfolio
        portfolio = []
        if os.path.exists(PORTFOLIO_FILE):
            with open(PORTFOLIO_FILE, "r") as f:
                portfolio = json.load(f)
        
        if action == "view":
            if not portfolio:
                return "Portfolio is empty."
            return json.dumps(portfolio, indent=2)
        
        elif action == "clear":
            if os.path.exists(PORTFOLIO_FILE):
                os.remove(PORTFOLIO_FILE)
            return "Portfolio cleared."
            
        elif action == "add":
            asset = json.loads(asset_data)
            portfolio.append(asset)
            with open(PORTFOLIO_FILE, "w") as f:
                json.dump(portfolio, f, indent=2)
            return f"Added asset: {asset}"
            
        elif action == "remove":
            # Simple remove by symbol match for now
            target = json.loads(asset_data).get("symbol")
            portfolio = [p for p in portfolio if p.get("symbol") != target]
            with open(PORTFOLIO_FILE, "w") as f:
                json.dump(portfolio, f, indent=2)
            return f"Removed assets with symbol: {target}"
            
        return "Invalid action."
    except Exception as e:
        return f"Portfolio error: {str(e)}"


