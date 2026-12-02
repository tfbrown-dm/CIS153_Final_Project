from recipe import Recipe
from recipehashtable import RecipeHashTable


# Initialize hash table with preloaded recipes.
def load_recipes():
    recipe_table = RecipeHashTable()

    spaghetti = Recipe(
        "Spaghetti",
        ["pasta", "ground beef", "tomato sauce"],
        30,
        "Cook pasta, brown ground beef, add tomato sauce, "
        "and combine with cooked pasta.",
    )

    recipe_table.insert(spaghetti.name, spaghetti)

    tacos = Recipe(
        "Tacos",
        ["ground beef", "tortillas", "cheese", "lettuce"],
        20,
        "Brown ground beef, warm tortillas and assemble "
        "tacos with ground beef, cheese and lettuce.",
    )
    recipe_table.insert(tacos.name, tacos)

    cheese_quesadilla = Recipe(
        "Cheese Quesadilla",
        ["tortillas", "cheese"],
        15,
        "Place cheese between tortillas and cook in a hot skillet "
        "until golden brown and the cheese has melted.",
    )
    recipe_table.insert(cheese_quesadilla.name, cheese_quesadilla)

    grilled_cheese = Recipe(
        "Grilled Cheese",
        ["bread", "cheese", "butter"],
        10,
        "Butter the bread, place cheese between the slices, "
        "place in hot skillet and grill both sides until golden brown.",
    )
    recipe_table.insert(grilled_cheese.name, grilled_cheese)

    chicken_alfredo = Recipe(
        "Chicken Alfredo",
        ["chicken", "pasta", "alfredo sauce"],
        30,
        "Cook pasta and chicken. Heat alfredo sauce "
        "and combine with the cooked pasta and chicken.",
    )
    recipe_table.insert(chicken_alfredo.name, chicken_alfredo)

    chicken_stir_fry = Recipe(
        "Chicken Stir-Fry",
        ["chicken", "rice", "broccoli", "soy sauce"],
        25,
        "Cook rice. Cook chicken and broccoli in skillet, "
        "add soy sauce, and serve over rice.",
    )
    recipe_table.insert(chicken_stir_fry.name, chicken_stir_fry)

    cheeseburgers = Recipe(
        "Cheeseburgers",
        ["ground beef", "hamburger buns", "cheese", "lettuce"],
        25,
        "Form ground beef into patties and cook thoroughly. "
        "Top with cheese and serve on buns with lettuce.",
    )
    recipe_table.insert(cheeseburgers.name, cheeseburgers)

    chicken_quesadilla = Recipe(
        "Chicken Quesadilla",
        ["chicken", "tortillas", "cheese"],
        20,
        "Cook chicken, place chicken and cheese between "
        "tortillas, add to hot skillet and cook until golden brown.",
    )
    recipe_table.insert(chicken_quesadilla.name, chicken_quesadilla)

    baked_ziti = Recipe(
        "Baked Ziti",
        ["pasta", "tomato sauce", "cheese", "ground beef"],
        45,
        "Cook pasta and ground beef. Combine with tomato "
        "sauce, top with cheese and bake at 375F until golden brown.",
    )
    recipe_table.insert(baked_ziti.name, baked_ziti)

    chicken_and_rice = Recipe(
        "Chicken and Rice",
        ["chicken", "rice", "chicken broth"],
        40,
        "Cook chicken in skillet. Add rice and chicken broth "
        "and cover and simmer until the rice is tender and chicken is cooked.",
    )
    recipe_table.insert(chicken_and_rice.name, chicken_and_rice)

    return recipe_table


def get_ingredient_options(recipe_table):

    ingredient_options = set()

    for recipe in recipe_table.get_all_recipes():
        for ingredient in recipe.ingredients:
            ingredient_options.add(ingredient)

    return list(ingredient_options)
