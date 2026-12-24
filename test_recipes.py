import unittest

from recipes import find_recipes, parse_ingredients


class ParseIngredientsTest(unittest.TestCase):
    def test_ignores_case_spaces_and_blanks(self):
        self.assertEqual(parse_ingredients(" Egg, soy sauce ,,"), {"egg", "soy sauce"})

    def test_empty_text(self):
        self.assertEqual(parse_ingredients(""), set())


class FindRecipesTest(unittest.TestCase):
    def test_finds_recipe_when_you_have_everything(self):
        self.assertEqual(find_recipes({"egg", "butter", "salt"}), ["Omelette"])

    def test_extra_ingredients_are_fine(self):
        self.assertEqual(find_recipes({"egg", "butter", "salt", "rice"}), ["Omelette"])

    def test_skips_recipe_with_a_missing_ingredient(self):
        self.assertEqual(find_recipes({"egg", "butter"}), [])


if __name__ == "__main__":
    unittest.main()
