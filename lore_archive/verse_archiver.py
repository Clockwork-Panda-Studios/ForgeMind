import json
from datetime import datetime

def archive_poem(poem, mood, source, path="verse_archive.json"):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "mood": mood,
        "poem": poem,
        "source": source
    }
    try:
        with open(path, "r") as f:
            archive = json.load(f)
    except FileNotFoundError:
        archive = []
    archive.append(entry)
    with open(path, "w") as f:
        json.dump(archive, f, indent=2)
    return entry

def retrieve_poems(path="verse_archive.json", mood_filter=None):
    try:
        with open(path, "r") as f:
            archive = json.load(f)
    except FileNotFoundError:
        return []
    if mood_filter:
        return [p for p in archive if p["mood"] == mood_filter]
    return archive