import asyncio
from agents.data_scout import DataScout
from agents.market_sentinel import MarketSentinel
from agents.investment_recommender import InvestmentRecommender

async def test_intelligence():
    print("\n--- Testing Intelligence Upgrades ---")
    
    # 1. Data Scout - Fundamentals & Technicals
    scout = DataScout()
    print("\n[Data Scout] Fetching Fundamentals for NVDA...")
    fund = await scout.get_fundamentals("NVDA")
    print(f"P/E: {fund.get('pe_ratio')}, Market Cap: {fund.get('market_cap')}")
    
    print("\n[Data Scout] Calculating Technicals for NVDA...")
    tech = await scout.get_technicals("NVDA")
    print(f"RSI: {tech.get('rsi_14')}, MACD: {tech.get('macd')}")
    
    # 2. Market Sentinel - Analyst Ratings
    sentinel = MarketSentinel()
    print("\n[Market Sentinel] Analyzing Sentiment for NVDA...")
    sentiment = sentinel.analyze_sentiment("NVDA")
    print(f"Summary Length: {len(sentiment['summary'])}")
    print(f"Snippet: {sentiment['summary'][:100]}...")
    
    # 3. Investment Recommender
    recommender = InvestmentRecommender()
    print("\n[Investment Recommender] Getting Recommendations (Medium Risk, Income)...")
    recs = recommender.recommend_assets("Medium", "Income")
    print(f"Recommendations:\n{recs[:200]}...")

if __name__ == "__main__":
    asyncio.run(test_intelligence())
