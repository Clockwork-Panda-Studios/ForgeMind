# modules/memory.py

import json
import os

VERSE_ARCHIVE_PATH = "data/verse_archive.json"

def load_archive():
    if not os.path.exists(VERSE_ARCHIVE_PATH):
        return []
    with open(VERSE_ARCHIVE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_poem(poem, timestamp):
    archive = load_archive()
    archive.append({
        "timestamp": timestamp,
        "poem": poem
    })
    with open(VERSE_ARCHIVE_PATH, "w", encoding="utf-8") as f:
        json.dump(archive, f, indent=2)