"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "In our defense, the cat was asleep on us by the warm laundry, and "
    "after years of 6am gym trips you slept through, we figured one "
    "of us should finally get to stay in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
