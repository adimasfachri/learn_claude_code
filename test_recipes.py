import unittest

from recipes import find_recipes, parse_ingredients


class ParseIngredientsTest(unittest.TestCase):
    def test_ignores_case_spaces_and_blanks(self):
        self.assertEqual(parse_ingredients(" Telur, kecap asin ,,"), {"telur", "kecap asin"})

    def test_empty_text(self):
        self.assertEqual(parse_ingredients(""), set())


class FindRecipesTest(unittest.TestCase):
    def test_finds_recipe_when_you_have_everything(self):
        self.assertEqual(find_recipes({"telur", "mentega", "garam"}), ["Telur dadar"])

    def test_extra_ingredients_are_fine(self):
        self.assertEqual(find_recipes({"telur", "mentega", "garam", "nasi"}), ["Telur dadar"])

    def test_skips_recipe_with_a_missing_ingredient(self):
        self.assertEqual(find_recipes({"telur", "mentega"}), [])


if __name__ == "__main__":
    unittest.main()
