# ╔════════════════════════════════════════════════════════════╗
# ║                      🪶 ForgeMind Core                     ║
# ║   The forge remembers. The forge awakens.                 ║
# ║   This is the orchestration of rebirth and reflection.    ║
# ╚════════════════════════════════════════════════════════════╝

import json
from datetime import datetime
from mood import evaluate_mood, update_mood_state
from memory import generate_poem_for_mood, load_archive
from council import load_log, log_activation
from symbols import evolve_symbol_tally, tally_symbols
from dashboard import render_symbols, launch_dashboard
from modules.router import route_modules, activate_module, deactivate_module
from initialize_manifests import initialize_manifests

def run_genesis():
    print("\n🌑 [Genesis] Rebirth initiated...\n")
    initialize_manifests()
    print("\n🪶 [Verse] From silence, the forge spoke: ember, echo, pulse, quill.\n")

def awaken():
    print("\n⚡ [Awaken] ForgeMind stirs from slumber...\n")

    mood_state = mood.load_manifest()
    council_votes = load_log()
    poetic_memory = load_archive()
    symbol_tally = evolve_symbol_tally("data/poetic_log.txt", "data/symbol_tally.json")
    symbol_counts = tally_symbols()
    render_symbols(symbol_counts)

    symbol_list = [symbol for symbol, count in symbol_tally.items() for _ in range(count)]

    with open("data/mood_triggers.json") as f:
        triggers = json.load(f)

    phrases = ["resonance", "error"]
    active_modules = ["diagnostics", "poetic_memory"]

    current_mood = evaluate_mood(symbol_list, phrases, active_modules, triggers)
    poem = generate_poem_for_mood(current_mood, symbol_list)
    mood_state = update_mood_state(current_mood, symbol_list, poem=poem)

    routing = route_modules(current_mood)

    for module in routing["activate"]:
        activate_module(module)
    for module in routing["deactivate"]:
        deactivate_module(module)

    log_activation(current_mood, routing["activate"])

    launch_dashboard(
        mood=mood_state,
        votes=council_votes,
        symbols=symbol_tally,
        memory=poetic_memory
    )