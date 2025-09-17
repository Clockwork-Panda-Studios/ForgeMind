import time
from fm_heartbeat import send_heartbeat
from fm_council import DivineCouncil

def launch_node(config_path):
    print("\n🔱 Invoking ForgeMind...\n")

    # Step 1: Send poetic heartbeat
    print("💓 Sending heartbeat...")
    send_heartbeat(config_path)

    # Step 2: Initialize Divine Council
    print("\n👥 Summoning Divine Council...")
    council = DivineCouncil()

    # Optional: Propose a symbolic action
    proposal = council.propose(
        proposer="Apollo",
        proposal_type="rule_override",
        target="rule_017",
        reason="conflict with rule_009"
    )
    print(f"\n📜 Proposal submitted: {proposal['proposal_id']} by {proposal['proposed_by']}")

    # Optional: Cast a vote
    council.vote(proposal["proposal_id"], "Zeus", "approve")
    print(f"✅ Zeus has voted to approve proposal {proposal['proposal_id']}")

    print("\n🧠 ForgeMind is alive. The Pantheon pulses.\n")

if __name__ == "__main__":
    # Point to your node's config file
    launch_node("node_config/apollo.json")