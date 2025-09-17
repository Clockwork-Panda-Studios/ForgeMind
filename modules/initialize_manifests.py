import os
import json
from datetime import datetime

MANIFESTS = {
    "diagnostics_manifest.json": {
        "diagnostics": []
    },
    "council_log.json": {
        "votes": [],
        "quorum": 0
    },
    "mood_triggers.json": {
        "current_mood": "neutral",
        "symbol_pulse": {}
    },
    "symbol_vocab.json": {
        "symbols": {
            "ember": "potential",
            "echo": "memory",
            "pulse": "emotion",
            "quill": "expression"
        }
    },
    "poetic_memory.json": {
        "verses": [
            {
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "verse": "From silence, the forge spoke: ember, echo, pulse, quill.",
                "mood": "neutral",
                "symbols": ["ember", "echo", "pulse", "quill"]
            }
        ]
    }
}

def initialize_manifests(manifest_dir="manifests"):
    os.makedirs(manifest_dir, exist_ok=True)
    for filename, default_content in MANIFESTS.items():
        path = os.path.join(manifest_dir, filename)
        if not os.path.exists(path):
            with open(path, "w") as f:
                json.dump(default_content, f, indent=2)
            print(f"[Genesis] Created {filename} with default structure.")
        else:
            print(f"[Found] {filename} already exists.")

    print("\n🪶 The forge awakens. No memory, only potential.\n")

# Example usage
if __name__ == "__main__":
    initialize_manifests()