from Personality import Personality
from Angry import Angry
from Furious import Furious
from  Explosive import Explosive

class Crazy(Personality):
     def adjust_mood(self, customer):
        waiting_time = customer.get_waiting_time()
        mood=customer.get_mood()
        if waiting_time >40:
            customer.mood=Explosive()
        elif waiting_time>30 and mood != Explosive():
            customer.mood= Furious()
        elif waiting_time>20 and mood != Explosive() or Furious():
            customer.mood = Angry()


     def __repr__(self):
        return "Crazy"






