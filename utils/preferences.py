import json
import os
from typing import Dict, Any

PREFS_FILE = "user_preferences.json"

def load_prefs() -> Dict[str, Any]:
    """Load user preferences from JSON file."""
    if os.path.exists(PREFS_FILE):
        try:
            with open(PREFS_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_prefs(prefs: Dict[str, Any]) -> None:
    """Save user preferences to JSON file."""
    with open(PREFS_FILE, 'w') as f:
        json.dump(prefs, f, indent=2)

def get_pref(key: str, default: Any = None) -> Any:
    """Get a single preference value."""
    prefs = load_prefs()
    return prefs.get(key, default)

def set_pref(key: str, value: Any) -> None:
    """Set a single preference value."""
    prefs = load_prefs()
    prefs[key] = value
    save_prefs(prefs)
