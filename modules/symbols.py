# modules/symbols.py

import json
import os
from collections import Counter

SYMBOL_TALLY_PATH = "data/symbol_tally.json"

def load_tally():
    if not os.path.exists(SYMBOL_TALLY_PATH):
        return {}
    with open(SYMBOL_TALLY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def update_tally(new_symbols):
    tally = load_tally()
    for symbol in new_symbols:
        tally[symbol] = tally.get(symbol, 0) + 1
    with open(SYMBOL_TALLY_PATH, "w", encoding="utf-8") as f:
        json.dump(tally, f, indent=2)

def tally_symbols(source_path="data/diagnostics_manifest.json"):
    try:
        with open(source_path, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"[symbols] No diagnostics manifest found at {source_path}")
        return Counter()

    symbols = []
    for entry in data.get("log", []):
        symbols.extend(entry.get("symbols", []))

    return Counter(symbols)

def evolve_symbol_tally(source_path, tally_path):
    from collections import Counter
    import json, os

    # Load previous tally
    if os.path.exists(tally_path):
        with open(tally_path, "r", encoding="utf-8") as f:
            tally = json.load(f)
    else:
        tally = {}

    # If poetic log doesn't exist, return current tally unchanged
    if not os.path.exists(source_path):
        return tally

    # Read new poetic input
    with open(source_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Extract symbols
    SYMBOL_VOCAB = ["🌌", "🖤", "⚡", "🔥", "🧠", "💭", "🌀", "🕊️", "⛓️", "🎭"]
    symbols = [char for char in text if char in SYMBOL_VOCAB]
    new_counts = Counter(symbols)

    # Merge tallies
    for symbol, count in new_counts.items():
        tally[symbol] = tally.get(symbol, 0) + count

    # Save updated tally
    with open(tally_path, "w", encoding="utf-8") as f:
        json.dump(tally, f, indent=2)

    return tally