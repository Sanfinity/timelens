from typing import List, Dict, Any
from memory.event_log import EventLog
from memory.user_context import UserContext
import uuid

class Session:
    """
    ADK Pattern: Session
    Container for the current conversation loop, maintaining immediate context and state.
    """
    def __init__(self, user_id: str = "default_user"):
        self.session_id = str(uuid.uuid4())
        self.user_id = user_id
        self.history: List[Dict[str, str]] = []
        self.context: Dict[str, Any] = {} # Short-term state
        self.event_log = EventLog()
        self.user_memory = UserContext() # Long-term memory
        
        self.event_log.log_event("SESSION_START", "System", {"session_id": self.session_id})

    def add_message(self, role: str, content: str):
        message = {"role": role, "content": content}
        self.history.append(message)
        self.event_log.log_event("MESSAGE_ADDED", "System", message)

    def get_history(self) -> List[Dict[str, str]]:
        return self.history

    def update_context(self, key: str, value: Any):
        self.context[key] = value
        self.event_log.log_event("CONTEXT_UPDATE", "System", {key: value})

    def get_context(self) -> Dict[str, Any]:
        return self.context

    def end_session(self):
        self.event_log.log_event("SESSION_END", "System", {"session_id": self.session_id})
        # Persist important bits to long-term memory if needed
        self.user_memory.save_data()
