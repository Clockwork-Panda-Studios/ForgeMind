import json
import os
import time
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from dashboard_council import run_dashboard_council


console = Console()

def load_json(path):
    if os.path.exists(path):
        with open(path, 'r') as f:
            return json.load(f)
    return []

def mood_color(mood):
    palette = {
        "serene": "blue",
        "volatile": "red",
        "curious": "green",
        "melancholy": "purple",
        "exuberant": "orange",
        "neutral": "gray"
    }
    return palette.get(mood.lower(), "white")

def show_lore_panel():
    tally = load_json("symbol_tally.json")
    manifest = load_json("mood_manifest.json")[-10:]

    lore_lines = []
    for entry in manifest:
        mood = entry.get("mood", "—")
        symbols = entry.get("symbols", [])
        timestamp = entry.get("timestamp", "—")
        line = f"[dim]{timestamp}[/dim] → [bold]{mood}[/bold] via [italic]{', '.join(symbols)}[/italic]"
        lore_lines.append(line)

    lore_text = "\n".join(lore_lines)
    panel = Panel(lore_text, title="📖 Symbolic Lore", box=box.ROUNDED)
    console.print(panel)

def show_mood_panel():
    data = load_json("mood_manifest.json")
    if not data:
        console.print("No mood data found.")
        return

    latest = data[-1]
    mood = latest.get("mood", "Unknown")
    symbols = ", ".join(latest.get("symbols", []))
    poem = latest.get("poem", "—")
    color = mood_color(mood)
    
    panel = Panel(f"[bold {color}]Mood:[/bold {color}] {mood}\n"
              f"[bold cyan]Symbols:[/bold cyan] {symbols}\n\n"
              f"[italic]{poem}[/italic]",
              title="🌡️ Mood Pulse", box=box.ROUNDED)

    console.print(panel)

def show_symbol_tally():
    data = load_json("symbol_tally.json")
    table = Table(title="🔣 Symbol Frequency", box=box.SIMPLE)
    table.add_column("Symbol", style="cyan")
    table.add_column("Count", style="magenta")

    for symbol, count in sorted(data.items(), key=lambda x: x[1], reverse=True):
        table.add_row(symbol, str(count))
    console.print(table)

def show_recent_verses():
    data = load_json("poem_archive.json")[-5:]
    table = Table(title="📜 Recent Verses", box=box.SIMPLE)
    table.add_column("Timestamp", style="green")
    table.add_column("Poem", style="italic")

    for entry in data:
        table.add_row(entry.get("timestamp", "—"), entry.get("poem", "—"))
    console.print(table)

def show_council_votes():
    data = load_json("council_log.json")[-5:]
    table = Table(title="🛡️ Council Votes", box=box.SIMPLE)
    table.add_column("Proposal", style="yellow")
    table.add_column("Votes", style="white")

    for entry in data:
        votes = ", ".join([f"{k}:{v}" for k, v in entry.get("votes", {}).items()])
        table.add_row(entry.get("proposal", "—"), votes)
    console.print(table)

def run_dashboard():
    console.clear()
    console.rule("[bold blue]🧠 ForgeMind CLI Dashboard")
    show_mood_panel()
    show_symbol_tally()
    show_recent_verses()
    show_council_votes()
    console.rule("[bold blue]End of Dashboard")

def run_dashboard_live(interval=10):
    try:
        while True:
            console.clear()
            console.rule("[bold blue]🧠 ForgeMind CLI Dashboard")
            show_mood_panel()
            show_symbol_tally()
            show_recent_verses()
            show_council_votes()
            show_lore_panel()
            run_dashboard_council()  # ← Let the dashboard vote
            console.rule(f"[dim]Refreshing in {interval}s — Ctrl+C to exit")
            time.sleep(interval)
    except KeyboardInterrupt:
        console.print("\n[bold red]🛑 Dashboard closed.")

if __name__ == "__main__":
    run_dashboard()