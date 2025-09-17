import json
import time
from datetime import datetime
from fm_poet import generate_poem
from fm_logger import log_poem


def on_heartbeat():
    poem = generate_poem(mood_engine, recent_symbols)
    log_poem(poem)
    render_poetic_panel(poem)

def generate_heartbeat(node_config):
    return {
        "node_id": node_config["id"],
        "name": node_config["name"],
        "role": node_config["role"],
        "mood": node_config.get("mood", "neutral"),
        "poem": node_config.get("poem", "I pulse in silence, yet I speak."),
        "timestamp": datetime.utcnow().isoformat()
    }

def send_heartbeat(config_path="node_config/apollo.json"):
    with open(config_path) as f:
        node_config = json.load(f)
    heartbeat = generate_heartbeat(node_config)
    print(json.dumps(heartbeat, indent=2))  # Replace with actual transmission logic

if __name__ == "__main__":
    while True:
        send_heartbeat()
        time.sleep(30)  # Send every 30 seconds