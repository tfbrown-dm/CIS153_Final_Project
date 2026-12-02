import unittest
from recipedata import load_recipes, get_ingredient_options


class TestRecipeData(unittest.TestCase):

    def setUp(self):
        self.recipe_table = load_recipes()

    def test_load_recipes(self):
        recipes = self.recipe_table.get_all_recipes()

        self.assertGreater(len(recipes), 0)

    def test_ingredient_options(self):
        ingredient_options = get_ingredient_options(self.recipe_table)

        expected_ingredients = set()

        for recipe in self.recipe_table.get_all_recipes():
            expected_ingredients.update(recipe.ingredients)

        self.assertCountEqual(ingredient_options, expected_ingredients)

    def test_valid_recipe_data(self):
        for recipe in self.recipe_table.get_all_recipes():
            with self.subTest(recipe=recipe.name):
                self.assertTrue(recipe.name.strip())
                self.assertTrue(recipe.ingredients)
                self.assertGreater(recipe.cook_time, 0)
                self.assertTrue(recipe.instructions.strip())


if __name__ == "__main__":
    unittest.main()
