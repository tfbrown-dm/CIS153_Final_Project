import unittest
from recipe import Recipe
from insertionsort import insertion_sort_recipes


class TestInsertionSort(unittest.TestCase):
    def setUp(self):

        self.spaghetti = Recipe(
            "Spaghetti", ["pasta", "ground beef", "tomato sauce"], 30, "Cook spaghetti."
        )

        self.tacos = Recipe(
            "Tacos",
            ["ground beef", "tortillas", "cheese", "lettuce"],
            20,
            "Prepare tacos.",
        )

    def test_sort_by_missing_ingredients(self):
        available_ingredients = ["ground beef"]
        recipes = [self.tacos, self.spaghetti]

        sorted_recipes = insertion_sort_recipes(recipes, available_ingredients)

        self.assertEqual(sorted_recipes, [self.spaghetti, self.tacos])

    def test_sort_by_cook_time(self):
        available_ingredients = ["ground beef", "cheese"]
        recipes = [self.spaghetti, self.tacos]

        sorted_recipes = insertion_sort_recipes(recipes, available_ingredients)

        self.assertEqual(sorted_recipes, [self.tacos, self.spaghetti])

    def test_sort_empty_list(self):
        self.assertEqual(insertion_sort_recipes([], []), [])

    def test_sort_single_recipe(self):
        recipes = [self.spaghetti]

        self.assertEqual(
            insertion_sort_recipes(recipes, ["ground beef"]), [self.spaghetti]
        )

    def test_already_sorted(self):
        available_ingredients = ["ground beef"]
        recipes = [self.spaghetti, self.tacos]

        sorted_recipes = insertion_sort_recipes(recipes, available_ingredients)

        self.assertEqual(sorted_recipes, [self.spaghetti, self.tacos])


if __name__ == "__main__":
    unittest.main()
