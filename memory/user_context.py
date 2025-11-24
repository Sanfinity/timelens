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
        return self.data
