"""Variant 3 one-sentence excuse from the keys themselves.

Variant 3 turns years of rainy wrong-lock blame into a cosy revenge with the kettle, the couch, and your dignity.
"""

import os

ENTRY = 'Look, we have spent years being jabbed into the wrong lock in the rain while you blamed us, so tonight we are inside with the kettle, the couch, and your dignity, and you can knock like everyone else.'


def main():
    assert ENTRY.endswith("."), "entry must end with a period"
    assert not any(c in ENTRY[:-1] for c in ".!?"), "entry must be one sentence"
    assert len(ENTRY) < 280, "entry must be under 280 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
