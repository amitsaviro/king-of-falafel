from ServingStrategy import ServingStrategy
from SpawnStrategy import SpawnStrategy
from constants import Constants
from FalafelStall import FalafelStall
from exceptions import exceptions
from Dish import Dish
import time

class Game:
    def __init__(self, spawn_strategy: SpawnStrategy, serving_strategy: ServingStrategy, ingredient_prices):
        self.spawn_strategy = spawn_strategy
        self.serving_strategy = serving_strategy
        self.ingredient_prices = ingredient_prices
        self.game_start = int(time.time())
        self.lives = 3
        available_ingredients_list = Constants.get_available_ingredients() #get the values from constant
        self.ingredient_dictionary = {ingredient: None for ingredient in available_ingredients_list}  # Create a dict from the constant tuple
        self.falafel_stall = FalafelStall(self.serving_strategy, ingredient_prices)  # Create a falafel stall

    def get_ingredient_input(self):
        print("Insert ingredients:")
        for index, ingredient in enumerate(self.ingredient_dictionary.keys()):  #print the dict
            print(f"{index}: {ingredient}")

        selected_ingredients = Dish([])
        ingredient_input = input("Enter ingredient indices (space-separated), or press Enter to finish: ")

        if ingredient_input.strip() == "":
            return selected_ingredients

        ingredient_indices = ingredient_input.split()

        for index in ingredient_indices:
            try:
                index = int(index)
                ingredient_list = list(self.ingredient_dictionary.keys())  # list by dict
                if index < 0 or index >= len(ingredient_list): #if out of index but int, continue
                    continue
                else:
                    selected_ingredients.add_ingredient(ingredient_list[index])
            except ValueError as e: #if value error, catch it and retry
                raise exceptions.NoSuchIngredientException(index) from e
            except exceptions.NoSuchIngredientException as e:
                print(f"Failed to create a Dish\n{str(e)}\nplease retry.")
                continue

        return selected_ingredients

    def remove_expired_orders(self):
        for order_id in list(self.falafel_stall.orders.keys()):  # List to avoid modifying during iteration
            customer = self.falafel_stall.orders[order_id]['customer']
            if customer.get_patience() <= 0:
                self.falafel_stall.remove_order(order_id) #delete order
                self.lives -= 1 #decrease live
                print(f"Customer {customer.name} left! Lives remaining: {self.lives}")
                if self.lives <= 0: #if the lives ended
                    print("Game Over!")
                    print(f"Final Score: {self.falafel_stall.money}")
                    return False  # Indicate the game should end
        return True  # Indicate the game should continue

    def run(self):
        while self.lives > 0:
            if not self.falafel_stall.orders:
                orders = self.spawn_strategy.create_orders()  # Generate new orders using the spawn strategy
                for order in orders:
                    customer = order['customer']
                    dish = order['dish']
                    self.falafel_stall.order(customer, dish)  # Place the new order

            try:
                self.update_customer_patience()  # Update the customer patience before serving the next order
                if not self.remove_expired_orders():  # Check if the game should end
                    break

                order_id = self.falafel_stall.get_next_order_id() #set the order
                order = self.falafel_stall.get_order(order_id)
                customer = order['customer']
                dish = order['dish']
                print(f"Customer:\n {customer}")
                print(f"Dish: {dish}")

                selected_dish = self.get_ingredient_input() #user try to serve it

                if selected_dish.ingredients: #if the user enter value
                    self.falafel_stall.serve_dish(order_id, selected_dish) #serve the dish (error by the serve dish func)
                else:
                    print("Dish not served, no ingredients selected.") #if empty

                if not self.remove_expired_orders():  # check lives after serving
                    break

            except Exception as e: #waiting for new orders
                print(f"Error: {str(e)}")
                print("Waiting for new orders...")

    def update_customer_patience(self):
        for order_id in self.falafel_stall.orders:
            customer = self.falafel_stall.orders[order_id]['customer']
            customer.personality.adjust_mood(customer)  # Update the mood based on waiting time
