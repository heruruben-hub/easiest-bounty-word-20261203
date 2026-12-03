"""Write the single-word entry for this make.fun bounty."""

import os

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
