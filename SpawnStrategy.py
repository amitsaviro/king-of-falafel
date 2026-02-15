from abc import ABC, abstractmethod

class SpawnStrategy(ABC):
    @abstractmethod
    def create_orders(self):
        pass