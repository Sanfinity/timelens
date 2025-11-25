from utils.logger import logger
from tools.search_tool import search_web

class SentimentAnalyst:
    """
    Sentiment Analyst Agent: Evaluates market mood via news and social signals.
    """
    def __init__(self):
        self.name = "Sentiment Analyst"
        logger.info(f"{self.name} Initialized")

    def analyze_market_mood(self, symbol: str) -> dict:
        """
        Analyzes sentiment for a given asset.
        """
        logger.info(f"Analyzing sentiment for {symbol}")
        try:
            # Search for general news sentiment
            news_results = search_web(f"{symbol} stock news sentiment analysis", num_results=3)
            
            # Search for analyst ratings
            analyst_results = search_web(f"{symbol} stock analyst ratings price target buy sell", num_results=3)
            
            combined_summary = f"**Recent News:**\n{news_results}\n\n**Analyst Ratings:**\n{analyst_results}"
            
            # In a real system, we'd use an LLM to score this text.
            # For now, we return the raw data for the Orchestrator to synthesize.
            return {
                "symbol": symbol,
                "sentiment": "Analysis Required", 
                "summary": combined_summary
            }
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {e}")
            return {"status": "Error", "reason": str(e)}
