from utils.logger import logger
from agents.data_scout import DataScout

class FundamentalAnalyst:
    """
    Fundamental Analyst Agent: Evaluates company health using financial metrics.
    """
    def __init__(self):
        self.name = "Fundamental Analyst"
        self.scout = DataScout()
        logger.info(f"{self.name} Initialized")

    async def analyze_stock_health(self, symbol: str) -> dict:
        """
        Evaluates if a stock is overvalued or undervalued based on fundamentals.
        """
        logger.info(f"Analyzing fundamentals for {symbol}")
        try:
            data = await self.scout.get_fundamentals(symbol)
            if not data:
                return {"status": "Error", "reason": "No data found"}

            pe = data.get('pe_ratio')
            sector = data.get('sector', 'Unknown')
            
            # Simple Rule-Based Analysis (Mock Logic for now, can be expanded)
            assessment = "Neutral"
            reason = "Metrics are within average range."
            
            if pe != 'N/A' and isinstance(pe, (int, float)):
                if pe < 15:
                    assessment = "Undervalued"
                    reason = f"P/E ratio of {pe} is low (typically < 15)."
                elif pe > 50:
                    assessment = "Overvalued"
                    reason = f"P/E ratio of {pe} is high (typically > 50)."
            
            return {
                "symbol": symbol,
                "assessment": assessment,
                "reason": reason,
                "metrics": data
            }
        except Exception as e:
            logger.error(f"Fundamental analysis failed: {e}")
            return {"status": "Error", "reason": str(e)}
