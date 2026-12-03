"""Write the single-word entry for this make.fun bounty.

The entry must be exactly one word with no surrounding whitespace,
so ``main`` validates that constraint before writing it out.
"""

import os

# The chosen word evokes light lingering after something beautiful ends.
ENTRY = "afterglow"


def main() -> None:
    assert ENTRY
    assert " " not in ENTRY
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert len(ENTRY) <= 280

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
