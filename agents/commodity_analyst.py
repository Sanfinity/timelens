from utils.logger import logger
from agents.data_scout import DataScout

class CommodityAnalyst:
    """
    Commodity Analyst Agent: Evaluates Gold, Silver, and Oil.
    """
    def __init__(self):
        self.name = "Commodity Analyst"
        self.scout = DataScout()
        logger.info(f"{self.name} Initialized")

    async def analyze_gold(self) -> dict:
        """Analyzes Gold (GC=F)."""
        return await self._analyze_commodity("GC=F", "Gold")

    async def analyze_silver(self) -> dict:
        """Analyzes Silver (SI=F)."""
        return await self._analyze_commodity("SI=F", "Silver")
    
    async def analyze_oil(self) -> dict:
        """Analyzes Crude Oil (CL=F)."""
        return await self._analyze_commodity("CL=F", "Crude Oil")

    async def _analyze_commodity(self, symbol: str, name: str) -> dict:
        logger.info(f"Analyzing {name} ({symbol})")
        try:
            price = await self.scout.get_current_price(symbol)
            # Get 1 year history for simple trend
            hist = await self.scout.get_stock_data(symbol, period="1y")
            
            trend = "Neutral"
            change = "0%"
            
            if not hist.empty:
                start_price = hist['Close'].iloc[0]
                end_price = hist['Close'].iloc[-1]
                pct_change = ((end_price - start_price) / start_price) * 100
                change = f"{pct_change:.2f}%"
                
                if pct_change > 10:
                    trend = "Bullish"
                elif pct_change < -10:
                    trend = "Bearish"
            
            return {
                "commodity": name,
                "symbol": symbol,
                "price": price,
                "1y_change": change,
                "trend": trend
            }
        except Exception as e:
            logger.error(f"Commodity analysis failed: {e}")
            return {"status": "Error", "reason": str(e)}
