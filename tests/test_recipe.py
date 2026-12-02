import unittest
from recipe import Recipe, find_matching_recipes
from recipehashtable import RecipeHashTable


class TestRecipe(unittest.TestCase):
    def setUp(self):

        self.spaghetti = Recipe(
            "Spaghetti",
            ["pasta", "ground beef", "tomato sauce"],
            30,
            "Cook pasta and ground beef, then add sauce.",
        )

        self.tacos = Recipe(
            "Tacos",
            ["ground beef", "tortillas", "cheese", "lettuce"],
            20,
            "Cook ground beef and assemble tacos.",
        )

        self.recipe_table = RecipeHashTable()

        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)
        self.recipe_table.insert(self.tacos.name, self.tacos)

    def test_get_missing_ingredients(self):
        available_ingredients = ["pasta", "ground beef"]

        self.assertEqual(
            self.spaghetti.get_missing_ingredients(available_ingredients),
            ["tomato sauce"],
        )

    def test_full_match(self):
        available_ingredients = ["pasta", "ground beef", "tomato sauce", "cheese"]

        self.assertTrue(self.spaghetti.is_full_match(available_ingredients))

        self.assertFalse(self.spaghetti.is_partial_match(available_ingredients))

    def test_partial_match(self):
        available_ingredients = ["pasta", "ground beef"]

        self.assertTrue(self.spaghetti.is_partial_match(available_ingredients))

        self.assertFalse(self.spaghetti.is_full_match(available_ingredients))

    def test_no_match(self):
        available_ingredients = ["pasta", "cheese"]

        self.assertFalse(self.spaghetti.is_full_match(available_ingredients))

        self.assertFalse(self.spaghetti.is_partial_match(available_ingredients))

    def test_find_matching_recipes(self):

        available_ingredients = ["pasta", "ground beef", "tomato sauce"]

        full_matches, partial_matches = find_matching_recipes(
            self.recipe_table, available_ingredients
        )

        self.assertEqual(full_matches, [self.spaghetti])
        self.assertEqual(partial_matches, [])

    def test_find_partial_matches(self):

        available_ingredients = ["ground beef"]

        full_matches, partial_matches = find_matching_recipes(
            self.recipe_table, available_ingredients
        )

        self.assertEqual(full_matches, [])
        self.assertCountEqual(partial_matches, [self.spaghetti, self.tacos])

    def test_filter_recipes_by_cook_time(self):
        available_ingredients = ["ground beef"]

        full_matches, partial_matches = find_matching_recipes(
            self.recipe_table, available_ingredients, 20
        )

        self.assertEqual(full_matches, [])
        self.assertEqual(partial_matches, [self.tacos])


if __name__ == "__main__":
    unittest.main()
