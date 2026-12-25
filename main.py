"""Late because the cat sat on the shoes."""

import os

TEXT = (
    "I was ready at eight. My cat claimed both shoes as heated thrones, "
    "and moving royalty before breakfast is a punishable household offense."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
