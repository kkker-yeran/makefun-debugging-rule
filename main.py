"""Output the one-sentence debugging rule entry to /output/entry.txt."""

import os

ENTRY = "If it worked yesterday and not today, you changed something \u2014 find the diff before you blame the code."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
