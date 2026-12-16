"""
Recipe class and methods to identify missing ingredients and determine full/partial matches.
"""


class Recipe:
    def __init__(self, name, ingredients, cook_time, instructions):
        self.name = name
        self.ingredients = ingredients
        self.cook_time = cook_time
        self.instructions = instructions

    def get_missing_ingredients(self, available_ingredients):
        missing_ingredients = []

        for ingredient in self.ingredients:
            if ingredient not in available_ingredients:
                missing_ingredients.append(ingredient)
        return missing_ingredients

    # Full match requires all recipe ingredients to be available.
    def is_full_match(self, available_ingredients):

        for ingredient in self.ingredients:
            if ingredient not in available_ingredients:
                return False

        return True

    def contains_available_ingredients(self, available_ingredients):
        for ingredient in available_ingredients:
            if ingredient not in self.ingredients:
                return False

        return True

    # Partial match contains all selected ingredients
    # but requires additional ingredients.
    def is_partial_match(self, available_ingredients):

        if self.is_full_match(available_ingredients):
            return False

        return self.contains_available_ingredients(available_ingredients)


# Skip recipes that exceed the max cooking time before matching.
def find_matching_recipes(recipe_table, available_ingredients, max_cook_time=None):
    full_matches = []
    partial_matches = []

    for recipe in recipe_table.get_all_recipes():

        if max_cook_time is not None and recipe.cook_time > max_cook_time:
            continue

        if recipe.is_full_match(available_ingredients):
            full_matches.append(recipe)

        elif recipe.contains_available_ingredients(available_ingredients):
            partial_matches.append(recipe)

    return full_matches, partial_matches
