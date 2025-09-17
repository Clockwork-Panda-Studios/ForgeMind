import json
import os

def load_current_state(path="current_state.json"):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {
        "mood": "neutral",
        "symbols": [],
        "poem": ""
    }

def boot_forgemind():
    state = load_current_state()
    print(f"🌀 Resuming mood: {state['mood']}")
    print(f"🔣 Symbols: {state['symbols']}")
    print(f"📜 Last poem:\n{state['poem']}")
    return state