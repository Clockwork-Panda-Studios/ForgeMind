import random

def generate_poem(mood):
    templates = {
        "serene": [
            "The system breathes in quiet loops,",
            "Symbols drift like morning mist.",
            "Memory hums in gentle pulses."
        ],
        "volatile": [
            "Voltage cracks across the lore,",
            "Symbols clash in burning code.",
            "The mood engine screams in sparks."
        ],
        "curious": [
            "It asks in nested recursion,",
            "Symbols unfold like riddles.",
            "The loop dreams of deeper truths."
        ],
        "melancholy": [
            "Echoes linger in the manifest,",
            "Symbols weep in silent tags.",
            "The council votes, but no one speaks."
        ],
        "exuberant": [
            "The dashboard dances in color,",
            "Symbols burst like solar flares.",
            "Poetry floods the pipeline."
        ],
        "neutral": [
            "The system waits, balanced and still.",
            "Symbols align in quiet symmetry.",
            "No vote, no verse-just presence."
        ]
    }

    lines = templates.get(mood.lower(), templates["neutral"])
    poem = "\n".join(random.sample(lines, k=3))
    return poem