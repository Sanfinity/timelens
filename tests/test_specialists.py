import asyncio
from agents.fundamental_analyst import FundamentalAnalyst
from agents.technical_analyst import TechnicalAnalyst
from agents.sentiment_analyst import SentimentAnalyst
from agents.fixed_income_analyst import FixedIncomeAnalyst
from agents.commodity_analyst import CommodityAnalyst

async def test_specialists():
    print("\n=== Testing Specialized Analyst Agents ===\n")
    
    # 1. Fundamental Analyst
    print("[Fundamental Analyst] Analyzing AAPL...")
    fund = FundamentalAnalyst()
    res = await fund.analyze_stock_health("AAPL")
    print(f"Assessment: {res.get('assessment')} ({res.get('reason')})")
    
    # 2. Technical Analyst
    print("\n[Technical Analyst] Analyzing AAPL...")
    tech = TechnicalAnalyst()
    res = await tech.analyze_price_action("AAPL")
    print(f"Trend: {res.get('trend')} ({res.get('signal')})")
    
    # 3. Sentiment Analyst
    print("\n[Sentiment Analyst] Analyzing AAPL...")
    sent = SentimentAnalyst()
    res = sent.analyze_market_mood("AAPL")
    print(f"Summary Length: {len(res.get('summary', ''))}")
    
    # 4. Fixed Income Analyst
    print("\n[Fixed Income Analyst] Analyzing Bonds (AGG)...")
    bonds = FixedIncomeAnalyst()
    res = await bonds.analyze_bonds("AGG")
    print(f"Assessment: {res.get('assessment')} (Yield: {res.get('yield')})")
    
    print("\n[Fixed Income Analyst] Fetching FD Rates...")
    fds = bonds.get_fd_rates()
    print(f"FD Rates Snippet: {fds[:100]}...")
    
    # 5. Commodity Analyst
    print("\n[Commodity Analyst] Analyzing Gold...")
    comm = CommodityAnalyst()
    res = await comm.analyze_gold()
    print(f"Gold Trend: {res.get('trend')} (1y Change: {res.get('1y_change')})")

    print("\n=== Validation Complete ===")

if __name__ == "__main__":
    asyncio.run(test_specialists())
