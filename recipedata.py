from recipe import Recipe
from recipehashtable import RecipeHashTable

"""
Methods to load recipes and get ingrdient options.
"""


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

    cheese_pizza = Recipe(
        "Cheese Pizza",
        ["pizza crust", "tomato sauce", "cheese"],
        25,
        "Spread tomato sauce over pizza crust, top with cheese, "
        "and bake at 425F until the cheese has melted.",
    )
    recipe_table.insert(cheese_pizza.name, cheese_pizza)

    beef_quesadilla = Recipe(
        "Beef Quesadilla",
        ["ground beef", "tortillas", "cheese"],
        20,
        "Brown ground beef, place beef and cheese between "
        "tortillas, and cook in a skillet until golden brown.",
    )
    recipe_table.insert(beef_quesadilla.name, beef_quesadilla)

    chicken_tacos = Recipe(
        "Chicken Tacos",
        ["chicken", "tortillas", "cheese", "lettuce"],
        25,
        "Cook and shred chicken, warm tortillas, and assemble "
        "tacos with chicken, cheese and lettuce.",
    )
    recipe_table.insert(chicken_tacos.name, chicken_tacos)

    buttered_pasta = Recipe(
        "Buttered Pasta",
        ["pasta", "butter"],
        15,
        "Cook pasta until tender, drain, and toss with " "butter until evenly coated.",
    )
    recipe_table.insert(buttered_pasta.name, buttered_pasta)

    chicken_parmesan = Recipe(
        "Chicken Parmesan",
        ["chicken", "tomato sauce", "cheese", "pasta"],
        45,
        "Cook pasta and chicken. Top chicken with tomato sauce "
        "and cheese, bake at 375F until cheese melts, and serve over pasta.",
    )
    recipe_table.insert(chicken_parmesan.name, chicken_parmesan)

    beef_and_rice = Recipe(
        "Beef and Rice",
        ["ground beef", "rice", "soy sauce"],
        25,
        "Cook rice and brown ground beef in a skillet. "
        "Combine with soy sauce and stir until heated through.",
    )
    recipe_table.insert(beef_and_rice.name, beef_and_rice)

    broccoli_alfredo = Recipe(
        "Broccoli Alfredo",
        ["pasta", "broccoli", "alfredo sauce"],
        25,
        "Cook pasta and steam broccoli. Heat alfredo sauce "
        "and combine with cooked pasta and broccoli.",
    )
    recipe_table.insert(broccoli_alfredo.name, broccoli_alfredo)

    chicken_sandwich = Recipe(
        "Chicken Sandwich",
        ["chicken", "hamburger buns", "cheese", "lettuce"],
        20,
        "Cook chicken thoroughly in a skillet, top with cheese, "
        "and serve on hamburger buns with lettuce.",
    )
    recipe_table.insert(chicken_sandwich.name, chicken_sandwich)

    beef_burrito = Recipe(
        "Beef Burrito",
        ["ground beef", "tortillas", "rice", "cheese"],
        30,
        "Cook rice and brown ground beef. Place beef, rice "
        "and cheese in warm tortillas and roll into burritos.",
    )
    recipe_table.insert(beef_burrito.name, beef_burrito)

    cheesy_broccoli_rice = Recipe(
        "Cheesy Broccoli Rice",
        ["rice", "broccoli", "cheese", "chicken broth"],
        30,
        "Cook rice in chicken broth, steam broccoli, "
        "and stir together with cheese until melted.",
    )
    recipe_table.insert(cheesy_broccoli_rice.name, cheesy_broccoli_rice)

    return recipe_table


def get_ingredient_options(recipe_table):

    ingredient_options = set()

    for recipe in recipe_table.get_all_recipes():
        for ingredient in recipe.ingredients:
            ingredient_options.add(ingredient)

    return list(ingredient_options)
