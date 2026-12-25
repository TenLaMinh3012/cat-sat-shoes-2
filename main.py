"""Late: the cat claimed both shoes."""

import os

# Heated thrones must not move before breakfast.
READY = "I was ready at eight."
THRONE = "My cat claimed both shoes as heated thrones,"
LAW = "and moving royalty before breakfast is a punishable household offense."
LIMIT = 200


def build_line() -> str:
    beats = [READY, THRONE, LAW]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    excuse = build_line()
    check(excuse)
    emit(excuse)
