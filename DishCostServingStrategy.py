from ServingStrategy import ServingStrategy
from exceptions import exceptions

class DishCostServingStrategy(ServingStrategy):
    def __init__(self, ingredient_prices):
        self.ingredient_prices = ingredient_prices

    def select_next_order(self, orders):
        if not orders:
            raise exceptions.OrderOutOfBoundsException(orders)

        sorted_orders = sorted(orders.items(), key=lambda x: x[1]['dish'].calculate_cost(self.ingredient_prices), reverse=True)
        order_id = sorted_orders[0][0]
        return order_id
