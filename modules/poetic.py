import random

def generate_poem_for_mood(mood, symbols):
    if not symbols:
        return f"In {mood} silence, no glyphs stir-only stillness remains."

    # Select 3 unique symbols, or repeat if fewer
    selected = symbols[:3] if len(symbols) >= 3 else symbols * (3 // len(symbols) + 1)
    glyphs = ", ".join(selected[:3])

    # Mood-driven metaphors
    metaphors = {
        "hopeful": "rising light",
        "melancholy": "fading echoes",
        "curious": "spiraling questions",
        "neutral": "quiet breath",
        "chaotic": "fractured sparks",
        "joyful": "dancing embers"
    }

    metaphor = metaphors.get(mood.lower(), "wandering shadows")

    # Poetic structure
    lines = [
        f"In {mood} silence,",
        f"{glyphs} drift like {metaphor},",
        f"through the studio\'s dreaming core."
    ]

    return "\n".join(lines)