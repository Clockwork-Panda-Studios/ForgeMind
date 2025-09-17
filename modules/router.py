# modules/mood_router.py

import json
import os

MANIFEST_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "mood_manifest.json")

def route_modules(current_mood):
    try:
        with open(MANIFEST_PATH, "r") as f:
            manifest = json.load(f)
    except:
        return {"activate": [], "deactivate": []}

    return manifest.get(current_mood, {"activate": [], "deactivate": []})