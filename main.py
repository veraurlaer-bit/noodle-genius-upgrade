"""Write the competition entry to /output/entry.txt."""

import os

ENTRY = "Before adding water, sizzle the seasoning packet in hot garlic oil until it blooms fragrant and golden — the flat broth turns deep, glossy, restaurant-rich."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
