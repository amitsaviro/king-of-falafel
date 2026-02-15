from Mood import Mood

class Stoned(Mood):
    def __init__(self, patience_modifier=2, strength=2, chill_modifier=0.5):
        Mood.__init__(self, patience_modifier=2, strength=2)
        self.chill_modifier=chill_modifier

    def get_patience_factor(self, customer):
        factor = 1.05*(customer.get_waiting_time()/60)*self.patience_modifier*self.strength*self.chill_modifier
        return factor

    def __repr__(self):
        return "Stoned"