from utils.logger import logger
from agents.data_scout import DataScout

class TechnicalAnalyst:
    """
    Technical Analyst Agent: Evaluates price action and chart patterns.
    """
    def __init__(self):
        self.name = "Technical Analyst"
        self.scout = DataScout()
        logger.info(f"{self.name} Initialized")

    async def analyze_price_action(self, symbol: str) -> dict:
        """
        Evaluates if a stock is Bullish or Bearish based on technicals.
        """
        logger.info(f"Analyzing technicals for {symbol}")
        try:
            data = await self.scout.get_technicals(symbol)
            if not data:
                return {"status": "Error", "reason": "No data found"}

            rsi = data.get('rsi_14')
            macd = data.get('macd')
            signal = data.get('macd_signal')
            
            trend = "Neutral"
            signal_desc = "No clear signal."
            
            if rsi and macd and signal:
                if rsi > 70:
                    trend = "Bearish (Overbought)"
                    signal_desc = f"RSI is {rsi:.2f} (High). Potential reversal."
                elif rsi < 30:
                    trend = "Bullish (Oversold)"
                    signal_desc = f"RSI is {rsi:.2f} (Low). Potential bounce."
                elif macd > signal:
                    trend = "Bullish"
                    signal_desc = "MACD is above Signal line."
                elif macd < signal:
                    trend = "Bearish"
                    signal_desc = "MACD is below Signal line."
            
            return {
                "symbol": symbol,
                "trend": trend,
                "signal": signal_desc,
                "indicators": data
            }
        except Exception as e:
            logger.error(f"Technical analysis failed: {e}")
            return {"status": "Error", "reason": str(e)}
