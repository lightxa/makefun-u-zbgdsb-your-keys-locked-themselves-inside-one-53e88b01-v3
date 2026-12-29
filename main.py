"""Write the locked keys excuse entry for variant 3."""

import os

ENTRY = (
    "Look, we have spent years being jabbed into the wrong lock in the rain "
    "while you blamed us, so tonight we are inside with the kettle, the couch, "
    "and your dignity, and you can knock like everyone else."
)


OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def main():
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert len(ENTRY) < 280
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
