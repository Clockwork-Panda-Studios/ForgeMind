import json
from datetime import datetime

def log_vote(proposal, votes, path="council_log.json"):
    result = "approved" if list(votes.values()).count("yes") > list(votes.values()).count("no") else "rejected"
    entry = {
        "timestamp": datetime.now().isoformat(),
        "proposal": proposal,
        "votes": votes,
        "result": result
    }
    try:
        with open(path, "r") as f:
            log = json.load(f)
    except FileNotFoundError:
        log = []
    log.append(entry)
    with open(path, "w") as f:
        json.dump(log, f, indent=2)
    return entry