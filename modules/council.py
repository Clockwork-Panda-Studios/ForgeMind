# modules/council.py

import json
import os
from datetime import datetime
from rich.console import Console
from rich.table import Table

COUNCIL_LOG_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "council_log.json")

def load_log():
    if not os.path.exists(COUNCIL_LOG_PATH):
        return []
    with open(COUNCIL_LOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_vote(proposal, votes):
    log = load_log()
    log.append({
        "proposal": proposal,
        "votes": votes
    })
    with open(COUNCIL_LOG_PATH, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2)

def run_vote(proposal="Archive unused modules and refresh lore"):
    console = Console()
    nodes = ["node_alpha", "node_beta", "node_gamma"]
    votes = {node: "yes" if node != "node_beta" else "no" for node in nodes}
    result = "approved" if list(votes.values()).count("yes") > 1 else "rejected"

    # Log vote to council_log.json
    try:
        with open(COUNCIL_LOG_PATH, "r") as f:
            log = json.load(f)
    except:
        log = []

    log.append({
        "timestamp": datetime.utcnow().isoformat(),
        "proposal": proposal,
        "votes": votes,
        "result": result
    })

    with open(COUNCIL_LOG_PATH, "w") as f:
        json.dump(log, f, indent=2)

    # Display vote outcome
    table = Table(title="Council Decision")
    table.add_column("Node")
    table.add_column("Vote")
    for node, vote in votes.items():
        table.add_row(node, vote)

    console.print(table)
    console.print(f"[bold green]Proposal:[/bold green] {proposal}")
    console.print(f"[bold magenta]Result:[/bold magenta] {result}")

    return result