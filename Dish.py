from  exceptions import  exceptions
from constants import Constants

class Dish:
    def __init__(self, ingredients=[]):
        for ingredient in ingredients:
            if ingredient not in Constants.get_available_ingredients():
                raise exceptions.NoSuchIngredientException(ingredient)
        self.ingredients = ingredients

    def add_ingredient(self, ingredient):
        if ingredient not in Constants.get_available_ingredients():
            raise exceptions.NoSuchIngredientException(ingredient)
        self.ingredients.append(ingredient)
        print(f"Added {ingredient} to the dish.")

    def calculate_cost(self, ingredient_prices):
        total_cost = 0
        for ingredient in self.ingredients:
            if ingredient in ingredient_prices:
                total_cost += ingredient_prices[ingredient]
            else:
                raise exceptions.NoSuchIngredientException(ingredient)
        return total_cost

    def __eq__(self, other):
        if not isinstance(other, Dish):
            return False

        if len(self.ingredients) != len(other.ingredients):
            return False

        return sorted(self.ingredients) == sorted(other.ingredients)

    def __repr__(self):
        ingredients_str = ', '.join(self.ingredients)
        return f"* {ingredients_str} *"


