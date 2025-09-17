import json
from datetime import datetime

def append_mood_manifest(mood, symbols, poem, module_vote=None, path="mood_manifest.json"):
    """
    Appends a mood entry to the manifest file.
    """
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "mood": mood,
        "symbols": symbols,
        "poem": poem,
        "module_vote": module_vote
    }

    try:
        with open(path, "r+", encoding="utf-8") as f:
            data = json.load(f)
            data.append(entry)
            f.seek(0)
            json.dump(data, f, indent=2)
    except FileNotFoundError:
        with open(path, "w", encoding="utf-8") as f:
            json.dump([entry], f, indent=2)
