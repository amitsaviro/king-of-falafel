from Mood import Mood

class Furious(Mood):
    def __init__(self, patience_modifier=2, strength=2):
        Mood.__init__(self, patience_modifier=2, strength=2)

    def get_patience_factor(self, customer):
        factor = 1.3 * (customer.get_waiting_time() / 60) * self.patience_modifier * self.strength * 2
        return factor

    def __repr__(self):
        return "Furious"
