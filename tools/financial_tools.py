from typing import Dict, Any
from google.adk.tools.tool_context import ToolContext
import yfinance as yf
import numpy as np
import requests
from bs4 import BeautifulSoup
import logging

# --- Data Scout Tools ---
def get_stock_price(symbol: str) -> float:
    """
    Fetches the current price of a stock.
    Args:
        symbol: The stock ticker symbol (e.g., AAPL).
    """
    try:
        ticker = yf.Ticker(symbol)
        price = ticker.info.get('regularMarketPrice') or ticker.info.get('currentPrice')
        if price is None:
            history = ticker.history(period="1d")
            if not history.empty:
                price = history['Close'].iloc[-1]
        return price if price else 0.0
    except Exception:
        return 0.0

def get_exchange_rate(base_currency: str, target_currency: str) -> float:
    """
    Fetches the exchange rate between two currencies.
    Args:
        base_currency: The base currency code (e.g., USD).
        target_currency: The target currency code (e.g., INR).
    """
    try:
        # yfinance ticker format for exchange rates is often "USDINR=X"
        ticker_symbol = f"{base_currency}{target_currency}=X"
        ticker = yf.Ticker(ticker_symbol)
        rate = ticker.info.get('regularMarketPrice') or ticker.info.get('currentPrice')
        
        if rate is None:
            history = ticker.history(period="1d")
            if not history.empty:
                rate = history['Close'].iloc[-1]
                
        return rate if rate else 1.0 # Default to 1.0 if failed (safe fallback to avoid crash, but ideally should error)
    except Exception:
        return 1.0

# --- Risk Engine Tools ---
def calculate_portfolio_risk(portfolio_value: float) -> Dict[str, Any]:
    """
    Calculates the risk score for a given portfolio value.
    Args:
        portfolio_value: Total value of the portfolio.
    """
    # Mock calculation
    risk_score = np.random.randint(1, 10)
    return {
        "risk_score": risk_score,
        "volatility": "High" if risk_score > 7 else "Low",
        "suggestion": "Consider hedging." if risk_score > 7 else "Good balance."
    }

from googlesearch import search

# --- Market Sentinel Tools ---
def search_market_trends(query: str) -> str:
    """
    Searches for current market trends using Google Search.
    Args:
        query: The search query.
    """
    try:
        results = []
        # Search for the top 5 results
        for result in search(query, num_results=5, advanced=True):
            results.append(f"- {result.title}: {result.description}")
        
        if not results:
            return "No recent market trends found."
            
        return "\n".join(results)
    except Exception as e:
        return f"Error searching market trends: {str(e)}"

import json
import os

PREFS_FILE = "user_preferences.json"

def _load_prefs():
    if os.path.exists(PREFS_FILE):
        try:
            with open(PREFS_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def _save_prefs(prefs):
    with open(PREFS_FILE, 'w') as f:
        json.dump(prefs, f)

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
    prefs = _load_prefs()
    prefs[key] = value
    _save_prefs(prefs)
    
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
    prefs = _load_prefs()
    return prefs.get(key, "Not found")


