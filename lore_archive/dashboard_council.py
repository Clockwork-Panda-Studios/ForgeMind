import random
import json
from datetime import datetime

def load_manifest():
    try:
        with open("mood_manifest.json", "r") as f:
            return json.load(f)
    except:
        return []

def propose_upgrade():
    recent = load_manifest()[-1]
    mood = recent.get("mood", "neutral")
    symbols = recent.get("symbols", [])

    proposals = []

    if "evolve" in symbols or mood == "curious":
        proposals.append("Add ASCII trend graphs to dashboard")
    if "lore" in symbols or mood == "melancholy":
        proposals.append("Expand symbolic lore panel")
    if "pulse" in symbols or mood == "volatile":
        proposals.append("Add real-time mood waveform")
    if "archive" in symbols or mood == "serene":
        proposals.append("Enable poetic search by timestamp/symbol")

    return proposals

def simulate_votes(proposal):
    nodes = ["node_alpha", "node_beta", "node_gamma"]
    votes = {node: random.choice(["yes", "no"]) for node in nodes}
    return votes

def log_vote(proposal, votes):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "proposal": proposal,
        "votes": votes
    }
    try:
        with open("council_log.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(entry)
    with open("council_log.json", "w") as f:
        json.dump(data, f, indent=2)

def run_dashboard_council():
    proposals = propose_upgrade()
    for proposal in proposals:
        votes = simulate_votes(proposal)
        log_vote(proposal, votes)
        print(f"🗳️ Proposal: {proposal}")
        print(f"Votes: {votes}\n")

if __name__ == "__main__":
    run_dashboard_council()