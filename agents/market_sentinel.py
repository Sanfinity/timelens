from utils.logger import logger
from tools.search_tool import search_web

class MarketSentinel:
    """
    Market Analyst Agent: Scans the web for news, sentiment, and macroeconomic trends.
    """
    def __init__(self):
        self.name = "Market Sentinel"
        logger.info(f"{self.name} Initialized")

    def analyze_sentiment(self, symbol: str) -> dict:
        """
        Analyzes sentiment for a given asset by searching for recent news and analyst ratings.
        """
        logger.info(f"Analyzing sentiment for {symbol}")
        try:
            # Search for general news sentiment
            news_results = search_web(f"{symbol} stock news sentiment analysis", num_results=3)
            
            # Search for analyst ratings and price targets
            analyst_results = search_web(f"{symbol} stock analyst ratings price target buy sell", num_results=3)
            
            combined_summary = f"**Recent News:**\n{news_results}\n\n**Analyst Ratings:**\n{analyst_results}"
            
            return {
                "sentiment": "Analysis Required", 
                "score": 0.0, 
                "summary": combined_summary
            }
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {e}")
            return {"sentiment": "Error", "score": 0.0, "summary": str(e)}

    def get_market_trends(self) -> str:
        """
        Fetches general market trends.
        """
        logger.info("Fetching market trends")
        try:
            return search_web("current stock market trends summary", num_results=3)
        except Exception as e:
            logger.error(f"Trend fetch failed: {e}")
            return "Error fetching trends."
