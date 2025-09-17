# ╔════════════════════════════════════════════════════════════╗
# ║                      🪶 ForgeMind CLI                      ║
# ║   Speak a command, and the studio shall stir.             ║
# ║   This is the living interface between silence and lore.  ║
# ╚════════════════════════════════════════════════════════════╝

import sys
from forge_core import awaken, run_genesis
from diagnostics import run_diagnostics
from cli_dashboard import run_dashboard
from modules.council import run_vote  # Optional

def show_help():
    print("""
🛠️ ForgeMind CLI — Living Studio Interface

Usage:
  python ForgeMind.py awaken       # Start ForgeMind from current state
  python ForgeMind.py genesis      # Reset ForgeMind to zero-state and rebirth
  python ForgeMind.py diagnostics  # Run mythic self-awareness scan
  python ForgeMind.py dashboard    # Visualize emotional & symbolic trends
  python ForgeMind.py vote         # Trigger a council vote (optional)
  python ForgeMind.py help         # Show this help message
""")

def main():
    if len(sys.argv) < 2:
        print("🪶 The forge awaits your voice. Speak a command.")
        show_help()
        return

    command = sys.argv[1].lower()

    if command == "awaken":
        awaken()
    elif command == "genesis":
        run_genesis()
    elif command == "diagnostics":
        run_diagnostics()
    elif command == "dashboard":
        run_dashboard()
    elif command == "vote":
        run_vote()
    else:
        show_help()

if __name__ == "__main__":
    main()