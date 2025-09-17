# fm_ingest.py

import time
import json
import re
from fm_logger import log_event

# Simple symbolic tagger (can be replaced with NLP later)
def load_symbol_patterns(path="symbol_patterns.json"):
    with open(path, 'r') as f:
        return json.load(f)

def tag_symbols(text, patterns=None):
    if patterns is None:
        patterns = load_symbol_patterns()

    tags = {}
    for category, keywords in patterns.items():
        pattern = r"\b(" + "|".join(keywords) + r")\b"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            if category == "mood":
                tags[category] = match.group(0).lower()
            elif category in ["entity", "trigger"]:
                tags[category] = keywords[0]  # default to first keyword
            else:
                tags[category] = True
    return tags

# Ingest pipeline
def ingest_input(source="cli"):
    raw_input = input("📥 Input for ingestion: ").strip()
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    symbols = tag_symbols(raw_input)

    record = {
        "timestamp": timestamp,
        "source": source,
        "raw": raw_input,
        "symbols": symbols
    }

    # Log the ingestion event
    log_event("Ingestion", record)

    return record