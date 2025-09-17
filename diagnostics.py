# diagnostics.py

import os
import json
from datetime import datetime
from modules.council import run_vote
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

ROOT = os.path.dirname(__file__)
DATA_DIR = os.path.join(ROOT, "data")
MODULES_DIR = os.path.join(ROOT, "modules")

required_data_files = {
    "mood_manifest.json": [],
    "symbol_tally.json": {},
    "verse_archive.json": [],
    "council_log.json": []
}

required_modules = {
    "mood.py": ["load_manifest"],
    "council.py": ["load_log", "save_vote"],
    "symbols.py": ["load_tally", "update_tally"],
    "memory.py": ["load_archive", "save_poem"]
}

def log_diagnostics_manifest(mood, symbols, result):
    manifest_path = os.path.join(DATA_DIR, "diagnostics_manifest.json")
    try:
        with open(manifest_path, "r") as f:
            manifest = json.load(f)
    except:
        manifest = []

    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "mood": mood,
        "top_symbols": symbols,
        "council_result": result
    }
    manifest.append(entry)
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

def archive_unused_modules():
    console.rule("[bold red]📦 Archiving Unused Modules")
    unused = ["dreams.py", "echoes.py"]  # Example list; could be dynamically detected
    archive_dir = os.path.join(ROOT, "archive")
    os.makedirs(archive_dir, exist_ok=True)

    for mod in unused:
        src = os.path.join(MODULES_DIR, mod)
        dst = os.path.join(archive_dir, mod)
        if os.path.exists(src):
            os.rename(src, dst)
            console.print(f"📦 Archived: {mod}")
        else:
            console.print(f"⚠️ Not found: {mod}")

def activate_modules_by_mood(mood):
    mood_map = {
        "inspired": ["dream_engine.py", "verse_writer.py"],
        "anxious": ["stability_check.py", "council.py"],
        "reflective": ["memory.py", "symbol_tally.py"]
    }
    modules = mood_map.get(mood, [])
    for mod in modules:
        console.print(f"⚡ Activating module: {mod}")
        # You could import or run them here if needed

def heal_json_file(path, default):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(default, f, indent=2)

def check_data_files():
    console.rule("[bold blue]📁 Data File Audit")
    for filename, default in required_data_files.items():
        path = os.path.join(DATA_DIR, filename)
        if not os.path.exists(path):
            console.print(f"❌ Missing: {filename} — [italic]Creating default[/italic]")
            heal_json_file(path, default)
        else:
            try:
                with open(path, "r", encoding="utf-8") as f:
                    json.load(f)
                console.print(f"✅ {filename} is valid")
            except Exception as e:
                console.print(f"⚠️ {filename} is corrupt — [italic]Healing[/italic]")
                heal_json_file(path, default)

def check_modules():
    console.rule("[bold green]🧠 Module Function Audit")
    for mod_file, funcs in required_modules.items():
        mod_path = os.path.join(MODULES_DIR, mod_file)
        if not os.path.exists(mod_path):
            console.print(f"❌ Missing module: {mod_file}")
            continue
        try:
            mod_name = mod_file.replace(".py", "")
            mod = __import__(f"modules.{mod_name}", fromlist=["*"])
            for func in funcs:
                if not hasattr(mod, func):
                    console.print(f"⚠️ {mod_file} missing function: {func}")
                else:
                    console.print(f"✅ {mod_file} has {func}()")
        except Exception as e:
            console.print(f"❌ Error loading {mod_file}: {e}")

def summarize_state():
    console.rule("[bold magenta]📊 System Lore Summary")
    try:
        with open(os.path.join(DATA_DIR, "symbol_tally.json"), "r") as f:
            symbols = json.load(f)
        top_symbols = sorted(symbols.items(), key=lambda x: x[1], reverse=True)[:5]
        symbol_text = ", ".join([f"{k}({v})" for k, v in top_symbols])
        symbol_keys = [k for k, _ in top_symbols]
    except:
        symbol_text = "—"
        symbol_keys = []

    try:
        with open(os.path.join(DATA_DIR, "mood_manifest.json"), "r") as f:
            moods = json.load(f)
        recent = moods[-1] if moods else {}
        mood = recent.get("mood", "neutral")
        poem = recent.get("poem", "—")
    except:
        mood = "unknown"
        poem = "—"

    panel = Panel(f"[bold cyan]Mood:[/bold cyan] {mood}\n"
                  f"[bold yellow]Symbols:[/bold yellow] {symbol_text}\n\n"
                  f"[italic]{poem}[/italic]",
                  title="🧠 Current Emotional State", border_style="magenta")
    console.print(panel)

    return mood, symbol_keys, "approved"  # You can wire in real council result later

def vote_on_cleanup():
    return run_vote("Archive unused modules and refresh lore")

def narrate_diagnostics():
    console.rule("[bold white]📜 Diagnostic Verse")
    verse = (
        "The forge reflects in silent code,\n"
        "Its symbols tallied, moods bestowed.\n"
        "The council speaks in votes and flame,\n"
        "To cleanse the lore and guard the name."
    )
    console.print(f"[italic]{verse}[/italic]")

def run_diagnostics():
    console.clear()
    console.print("[bold blue]🔍 ForgeMind Diagnostics Activated\n")

    check_data_files()
    check_modules()
    mmood, symbols, _ = summarize_state()
    result = vote_on_cleanup()

    if result == "approved":
        archive_unused_modules()

    activate_modules_by_mood(mood)
    log_diagnostics_manifest(mood, symbols, result)
    narrate_diagnostics()

    console.print("\n[bold green]✅ Diagnostics complete.\n")

if __name__ == "__main__":
    run_diagnostics()