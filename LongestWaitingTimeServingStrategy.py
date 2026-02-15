from ServingStrategy import ServingStrategy
from exceptions import exceptions
class LongestWaitingTimeServingStrategy(ServingStrategy):

    def select_next_order(self, orders):
        if not orders:
            raise exceptions.OrderOutOfBoundsException(orders)

        sorted_orders = sorted(orders.items(), key=lambda x: x[1]['customer'].get_waiting_time(), reverse=True)

        order_id = sorted_orders[0][0]

        return order_id

