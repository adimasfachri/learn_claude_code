"""Suggest foods you can make. Usage: python3 app.py "telur, mentega, garam" """

import sys

from recipes import find_almost, find_recipes, parse_ingredients


def main(args):
    have = parse_ingredients(",".join(args))
    if not have:
        print('Cara pakai: python3 app.py "telur, mentega, garam"')
        return 1

    matches = find_recipes(have)
    almost = find_almost(have)
    if not matches and not almost:
        print("Tidak ada resep yang cocok. Coba tambahkan bahan lain.")
        return 0

    if matches:
        print("Kamu bisa membuat:")
        for name in matches:
            print(f"- {name}")
    if almost:
        print("Hampir bisa dibuat:")
        for name, missing in almost:
            print(f"- {name} (kurang: {', '.join(missing)})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
