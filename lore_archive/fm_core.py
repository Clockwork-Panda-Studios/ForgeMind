from fm_ingest import ingest_input, load_symbol_patterns
from fm_engine import evaluate_rules
from fm_logger import log_event
from fm_mood import update_mood
from fm_poet import generate_poem
from manifest_updater import append_mood_manifest
from fm_boot import boot_forgemind
from symbol_tracker import update_symbol_tally
from verse_archiver import archive_poem
from council_log import log_vote

def main():
    print("⚙️ ForgeMind Core Activated")
    boot_state = boot_forgemind()
    patterns = load_symbol_patterns()

    while True:
        try:
            # 🧾 Ingest input
            record = ingest_input(source="cli", patterns=patterns)
            user_input = record["raw"]
            symbols = record["symbols"]

            # 🔣 Update symbol frequency
            update_symbol_tally(symbols)

            # 🧠 Evaluate symbolic rules
            result = evaluate_rules(user_input)

            # 📝 Log result
            log_event(user_input, result)

            # 🌡️ Mood + 📜 Poem
            mood = update_mood(symbols)
            poem = generate_poem(mood)

            # 🧾 Archive poem
            archive_poem(poem, mood, source=user_input)

            # 📜 Manifest memory
            append_mood_manifest(mood, symbols, poem)

            # 🛡️ Council logic (optional trigger)
            if "council" in symbols or "vote" in symbols:
                votes = {
                    "node_alpha": "yes",
                    "node_beta": "no",
                    "node_gamma": "yes"
                }
                proposal = f"Activate module based on: {user_input}"
                log_vote(proposal, votes)

            # 🧠 Output
            print(f"\n🧠 Inference: {result}")
            print(f"💭 Mood: {mood}")
            print(f"📝 Verse: {poem}")

        except KeyboardInterrupt:
            print("\n🛑 Interrupted. Closing ForgeMind.")
            break
        except Exception as e:
            print(f"⚠️ Error: {e}")
            log_event("Error", str(e))