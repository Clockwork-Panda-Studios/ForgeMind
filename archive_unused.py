import os
import json
import shutil
from datetime import datetime

ARCHIVE_DIR = "lore_archive"
TIMESTAMP = datetime.now().strftime("%Y-%m-%d_%H-%M")

def load_current_build(path="current_build.json"):
    with open(path) as f:
        return set(json.load(f).get("active_files", []))

def find_unused_files(active_files):
    all_py_files = [f for f in os.listdir() if f.endswith(".py")]
    return [f for f in all_py_files if f not in active_files]

def archive_files(unused_files):
    os.makedirs(ARCHIVE_DIR, exist_ok=True)
    for filename in unused_files:
        new_name = f"{filename.replace('.py', '')}_{TIMESTAMP}.py"
        dest_path = os.path.join(ARCHIVE_DIR, new_name)
        shutil.move(filename, dest_path)
        print(f"📦 Archived {filename} → {dest_path}")
    print("\n🪶 The forge sheds its husk. What no longer pulses, returns to silence.\n")

def main():
    active_files = load_current_build()
    unused_files = find_unused_files(active_files)
    if unused_files:
        archive_files(unused_files)
    else:
        print("✅ All files are part of the current build. No husks to shed.")

if __name__ == "__main__":
    main()