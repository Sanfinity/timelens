from utils.logger import logger
from memory.user_context import UserContext

class BehavioralMirror:
    """
    Behavioral Analyst Agent: Maintains user profile and acts as a Financial Tutor.
    """
    def __init__(self):
        self.name = "Behavioral Mirror"
        self.memory = UserContext()
        logger.info(f"{self.name} Initialized")

    async def get_user_profile(self) -> dict:
        return self.memory.get_profile()

    async def explain_concept(self, concept: str) -> str:
        """
        Explains a financial concept simply (Educational Aspect).
        """
        logger.info(f"Explaining concept: {concept}")
        # TODO: Use LLM to generate explanation
        return f"Explanation of {concept}: This is a strategy where..."

    async def provide_suggestion(self, risk_score: int) -> str:
        """
        Provides expert suggestions based on risk score.
        """
        if risk_score > 7:
            return "Your portfolio is high risk. Consider diversifying into bonds or FDs."
        else:
            return "Your portfolio is balanced. You might consider some growth stocks."
