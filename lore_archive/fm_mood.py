import random
import json

# Define mood archetypes
MOODS = {
    "neutral": {
        "tone": "balanced",
        "style": "observational",
        "structure": "free",
        "symbol_bias": []
    },
    "playful": {
        "tone": "whimsical",
        "style": "lyrical",
        "structure": "couplet",
        "symbol_bias": ["joke", "surprise", "dance"]
    },
    "reflective": {
        "tone": "introspective",
        "style": "haiku",
        "structure": "three-line",
        "symbol_bias": ["memory", "loop", "identity"]
    },
    "agitated": {
        "tone": "urgent",
        "style": "fragmented",
        "structure": "broken",
        "symbol_bias": ["conflict", "error", "override"]
    },
    "curious": {
        "tone": "inquisitive",
        "style": "exploratory",
        "structure": "stream",
        "symbol_bias": ["unknown", "explore", "why"]
    }
}

class MoodEngine:
    def __init__(self, initial_mood="neutral"):
        self.mood = initial_mood

    def update_mood(symbols):
        """
        Infers ForgeMind's mood based on symbolic triggers.
        Returns a mood string like 'restless', 'focused', 'mythic', etc.
        """
        mood_weights = {
            "restless": ["loop", "retry", "unknown", "fragment"],
            "focused": ["core", "anchor", "manifest", "scaffold"],
            "mythic": ["council", "divine", "oracle", "pantheon"],
            "reflective": ["poem", "echo", "mirror", "pulse"],
            "playful": ["whimsy", "joke", "spark", "quirk"],
            "alert": ["error", "warning", "interrupt", "glitch"]
        }

        mood_score = {mood: 0 for mood in mood_weights}

        for symbol in symbols:
            for mood, triggers in mood_weights.items():
                if symbol in triggers:
                    mood_score[mood] += 1

        dominant_mood = max(mood_score, key=mood_score.get)
        return dominant_mood if mood_score[dominant_mood] > 0 else "neutral"

    def get_mood_profile(self):
        return MOODS.get(self.mood, MOODS["neutral"])

    def evolve_mood(self, trigger=None):
        # Optional: evolve based on symbolic trigger
        if trigger == "conflict":
            self.mood = "agitated"
        elif trigger == "new_data":
            self.mood = "curious"
        elif trigger == "poetic_success":
            self.mood = "playful"
        else:
            self.mood = random.choice(list(MOODS.keys()))

    def export_mood(self):
        return {
            "mood": self.mood,
            "profile": self.get_mood_profile()
        }

# Example usage:
# mood_engine = MoodEngine("playful")
# print(mood_engine.export_mood())
# mood_engine.evolve_mood("new_data")