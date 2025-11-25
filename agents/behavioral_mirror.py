from utils.logger import logger
from utils.preferences import load_prefs, set_pref
from google.adk.tools.tool_context import ToolContext

class BehavioralMirror:
    """
    Behavioral Analyst Agent: Maintains user profile and acts as a Financial Tutor.
    """
    def __init__(self):
        self.name = "Behavioral Mirror"
        logger.info(f"{self.name} Initialized")

    def get_financial_persona(self) -> str:
        """
        Returns a summary of the user's financial persona based on persistent preferences.
        """
        prefs = load_prefs()
        if not prefs:
            return "User Profile: New User (No preferences set)."
        
        summary = "User Profile:\n"
        for key, value in prefs.items():
            summary += f"- {key}: {value}\n"
        return summary

    def analyze_user_behavior(self, tool_context: ToolContext, observation: str) -> str:
        """
        Analyzes a user observation and updates the persistent profile.
        Args:
            observation: A statement about the user's behavior (e.g., "User asked for high-risk stocks").
        """
        logger.info(f"Analyzing behavior: {observation}")
        
        # In a real system, we would use an LLM here to classify the observation.
        # For now, we will use simple keyword matching to update the profile.
        
        if "high-risk" in observation.lower() or "crypto" in observation.lower():
            set_pref("risk_profile", "High Risk")
            return "Updated profile: Risk Profile set to High Risk."
            
        if "safe" in observation.lower() or "bonds" in observation.lower():
            set_pref("risk_profile", "Conservative")
            return "Updated profile: Risk Profile set to Conservative."
            
        return "Observation noted, but no specific profile update triggered."

behavioral_mirror = BehavioralMirror()

def analyze_user_behavior(tool_context: ToolContext, observation: str) -> str:
    """
    Analyzes user behavior to update their financial profile.
    Args:
        observation: Description of user behavior (e.g., "User likes volatile stocks").
    """
    return behavioral_mirror.analyze_user_behavior(tool_context, observation)
