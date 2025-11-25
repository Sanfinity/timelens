import json
import os
from utils.logger import logger

class UserContext:
    """
    Manages user profile and history using a JSON file.
    """
    def __init__(self, filepath="user_data.json"):
        self.filepath = filepath
        self.data = self._load_data()

    def _load_data(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading user data: {e}")
                return {}
        return {"history": [], "portfolio": {}, "risk_tolerance": "Medium"}

    def save_data(self):
        try:
            with open(self.filepath, 'w') as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            logger.error(f"Error saving user data: {e}")

    def add_interaction(self, query: str, response: str):
        self.data["history"].append({"query": query, "response": response})
        self.save_data()

    def get_profile(self):
        # Start with base data (history)
        profile = self.data.copy()
        
        # 1. Load Risk Tolerance from preferences
        try:
            if os.path.exists("user_preferences.json"):
                with open("user_preferences.json", "r") as f:
                    prefs = json.load(f)
                    profile["risk_tolerance"] = prefs.get("risk_tolerance", "Medium")
        except Exception as e:
            logger.error(f"Error loading preferences in context: {e}")

        # 2. Load Portfolio Summary
        try:
            if os.path.exists("user_portfolio.json"):
                with open("user_portfolio.json", "r") as f:
                    portfolio_list = json.load(f)
                    portfolio_map = {}
                    for item in portfolio_list:
                        sym = item.get("symbol", "Unknown")
                        portfolio_map[sym] = item
                    profile["portfolio"] = portfolio_map
                    profile["is_demo"] = False
            else:
                # No portfolio file -> Empty portfolio
                profile["portfolio"] = {}
                profile["is_demo"] = False
        except Exception as e:
            logger.error(f"Error loading portfolio in context: {e}")
            profile["portfolio"] = {}
            profile["is_demo"] = False

        return profile
