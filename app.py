"""Suggest foods you can make. Usage: python3 app.py "egg, butter, salt" """

import sys

from recipes import find_recipes, parse_ingredients


def main(args):
    have = parse_ingredients(",".join(args))
    if not have:
        print('Usage: python3 app.py "egg, butter, salt"')
        return 1

    matches = find_recipes(have)
    if not matches:
        print("No matching recipes. Try adding more ingredients.")
        return 0

    print("You can make:")
    for name in matches:
        print(f"- {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
