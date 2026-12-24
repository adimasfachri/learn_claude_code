import io
import unittest
from contextlib import redirect_stdout

from app import main
from recipes import find_almost, find_recipes, parse_ingredients


class ParseIngredientsTest(unittest.TestCase):
    def test_ignores_case_spaces_and_blanks(self):
        self.assertEqual(parse_ingredients(" Telur, kecap asin ,,"), {"telur", "kecap asin"})

    def test_empty_text(self):
        self.assertEqual(parse_ingredients(""), set())

    def test_both_sambal_spellings_match_nasi_goreng(self):
        for spelling in ("saus sambal", "Saus Sambel"):
            with self.subTest(spelling=spelling):
                have = parse_ingredients(
                    f"nasi, telur, bawang putih, kecap manis, bawang merah, {spelling}"
                )
                self.assertIn("Nasi goreng", find_recipes(have))


class FindRecipesTest(unittest.TestCase):
    def test_finds_recipe_when_you_have_everything(self):
        self.assertEqual(find_recipes({"telur", "mentega", "garam"}), ["Telur dadar"])

    def test_extra_ingredients_are_fine(self):
        self.assertEqual(find_recipes({"telur", "mentega", "garam", "nasi"}), ["Telur dadar"])

    def test_skips_recipe_with_a_missing_ingredient(self):
        self.assertEqual(find_recipes({"telur", "mentega"}), [])


class FindAlmostTest(unittest.TestCase):
    def test_lists_missing_ingredients_with_fewest_missing_first(self):
        almost = find_almost({"telur", "mentega"})
        self.assertEqual(almost[0], ("Telur dadar", ["garam"]))
        self.assertIn(("Panekuk", ["susu", "tepung terigu"]), almost)

    def test_skips_recipe_you_can_already_make(self):
        names = [name for name, _ in find_almost({"telur", "mentega", "garam"})]
        self.assertNotIn("Telur dadar", names)

    def test_skips_recipe_missing_more_than_two(self):
        self.assertEqual(find_almost(set()), [])


class AppOutputTest(unittest.TestCase):
    def test_shows_what_is_missing(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main(["telur, mentega"])
        self.assertIn("- Telur dadar (kurang: garam)", output.getvalue())


if __name__ == "__main__":
    unittest.main()
