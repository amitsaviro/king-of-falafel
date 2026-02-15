from abc import ABC, abstractmethod
class Mood(ABC):
    @abstractmethod
    def __init__(self, patience_modifier=2, strength=2):
        self.patience_modifier = patience_modifier
        self.strength = strength
    @abstractmethod
    def get_patience_factor(self, customer):
        pass

    @abstractmethod
    def __repr__(self):
        pass
