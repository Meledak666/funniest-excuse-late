"""One Line: The Funniest Excuse for Being Late — entry.

Writes the single excuse line (74 characters, gate 1-200) to
/output/entry.txt. Deterministic, no network, no dependencies.
"""

import os

LINE = "My toddler hid my keys in the freezer, next to last week's keys."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
