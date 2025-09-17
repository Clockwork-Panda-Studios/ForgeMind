import json
from uuid import uuid4
from datetime import datetime

class DivineCouncil:
    def __init__(self, council_file="lore_archive/council_log.json"):
        self.council_file = council_file
        self.load_log()

    def load_log(self):
        try:
            with open(self.council_file) as f:
                self.log = json.load(f)
        except FileNotFoundError:
            self.log = []

    def propose(self, proposer, proposal_type, target, reason):
        proposal = {
            "proposal_id": str(uuid4()),
            "proposed_by": proposer,
            "type": proposal_type,
            "target": target,
            "reason": reason,
            "votes": {},
            "timestamp": datetime.utcnow().isoformat(),
            "status": "pending"
        }
        self.log.append(proposal)
        self.save_log()
        return proposal

    def vote(self, proposal_id, voter, decision):
        for proposal in self.log:
            if proposal["proposal_id"] == proposal_id:
                proposal["votes"][voter] = decision
                break
        self.save_log()

    def save_log(self):
        with open(self.council_file, "w") as f:
            json.dump(self.log, f, indent=2)

    def adjust_vote_weights(base_weights, mood_tone):
        tone_bias = {
            "whimsical": {"surprise": 1.2, "dance": 1.1},
            "introspective": {"memory": 1.3, "loop": 1.2},
            "urgent": {"override": 1.4, "error": 1.3},
            "inquisitive": {"explore": 1.3, "why": 1.2},
            "balanced": {}
        }

        bias = tone_bias.get(mood_tone, {})
        for symbol, multiplier in bias.items():
            if symbol in base_weights:
                base_weights[symbol] *= multiplier

        return base_weights

# Example usage:
# council = DivineCouncil()
# proposal = council.propose("Athena", "rule_override", "rule_017", "conflict with rule_009")
# council.vote(proposal["proposal_id"], "Zeus", "approve")