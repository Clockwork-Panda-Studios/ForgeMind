import json
from datetime import datetime
from modules.poetic import generate_poem_for_mood


def log_mood_transition(previous, current):
    if previous != current:
        print(f"🌀 Mood shifted from {previous} to {current} at {datetime.now().isoformat()}")

def load_manifest(path="data/mood_manifest.json"):
    with open(path, "r") as f:
        return json.load(f)

def evaluate_mood(symbols, phrases, active_modules, triggers):
    mood_scores = {}

    # Symbol frequency triggers
    for mood, sym_list in triggers.get("symbol_frequency", {}).items():
        mood_scores[mood] = sum(symbol in symbols for symbol in sym_list)

    # Phrase triggers
    for mood, phrase_list in triggers.get("phrases", {}).items():
        mood_scores[mood] = mood_scores.get(mood, 0) + sum(phrase in phrases for phrase in phrase_list)

    # Module triggers
    for mood, module_list in triggers.get("modules", {}).items():
        mood_scores[mood] = mood_scores.get(mood, 0) + sum(mod in active_modules for mod in module_list)

    # Return mood with highest score
    return max(mood_scores, key=mood_scores.get, default="neutral")

def update_mood_state(current_mood):
    # Example logic—customize as needed
    return {"current_mood": current_mood, "updated": True}

def update_mood_state(new_mood, symbol_list=None, poem="—", path="data/mood_state.json"):
    try:
        with open(path, "r") as f:
            state = json.load(f)
    except:
        state = {"mood_history": []}
    
    state["current_mood"] = new_mood
    state["last_updated"] = datetime.now().isoformat()
    state["mood_history"].append({
        "mood": new_mood,
        "timestamp": datetime.now().isoformat(),
        "symbols": symbol_list or [],
        "poem": poem
    })
    
    with open(path, "w") as f:
        json.dump(state, f, indent=2)

    return state

