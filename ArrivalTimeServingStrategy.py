from ServingStrategy import ServingStrategy
from exceptions import exceptions
class ArrivalTimeServingStrategy(ServingStrategy):
    def select_next_order(self, orders):
        if not orders:
            raise exceptions.OrderOutOfBoundsException(orders)

        sorted_orders = sorted(orders.items(), key=lambda x: x[1]['customer'].arrive_time)

        order_id = sorted_orders[0][0]

        return order_id

