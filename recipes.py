"""Built-in recipes and the logic that matches them to your ingredients."""

RECIPES = {
    "Fried rice": {"rice", "egg", "garlic", "soy sauce"},
    "Omelette": {"egg", "butter", "salt"},
    "Garlic pasta": {"pasta", "garlic", "olive oil"},
    "Tomato soup": {"tomato", "onion", "garlic", "salt"},
    "Pancakes": {"flour", "egg", "milk"},
    "Grilled cheese": {"bread", "cheese", "butter"},
}


def parse_ingredients(text):
    """Turn "Egg, rice" into {"egg", "rice"}."""
    return {item.strip().lower() for item in text.split(",") if item.strip()}


def find_recipes(have):
    """Return the names of recipes you have every ingredient for."""
    return sorted(name for name, needs in RECIPES.items() if needs <= have)
