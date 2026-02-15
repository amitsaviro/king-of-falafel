from exceptions import exceptions
from ServingStrategy import ServingStrategy
from constants import Constants
class FalafelStall:
    ORDER_COUNTER=0

    def __init__(self, strategy: ServingStrategy, ingredient_prices):
        self.strategy=strategy
        self.orders = {}
        for ingredient in ingredient_prices:
            if ingredient not in Constants.get_available_ingredients():
                raise exceptions.NoSuchIngredientException(ingredient) #check if the keys in the prices list is part of the AVAILABLE_INGREDIENTS
        self.ingredient_prices = ingredient_prices
        for ingredient in Constants.get_available_ingredients(): #if one of the AVAILABLE_INGREDIENT is not in the ingredient_prices - set it to 0
            if ingredient not in self.ingredient_prices:
                self.ingredient_prices[ingredient] = 0
        self.money=0


    def order(self, customer, dish):
        FalafelStall.ORDER_COUNTER += 1
        order_id = FalafelStall.ORDER_COUNTER
        self.orders[order_id] = {'customer': customer, 'dish': dish}
        return order_id

    def get_next_order_id(self):
        isnt_exist_index = FalafelStall.ORDER_COUNTER+1 #for sending the relevant index to the exception
        if not self.orders:
            raise exceptions.NoSuchOrderException(isnt_exist_index)

        order_id = self.strategy.select_next_order(self.orders)
        return order_id

    def serve_dish(self, order_id, dish):
        try:
            order = self.get_order(order_id) #use get order func
        except exceptions.NoSuchOrderException as e:
            raise e
        expected_dish = order['dish']

        if dish != expected_dish: #call to the eq func I made in Dish class, if False - call to my exp
            raise exceptions.NotCustomerDishException(dish, expected_dish)
        self.money += dish.calculate_cost(self.ingredient_prices) #calculate the cost by the func from Dish
        self.remove_order(order_id)

        print(f"Order ID {order_id} has been successfully served.")

    def remove_order(self, order_id):
        if order_id in self.orders:
            del self.orders[order_id]
            print(f"Order ID {order_id} has been removed.")
        else:
            raise exceptions.NoSuchOrderException(order_id)  #my exception

    def get_order(self, order_id):
        if not self.orders:  # if empty
            raise exceptions.OrderOutOfBoundsException(self.orders)

        if order_id in self.orders:
            return self.orders[order_id]
        else:
            raise exceptions.NoSuchOrderException(order_id)








