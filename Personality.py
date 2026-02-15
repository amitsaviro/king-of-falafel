from abc import ABC, abstractmethod
class Personality(ABC):

    @abstractmethod
    def adjust_mood(self, customer):
        pass

    @abstractmethod
    def __repr__(self):
        pass