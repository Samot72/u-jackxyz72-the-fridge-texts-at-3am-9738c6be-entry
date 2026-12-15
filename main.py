"""The Fridge Texts at 3AM — one line, dry and slightly needy."""

import os

LINE = (
    "3:07 a.m. — opened twice, took nothing, left the milk to expire "
    "in front of witnesses. The leftover rice isn't mad, just cold. "
    "Like the rest of us in here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
