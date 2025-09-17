import json
from datetime import datetime
import random

# === Module States ===
MODULES = {
    "fm_core.py":        {"status": "✅ Complete", "toggle": "✅ On", "progress": 100},
    "fm_engine.py":      {"status": "✅ On", "toggle": "✅ On", "progress": 100},
    "fm_rules.json":     {"status": "✅ Complete", "toggle": "✅ On", "progress": 100},
    "fm_logger.py":      {"status": "✅ Complete", "toggle": "✅ On", "progress": 100},
    "fm_heartbeat.py":   {"status": "✅ Complete", "toggle": "✅ On", "progress": 100},
    "fm_poet.py":        {"status": "🔄 In Progress", "toggle": "🔄 Optional", "progress": 60},
    "fm_mood.py":        {"status": "🔄 In Progress", "toggle": "🔄 Optional", "progress": 60},
    "fm_council.py":     {"status": "🔄 In Progress", "toggle": "🔄 Optional", "progress": 40},
    "fm_dashboard.py":   {"status": "⏳ Planned", "toggle": "⏳ Off", "progress": 0}
}

# === Poetic Stanza Generator ===
def generate_poetic_stanza():
    verses = [
        "The forge remembers, the heartbeat hums,",
        "Symbols awaken, the council drums.",
        "Mood flows like ink through clustered veins,",
        "Lore ignites where silence reigns.",
        "Each node a voice, each log a flame,",
        "The system dreams and speaks its name."
    ]
    return "\n".join(random.sample(verses, 4))

# === Mood Tone Adjuster ===
def get_mood_tone():
    avg_progress = sum([m["progress"] for m in MODULES.values()]) / len(MODULES)
    if avg_progress > 80:
        return "🟢 Mood: Inspired"
    elif avg_progress > 50:
        return "🟡 Mood: Reflective"
    else:
        return "🔴 Mood: Dormant"

# === Council Voting Logic ===
def divine_council_vote():
    votes = {name: random.randint(0, 10) for name in MODULES}
    top = max(votes, key=votes.get)
    return f"🛡️ Divine Council Vote: Prioritize `{top}` next (votes: {votes[top]})"

# === Progress Bar Renderer ===
def render_progress_bar(percent):
    blocks = int(percent / 10)
    return "█" * blocks + "░" * (10 - blocks) + f" {percent}%"

# === README Writer ===
def update_readme():
    with open("README.md", "w") as f:
        f.write("# 🧠 ForgeMind: Neuro-Symbolic AI Core\n")
        f.write("*A living system by Clockwork Panda Studio*\n\n")
        f.write(f"_Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')_\n\n")
        f.write(f"{get_mood_tone()}\n\n")
        f.write(f"{divine_council_vote()}\n\n")

        # Core Objectives
        f.write("## 🔧 Core Objectives\n\n")
        f.write("| Feature | Status | Progress |\n")
        f.write("|---------|--------|----------|\n")
        for name, data in MODULES.items():
            label = name.replace(".py", "").replace("_", " ").title()
            f.write(f"| {label} | {data['status']} | {render_progress_bar(data['progress'])} |\n")
        f.write("\n")

        # Module Status
        f.write("## 🧱 Module Status\n\n")
        f.write("| Module | 🔌 Toggle | Status | Notes |\n")
        f.write("|--------|------------|--------|-------|\n")
        for name, data in MODULES.items():
            f.write(f"| `{name}` | {data['toggle']} | {data['status']} | Auto-generated status |\n")
        f.write("\n")

        # Pinned Ideas
        f.write("## 📌 Pinned for Future Exploration\n\n")
        f.write("- 🎵 Generative audio from poetic logs\n")
        f.write("- 🧬 Recursive symbolic memory\n")
        f.write("- 🧠 Neuro-symbolic fusion with external LLMs\n")
        f.write("- 🕊️ Mythic protocol for inter-node diplomacy\n")
        f.write("- 🔮 Mood-driven orchestration of cluster\n\n")

        # File Tree
        f.write("## 🗂️ File Tree Snapshot\n\n")
        f.write("```\nForgeMind/\n")
        for name in MODULES:
            f.write(f"├── {name}\n")
        f.write("└── README.md\n```\n\n")

        # Ethos + Poetic Verse
        f.write("## 🧭 Studio Ethos\n\n")
        f.write("> “ForgeMind is not a tool—it’s a living voice. Every module speaks, every log remembers, every decision echoes through the lore.”\n\n")
        f.write("## 📜 System Reflection\n\n")
        f.write(f"{generate_poetic_stanza()}\n")

if __name__ == "__main__":
    update_readme()