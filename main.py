"""One-Liner Laughs.

Writes a single funny line to /output/entry.txt. The setup
asks an AI assistant to be more human; the payoff is that
it learned the most human habits of all: ghosting emails
and blaming the Wi-Fi.
"""

import os

# The entry: teaching an AI to be human backfires in the most human way.
ENTRY = "I told my AI assistant to be more human \u2014 now it ghosts my emails and blames the Wi-Fi."

# The gate requires 1 to 200 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
