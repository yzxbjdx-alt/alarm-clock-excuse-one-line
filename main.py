"""Entry program for the make.fun alarm-clock excuse contest.

Writes the one-line excuse to /output/entry.txt so the judge can read it.
"""

import os

ENTRY = (
    "I rang at 7. You buried me in the laundry pile. "
    "I spent the morning muffled by your gym shorts, "
    "reconsidering our contract."
)
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
