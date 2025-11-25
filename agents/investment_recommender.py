from utils.logger import logger
from tools.search_tool import search_web
from datetime import datetime

class InvestmentRecommender:
    """
    Investment Advisor Agent: Suggests concrete assets based on risk and goals.
    """
    def __init__(self):
        self.name = "Investment Recommender"
        logger.info(f"{self.name} Initialized")

    def recommend_assets(self, risk_level: str, goal: str) -> str:
        """
        Suggests assets based on risk tolerance and investment goal.
        Args:
            risk_level: e.g., "Low", "Medium", "High"
            goal: e.g., "Growth", "Income", "Safety"
        """
        logger.info(f"Recommending assets for Risk: {risk_level}, Goal: {goal}")
        
        current_year = datetime.now().year
        
        query = ""
        if risk_level.lower() == "low":
            if goal.lower() == "income":
                query = f"best safe high yield savings accounts bonds {current_year}"
            else:
                query = f"best low risk etfs for capital preservation {current_year}"
        elif risk_level.lower() == "medium":
            if goal.lower() == "income":
                query = f"best dividend aristocrats high yield stocks {current_year}"
            else:
                query = f"best balanced growth etfs {current_year}"
        elif risk_level.lower() == "high":
            if goal.lower() == "growth":
                query = f"top high growth tech stocks {current_year}"
            else:
                query = f"best high yield risky assets crypto reits {current_year}"
        else:
            query = f"best investments for {risk_level} risk and {goal} goal {current_year}"

        try:
            results = search_web(query, num_results=4)
            if not results or len(results) < 10:
                # Fallback if search fails
                logger.warning("Search returned empty/short results. Using fallback.")
                if risk_level.lower() == "low":
                    return f"**Fallback Recommendations (Low Risk):**\n- Government Bonds (Treasuries)\n- High Yield Savings Accounts\n- Blue-chip Dividend Stocks (e.g., JNJ, PG)\n- Bond ETFs (e.g., AGG, BND)"
                elif risk_level.lower() == "medium":
                    return f"**Fallback Recommendations (Medium Risk):**\n- S&P 500 Index Funds (VOO, SPY)\n- Balanced Mutual Funds (60/40 Split)\n- Corporate Bonds\n- Dividend Aristocrats"
                else:
                    return f"**Fallback Recommendations (High Risk):**\n- Growth Stocks (Tech, Biotech)\n- Small-Cap ETFs (IWM)\n- Emerging Markets\n- Crypto (Bitcoin, Ethereum) - *High Volatility*"
            
            return f"**Recommendations based on '{risk_level}' risk and '{goal}' goal (Year: {current_year}):**\n\n{results}"
        except Exception as e:
            logger.error(f"Recommendation failed: {e}")
            return "Error fetching recommendations."
