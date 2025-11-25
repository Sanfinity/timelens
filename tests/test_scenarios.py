import asyncio
import json
from agents.data_scout import DataScout
from agents.market_sentinel import MarketSentinel
from agents.investment_recommender import InvestmentRecommender
from agents.risk_engine import RiskEngine
import pandas as pd

async def run_scenarios():
    print("=== TIMELENS AGENT VALIDATION SUITE ===\n")
    
    scout = DataScout()
    sentinel = MarketSentinel()
    recommender = InvestmentRecommender()
    risk_engine = RiskEngine()

    # --- Scenario 1: Investment Recommendations ---
    print("--- Scenario 1: Investment Recommendations ---")
    profiles = [
        ("Low", "Income"),
        ("High", "Growth"),
        ("Medium", "Balanced")
    ]
    
    for risk, goal in profiles:
        print(f"\n[Profile: {risk} Risk, {goal} Goal]")
        recs = recommender.recommend_assets(risk, goal)
        if "2025" in recs:
            print(f"✅ Year Check Passed (2025 found)")
        else:
            print(f"❌ Year Check Failed")
        print(f"Snippet: {recs[:100]}...")

    # --- Scenario 2: Deep Stock Analysis ---
    print("\n--- Scenario 2: Deep Stock Analysis (AAPL) ---")
    symbol = "AAPL"
    
    # Fundamentals
    fund = await scout.get_fundamentals(symbol)
    print(f"Fundamentals: P/E={fund.get('pe_ratio')}, Cap={fund.get('market_cap')}")
    if fund.get('pe_ratio') != 'N/A':
        print("✅ Fundamentals Fetched")
    else:
        print("❌ Fundamentals Missing")

    # Technicals
    tech = await scout.get_technicals(symbol)
    print(f"Technicals: RSI={tech.get('rsi_14')}, MACD={tech.get('macd')}")
    if tech.get('rsi_14'):
        print("✅ Technicals Calculated")
    else:
        print("❌ Technicals Failed")

    # Sentiment
    print(f"Analyzing Sentiment for {symbol}...")
    sentiment = sentinel.analyze_sentiment(symbol)
    if "Analyst Ratings" in sentiment['summary']:
        print("✅ Analyst Ratings Found")
    else:
        print("❌ Analyst Ratings Missing")

    # --- Scenario 3: Risk Calculation ---
    print("\n--- Scenario 3: Portfolio Risk ---")
    portfolio = pd.DataFrame([
        {"Symbol": "SPY", "Weight": 0.5},
        {"Symbol": "BND", "Weight": 0.5}
    ])
    risk = await risk_engine.calculate_portfolio_risk(portfolio)
    print(f"Risk Score: {risk.get('risk_score')}")
    print(f"VaR 95%: {risk.get('var_95')}")
    if risk.get('risk_score') is not None:
        print("✅ Risk Calculated")
    else:
        print("❌ Risk Calculation Failed")

    print("\n=== VALIDATION COMPLETE ===")

if __name__ == "__main__":
    asyncio.run(run_scenarios())
