"""Built-in recipes and the logic that matches them to your ingredients."""

RECIPES = {
    "Nasi goreng": {"nasi", "telur", "bawang putih", "kecap manis", "saus sambel", "bawang merah"},
    "Telur dadar": {"telur", "mentega", "garam"},
    "Pasta bawang putih": {"pasta", "bawang putih", "minyak zaitun"},
    "Sup tomat": {"tomat", "bawang bombai", "bawang putih", "garam"},
    "Panekuk": {"tepung terigu", "telur", "susu"},
    "Roti panggang keju": {"roti", "keju", "mentega"},
}


def parse_ingredients(text):
    """Turn "Telur, nasi" into {"telur", "nasi"}."""
    return {item.strip().lower() for item in text.split(",") if item.strip()}


def find_recipes(have):
    """Return the names of recipes you have every ingredient for."""
    return sorted(name for name, needs in RECIPES.items() if needs <= have)
