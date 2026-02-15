from Personality import Personality
from Angry import Angry
from Furious import Furious
from  Explosive import Explosive
from Calm import  Calm
from Stoned import Stoned
class Chill(Personality):
    def adjust_mood(self, customer):
        waiting_time=customer.get_waiting_time()
        mood=customer.get_mood()
        if waiting_time > 120 and mood == Furious():
            customer.mood = Explosive()
        elif waiting_time > 90 and mood == Angry():
            customer.mood = Furious()
        elif waiting_time > 60 and mood == Calm():
            customer.mood = Angry()
        elif waiting_time > 40 and mood == Stoned():
            customer.mood = Calm()


    def __repr__(self):
        return "Chill"
