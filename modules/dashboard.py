# dashboard.py

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

def launch_dashboard(mood, votes, symbols, memory):
    console.clear()
    console.rule("[bold blue]🧠 ForgeMind CLI Dashboard")

    # Mood Panel
    latest_mood = mood["mood_history"][-1]["mood"]
    mood_text = latest_mood
    latest_mood_entry = mood.get("mood_history", [])[-1] if mood.get("mood_history") else {}
    poem = latest_mood_entry.get("poem", "—")
    symbols_used = ", ".join(latest_mood_entry.get("symbols", []))
    mood_panel = Panel(f"[bold magenta]Mood:[/bold magenta] {mood_text}\n"
                       f"[bold cyan]Symbols:[/bold cyan] {symbols_used}\n\n"
                       f"[italic]{poem}[/italic]",
                       title="🌡️ Mood Pulse", box=box.ROUNDED)
    console.print(mood_panel)

    # Symbol Tally
    symbol_table = Table(title="🔣 Symbol Frequency", box=box.SIMPLE)
    symbol_table.add_column("Symbol", style="cyan")
    symbol_table.add_column("Count", style="magenta")
    for symbol, count in sorted(symbols.items(), key=lambda x: x[1], reverse=True):
        symbol_table.add_row(symbol, str(count))
    console.print(symbol_table)

    # Council Votes
    vote_table = Table(title="🛡️ Council Votes", box=box.SIMPLE)
    vote_table.add_column("Proposal", style="yellow")
    vote_table.add_column("Votes", style="white")
    for entry in votes[-5:]:
        proposal = entry.get("proposal", "—")
        vote_summary = ", ".join([f"{k}:{v}" for k, v in entry.get("votes", {}).items()])
        vote_table.add_row(proposal, vote_summary)
    console.print(vote_table)

    # Poetic Memory
    memory = mood.get("mood_history", [])
    memory_table = Table(title="📜 Recent Verses", box=box.SIMPLE)
    memory_table.add_column("Timestamp", style="green")
    memory_table.add_column("Poem", style="italic")
    for entry in memory[-5:]:
        memory_table.add_row(entry.get("timestamp", "—"), entry.get("poem", "—"))
    console.print(memory_table)

    console.rule("[dim]End of Dashboard")

def render_symbols(symbol_counts):
    print("  🔣 Symbol Frequency\n")
    print("  Symbol   Count")
    print(" ────────────────")
    for symbol, count in symbol_counts.items():
        print(f"  {symbol}   {count}")

def render_recent_verses(mood_state):
    print("\n  📜 Recent Verses\n")
    print("  Timestamp                    Poem")
    print(" ───────────────────────────────────")
    for entry in mood_state.get("mood_history", [])[-5:]:
        poem = entry.get("poem", "—")
        if poem and poem != "—":
            # Flatten multiline poem for dashboard view
            poem_preview = poem.replace("\n", " / ")
        else:
            poem_preview = "—"
        print(f"  {entry['timestamp']}   {poem_preview}")


def bias_votes(votes, mood):
    if mood == "introspective":
        for proposal in votes:
            if "reflect" in proposal:
                votes[proposal] += 1
    return votes
