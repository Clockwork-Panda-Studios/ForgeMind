import time
import threading
from fm_engine import process_input
from fm_logger import log_inference
from fm_rules import load_rules

class MindPulse:
    def __init__(self):
        self.rules = load_rules()
        self.running = False

    def pulse(self, input_data):
        result = process_input(input_data, self.rules)
        log_inference(input_data, result)
        return result

    def start(self):
        self.running = True
        print("[MindPulse] Daemon started.")
        while self.running:
            # Placeholder: Replace with actual input source (e.g. message queue, socket, file watch)
            input_data = self.get_next_input()
            if input_data:
                self.pulse(input_data)
            time.sleep(1)  # Pulse interval

    def stop(self):
        self.running = False
        print("[MindPulse] Daemon stopped.")

    def get_next_input(self):
        # Stub: Replace with real input logic
        return None

# Entry point
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--daemon", action="store_true", help="Run MindPulse as background daemon")
    args = parser.parse_args()

    if args.daemon:
        mp = MindPulse()
        try:
            mp.start()
        except KeyboardInterrupt:
            mp.stop()
    else:
        # Fallback to interactive mode
        while True:
            user_input = input(">> ")
            if user_input.lower() in ["exit", "quit"]:
                break
            result = process_input(user_input, load_rules())
            log_inference(user_input, result)
            print(result)