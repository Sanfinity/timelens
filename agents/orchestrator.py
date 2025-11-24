from utils.logger import logger
from utils.llm_client import llm_client
from agents.data_scout import DataScout
from agents.market_sentinel import MarketSentinel
from agents.risk_engine import RiskEngine
from agents.behavioral_mirror import BehavioralMirror

class Orchestrator:
    """
    The Lens: Main interface agent. Decomposes queries and delegates to sub-agents.
    """
    def __init__(self):
        self.name = "Orchestrator"
        self.data_scout = DataScout()
        self.market_sentinel = MarketSentinel()
        self.risk_engine = RiskEngine()
        self.behavioral_mirror = BehavioralMirror()
        logger.info(f"{self.name} Initialized")

    async def process_query(self, user_query: str, session) -> str:
        logger.info(f"Processing query: {user_query}")
        session.add_message("user", user_query)
        
        # TODO: Use LLM to decide which agents to call (Router Pattern)
        # For now, simple keyword matching for prototype
        
        response = ""
        
        if "risk" in user_query.lower():
            # Scenario 3: Risk Assessment
            risk_data = await self.risk_engine.calculate_portfolio_risk(None)
            market_trends = await self.market_sentinel.get_market_trends()
            suggestion = await self.behavioral_mirror.provide_suggestion(risk_data['risk_score'])
            response = f"Risk Analysis:\nScore: {risk_data['risk_score']}/10\nTrends: {market_trends}\nSuggestion: {suggestion}"
            session.update_context("last_risk_score", risk_data['risk_score'])
            
        elif "stock" in user_query.lower() or "price" in user_query.lower():
            # Scenario 2: Stock Data
            # Extract symbol (mock extraction)
            symbol = "AAPL" # Default for now
            price = await self.data_scout.get_current_price(symbol)
            response = f"Current price of {symbol} is ${price}"
            session.update_context("last_symbol", symbol)
            
        elif "teach" in user_query.lower() or "explain" in user_query.lower():
            # Scenario 4: Education
            concept = user_query.replace("teach me about", "").replace("explain", "").strip()
            response = await self.behavioral_mirror.explain_concept(concept)
            
        else:
            # General query - ask LLM
            response = await llm_client.generate_text(f"User asked: {user_query}. Answer as a financial assistant.")

        # Save interaction to Session
        session.add_message("bot", response)
        return response
