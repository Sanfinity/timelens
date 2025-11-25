import asyncio
import pandas as pd
from agents.data_scout import DataScout
from agents.market_sentinel import MarketSentinel
from agents.risk_engine import RiskEngine
from utils.logger import logger

async def test_data_scout():
    print("\n--- Testing Data Scout ---")
    scout = DataScout()
    
    # Test Crypto
    btc_price = await scout.get_crypto_data("BTC-USD")
    print(f"BTC Price: ${btc_price}")
    
    # Test Bond
    bond_data = await scout.get_bond_data("AGG")
    print(f"Bond Data (AGG): {bond_data}")
    
    # Test Mutual Fund
    mf_data = await scout.get_mutual_fund_data("VFIAX") # Vanguard 500 Index Fund
    print(f"Mutual Fund Data (VFIAX): {mf_data}")

def test_market_sentinel():
    print("\n--- Testing Market Sentinel ---")
    sentinel = MarketSentinel()
    
    # Test Trends
    trends = sentinel.get_market_trends()
    print(f"Market Trends:\n{trends[:200]}...") # Truncate for display
    
    # Test Sentiment
    sentiment = sentinel.analyze_sentiment("NVDA")
    print(f"Sentiment (NVDA):\n{sentiment['summary'][:200]}...")

async def test_risk_engine():
    print("\n--- Testing Risk Engine ---")
    engine = RiskEngine()
    
    # Test Portfolio Risk
    portfolio = pd.DataFrame([
        {"Symbol": "AAPL", "Weight": 0.4},
        {"Symbol": "MSFT", "Weight": 0.4},
        {"Symbol": "GOOGL", "Weight": 0.2}
    ])
    
    risk = await engine.calculate_portfolio_risk(portfolio)
    print(f"Portfolio Risk: {risk}")

async def main():
    await test_data_scout()
    test_market_sentinel() # Synchronous
    await test_risk_engine()

if __name__ == "__main__":
    asyncio.run(main())
