import time
from Personality import Personality
from Mood import Mood
from FalafelStall import FalafelStall
class Customer:
    def __init__(self, name, mood: Mood, personality: Personality, patience=100.0, arrive_time=int(time.time())):
        self.name = name
        self.mood = mood
        self.personality = personality
        self.patience = patience
        self.arrive_time = arrive_time

    def get_mood(self):
        return self.mood

    def get_waiting_time(self):
        current_time = int(time.time())
        return current_time - self.arrive_time

    def place_order(self, stall, dish):
        order_id = stall.order(self, dish)

    def get_patience(self):
        self.mood=self.get_mood()
        self.patience -= int(self.mood.get_patience_factor(self)*self.patience)
        return self.patience

    def __repr__(self):
        attributes = {
            "name": self.name,
            "mood": str(self.mood),
            "personality": str(self.personality),
            "patience": self.patience,
        }

        max_length = max(len(f"{key}: {value}") for key, value in attributes.items())
        border = "*" * (max_length + 4)
        lines = [f"* {key}: {value} " + " " * (max_length - len(f"{key}: {value}")) + " *" for key, value in attributes.items()]
        result = f"{border}\n" + "\n".join(lines) + f"\n{border}"
        return result


