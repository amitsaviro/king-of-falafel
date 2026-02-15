import random
from  Crazy import  Crazy
from  Chill import Chill
from Angry import Angry
from Calm import Calm
from Furious import Furious
from Explosive import   Explosive
from Stoned import Stoned
from FalafelStall import FalafelStall
from Customer import Customer
from Dish import Dish
from SpawnStrategy import SpawnStrategy
from constants import Constants
class RandomSpawnStrategy(SpawnStrategy):
    SPAWN_ID=0

    def __init__(self, max_dishes, max_ingredients):
        self.max_dishes = max_dishes
        self.max_ingredients = max_ingredients

    def create_orders(self):
        orders = []
        RandomSpawnStrategy.SPAWN_ID = random.randint(0, self.max_dishes)
        for _ in range(RandomSpawnStrategy.SPAWN_ID):
            customer_name = random.choice([str(random.randint(1000, 9999)), ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=6))])

            customer_personality = random.choice([Chill(), Crazy()])
            customer_mood = random.choice([Angry(), Furious(), Calm(), Stoned(), Explosive()])
            customer = Customer(customer_name, customer_mood, customer_personality)

            num_ingredients = random.randint(1, self.max_ingredients)
            ingredients = random.sample(Constants.get_available_ingredients(), num_ingredients)

            dish = Dish(ingredients)
            orders.append({'customer': customer, 'dish': dish})  # Add the order to the list

        return orders

