from recipe import find_matching_recipes
from insertionsort import insertion_sort_recipes
from dinnerqueue import DinnerQueue


def get_recommendations(recipe_table, available_ingredients, max_cook_time):

    # Find full and partial matches within the cooking time limit.
    full_matches, partial_matches = find_matching_recipes(
        recipe_table, available_ingredients, max_cook_time
    )

    recommended_recipes = full_matches + partial_matches

    # Priortize recipes by missing ingredients and cooking time.
    recommended_recipes = insertion_sort_recipes(
        recommended_recipes, available_ingredients
    )

    # Recommendation priority queue
    dinner_queue = DinnerQueue()

    for recipe in recommended_recipes:
        dinner_queue.enqueue(recipe)

    return dinner_queue
