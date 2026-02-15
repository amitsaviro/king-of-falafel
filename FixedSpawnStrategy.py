from exceptions import exceptions
from SpawnStrategy import SpawnStrategy
from  FalafelStall import FalafelStall
import copy

class FixedSpawnStrategy(SpawnStrategy):
    def __init__(self, lst_orders, index):
        self.lst_orders = lst_orders
        self.index = index

    def create_orders(self):
        if self.index >= len(self.lst_orders):
            return exceptions.OrderOutOfBoundsException(self.lst_orders)  # Return exception - empty list if the index is not exist

        orders = copy.deepcopy(self.lst_orders[self.index]) #unchianging the original order list
        generated_orders = []
        for customer, dish in orders:
            generated_orders.append({'customer': customer, 'dish': dish})

        self.index+=1
        return generated_orders
