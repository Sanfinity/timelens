from utils.logger import logger
from agents.data_scout import DataScout
from tools.search_tool import search_web
from datetime import datetime

class FixedIncomeAnalyst:
    """
    Fixed Income Analyst Agent: Evaluates Bonds, FDs, and Treasury Yields.
    """
    def __init__(self):
        self.name = "Fixed Income Analyst"
        self.scout = DataScout()
        logger.info(f"{self.name} Initialized")

    async def analyze_bonds(self, symbol: str = "AGG") -> dict:
        """
        Analyzes a bond ETF (default AGG) to gauge the bond market.
        """
        logger.info(f"Analyzing bonds for {symbol}")
        try:
            data = await self.scout.get_bond_data(symbol)
            if not data:
                return {"status": "Error", "reason": "No data found"}
            
            yield_val = data.get('yield', 0.0)
            price = data.get('price', 0.0)
            
            assessment = "Neutral"
            if yield_val > 0.04: # 4% Yield
                assessment = "Attractive"
            elif yield_val < 0.02:
                assessment = "Unattractive"
                
            return {
                "symbol": symbol,
                "assessment": assessment,
                "yield": f"{yield_val*100:.2f}%",
                "price": price,
                "data": data
            }
        except Exception as e:
            logger.error(f"Bond analysis failed: {e}")
            return {"status": "Error", "reason": str(e)}

    def get_fd_rates(self) -> str:
        """
        Searches for current FD rates.
        """
        logger.info("Fetching FD rates")
        current_year = datetime.now().year
        try:
            results = search_web(f"best fixed deposit rates banks {current_year}", num_results=3)
            return f"**Current FD Rates ({current_year}):**\n{results}"
        except Exception as e:
            logger.error(f"FD fetch failed: {e}")
            return "Error fetching FD rates."
