"""Built-in recipes and the logic that matches them to your ingredients."""

RECIPES = {
    "Nasi goreng": {"nasi", "telur", "bawang putih", "kecap manis", "saus sambal", "bawang merah"},
    "Telur dadar": {"telur", "mentega", "garam"},
    "Pasta bawang putih": {"pasta", "bawang putih", "minyak zaitun"},
    "Sup tomat": {"tomat", "bawang bombai", "bawang putih", "garam"},
    "Panekuk": {"tepung terigu", "telur", "susu"},
    "Roti panggang keju": {"roti", "keju", "mentega"},
}

# Other spellings people type, mapped to the spelling used in RECIPES.
ALIASES = {
    "saus sambel": "saus sambal",
}


def parse_ingredients(text):
    """Turn "Telur, nasi" into {"telur", "nasi"}, using the spellings in RECIPES."""
    items = {item.strip().lower() for item in text.split(",") if item.strip()}
    return {ALIASES.get(item, item) for item in items}


def find_recipes(have):
    """Return the names of recipes you have every ingredient for."""
    return sorted(name for name, needs in RECIPES.items() if needs <= have)


def find_almost(have, max_missing=2):
    """Return (name, missing ingredients) for recipes you're close to making.

    Recipes with the fewest missing ingredients come first.
    """
    almost = []
    for name, needs in RECIPES.items():
        missing = needs - have
        if 1 <= len(missing) <= max_missing:
            almost.append((name, sorted(missing)))
    return sorted(almost, key=lambda item: (len(item[1]), item[0]))
