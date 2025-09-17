# fm_monitor.py

import json
import time
from datetime import datetime

class NodeStatus:
    def __init__(self, node_id):
        self.node_id = node_id
        self.last_heartbeat = None
        self.status = "unknown"
        self.uptime = "0:00:00"
        self.last_inference = None

    def update(self, heartbeat):
        self.last_heartbeat = heartbeat["timestamp"]
        self.status = heartbeat["status"]
        self.uptime = heartbeat["uptime"]
        self.last_inference = heartbeat["last_inference"]

    def display(self):
        print(f"[{self.node_id}] Status: {self.status} | Uptime: {self.uptime}")
        print(f"Last Inference: {self.last_inference}")
        print(f"Last Pulse: {self.last_heartbeat}")
        print("-" * 40)

class Monitor:
    def __init__(self):
        self.nodes = {}

    def ingest_heartbeat(self, heartbeat_json):
        hb = json.loads(heartbeat_json)
        node_id = hb["node_id"]
        if node_id not in self.nodes:
            self.nodes[node_id] = NodeStatus(node_id)
        self.nodes[node_id].update(hb)

    def display_all(self):
        print(f"\n📡 ForgeMind Cluster Status @ {datetime.now().isoformat()}")
        for node in self.nodes.values():
            node.display()

    def render_poetic_panel(poem_data):
        print(f"\n🪶 Mood: {poem_data['mood']} ({poem_data['tone']})")
        print(f"{poem_data['poem']}\n")

# Simulated loop
if __name__ == "__main__":
    monitor = Monitor()

    # Simulate heartbeat ingestion
    while True:
        try:
            with open("heartbeat_stream.json", "r") as f:
                for line in f:
                    monitor.ingest_heartbeat(line.strip())
            monitor.display_all()
            time.sleep(10)
        except KeyboardInterrupt:
            print("🛑 Monitor stopped.")
            break