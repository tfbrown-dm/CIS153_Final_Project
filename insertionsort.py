"""
Insertion sort implementation to organize recipe recommendations by the number of missing ingredients, followed by cook time. Fewer missing ingredients and shorter times are prioritized.
"""


def insertion_sort_recipes(recipes, available_ingredients):

    # Calucute missing ingredient counts.
    missing_counts = {}

    for recipe in recipes:
        missing_counts[recipe] = len(
            recipe.get_missing_ingredients(available_ingredients)
        )

    for i in range(1, len(recipes)):
        current_recipe = recipes[i]
        j = i - 1

        current_missing = missing_counts[current_recipe]

        while j >= 0:
            previous_recipe = recipes[j]

            previous_missing = missing_counts[previous_recipe]

            # Prioritize recipes with fewer missing ingredients.
            # Shorter cooking time is a tie breaker.
            if previous_missing > current_missing or (
                previous_missing == current_missing
                and previous_recipe.cook_time > current_recipe.cook_time
            ):

                recipes[j + 1] = previous_recipe
                j -= 1
            else:
                break
        # Insert the current recipe into its correct sorted position.
        recipes[j + 1] = current_recipe
    return recipes
