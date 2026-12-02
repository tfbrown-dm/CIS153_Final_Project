import unittest
from recipehashtable import RecipeHashTable
from recipe import Recipe


class TestRecipeHashTable(unittest.TestCase):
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

    def test_empty_hash_table(self):
        self.assertEqual(self.recipe_table.get_all_recipes(), [])

    def test_insert_and_get(self):
        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)

        self.assertEqual(self.recipe_table.get(self.spaghetti.name), self.spaghetti)

    def test_non_existent_recipe(self):
        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)

        self.assertIsNone(self.recipe_table.get("Pizza"))

    def test_update_existing_recipe(self):
        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)
        self.recipe_table.insert(self.spaghetti.name, self.tacos)

        self.assertEqual(self.recipe_table.get(self.spaghetti.name), self.tacos)

        self.assertEqual(len(self.recipe_table.get_all_recipes()), 1)

    def test_hash_collision(self):
        collision_table = RecipeHashTable(initial_capacity=1)

        collision_table.insert(self.spaghetti.name, self.spaghetti)
        collision_table.insert(self.tacos.name, self.tacos)

        self.assertEqual(collision_table.get(self.spaghetti.name), self.spaghetti)

        self.assertEqual(collision_table.get(self.tacos.name), self.tacos)

    def test_get_all_recipes(self):
        self.recipe_table.insert(self.spaghetti.name, self.spaghetti)
        self.recipe_table.insert(self.tacos.name, self.tacos)

        self.assertCountEqual(
            self.recipe_table.get_all_recipes(), [self.spaghetti, self.tacos]
        )


if __name__ == "__main__":
    unittest.main()
