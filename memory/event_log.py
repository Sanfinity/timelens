from datetime import datetime
from typing import Any, Dict, List
import json
from utils.logger import logger

class EventLog:
    """
    ADK Pattern: Event Log
    Tracks all state changes, tool calls, and agent thoughts.
    """
    def __init__(self):
        self.events: List[Dict[str, Any]] = []

    def log_event(self, event_type: str, agent: str, details: Dict[str, Any]):
        event = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "agent": agent,
            "details": details
        }
        self.events.append(event)
        logger.debug(f"Event Logged: {json.dumps(event)}")

    def get_trace(self) -> List[Dict[str, Any]]:
        return self.events

    def save_trace(self, filepath: str):
        try:
            with open(filepath, 'w') as f:
                json.dump(self.events, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving trace: {e}")
