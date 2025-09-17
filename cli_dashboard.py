# cli_dashboard.py

import json
import os
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
MANIFEST_PATH = os.path.join(DATA_DIR, "diagnostics_manifest.json")

MOOD_COLORS = {
    "inspired": "bright_magenta",
    "anxious": "red",
    "reflective": "cyan",
    "neutral": "white",
    "unknown": "grey50"
}

def load_manifest():
    try:
        with open(MANIFEST_PATH, "r") as f:
            return json.load(f)
    except:
        console.print("⚠️ No diagnostics manifest found.")
        return []

def render_mood_trend(entries):
    console.rule("[bold blue]🌈 Mood Pulse")
    for entry in entries[-10:]:  # Last 10 entries
        mood = entry.get("mood", "unknown")
        color = MOOD_COLORS.get(mood, "grey50")
        console.print(f"[{color}]●[/] {mood} — {entry['timestamp']}")

def render_symbol_trend(entries):
    console.rule("[bold yellow]🔣 Top Symbols")
    symbol_counts = {}
    for entry in entries:
        for sym in entry.get("top_symbols", []):
            symbol_counts[sym] = symbol_counts.get(sym, 0) + 1
    top = sorted(symbol_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    table = Table(title="Symbol Frequency", box=box.SIMPLE)
    table.add_column("Symbol")
    table.add_column("Count")
    for sym, count in top:
        table.add_row(sym, str(count))
    console.print(table)

def render_council_outcomes(entries):
    console.rule("[bold red]🗳️ Council Outcomes")
    approved = sum(1 for e in entries if e.get("council_result") == "approved")
    rejected = sum(1 for e in entries if e.get("council_result") == "rejected")
    console.print(f"✅ Approved: {approved}")
    console.print(f"❌ Rejected: {rejected}")

def narrate_arc(entries):
    console.rule("[bold white]📜 System Arc")
    if not entries:
        console.print("— No lore yet —")
        return
    moods = [e.get("mood", "unknown") for e in entries[-5:]]
    verse = (
        f"The forge has felt: {', '.join(moods)}.\n"
        "Symbols rise, the council speaks,\n"
        "Lore unfolds in rhythmic peaks."
    )
    panel = Panel(verse, title="Poetic Summary", border_style="magenta")
    console.print(panel)

def run_dashboard():
    entries = load_manifest()
    if not entries:
        return
    render_mood_trend(entries)
    render_symbol_trend(entries)
    render_council_outcomes(entries)
    narrate_arc(entries)

if __name__ == "__main__":
    run_dashboard()