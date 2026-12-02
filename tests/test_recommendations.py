import unittest
from recipe import Recipe
from recipehashtable import RecipeHashTable
from recommendations import get_recommendations


class TestRecommendations(unittest.TestCase):

    def setUp(self):
        self.recipe_table = RecipeHashTable()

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

        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)
        self.recipe_table.insert(self.tacos.name, self.tacos)

    def test_recommendation_order(self):
        available_ingredients = ["ground beef"]

        dinner_queue = get_recommendations(self.recipe_table, available_ingredients, 60)

        self.assertEqual(dinner_queue.dequeue(), self.spaghetti)
        self.assertEqual(dinner_queue.dequeue(), self.tacos)
        self.assertTrue(dinner_queue.is_empty())

    def test_full_match_priority(self):
        baked_ziti = Recipe(
            "Baked Ziti",
            ["pasta", "ground beef", "tomato sauce", "cheese"],
            45,
            "Prepare baked ziti.",
        )

        self.recipe_table.insert(baked_ziti.name, baked_ziti)

        available_ingredients = ["pasta", "ground beef", "tomato sauce"]

        dinner_queue = get_recommendations(self.recipe_table, available_ingredients, 60)

        self.assertEqual(dinner_queue.dequeue(), self.spaghetti)
        self.assertEqual(dinner_queue.dequeue(), baked_ziti)
        self.assertTrue(dinner_queue.is_empty())

    def test_cook_time_filtering(self):
        available_ingredients = ["ground beef"]

        dinner_queue = get_recommendations(self.recipe_table, available_ingredients, 20)

        self.assertEqual(dinner_queue.dequeue(), self.tacos)
        self.assertTrue(dinner_queue.is_empty())

    def test_no_matching_recipes(self):
        available_ingredients = ["chicken"]

        dinner_queue = get_recommendations(self.recipe_table, available_ingredients, 60)

        self.assertTrue(dinner_queue.is_empty())


if __name__ == "__main__":
    unittest.main()
