"""Write one deadpan excuse for being late to /output/entry.txt."""

import os

LINE = (
    "A spider held me hostage in the shower; after twenty minutes "
    "of negotiations, it kept the bathroom."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
