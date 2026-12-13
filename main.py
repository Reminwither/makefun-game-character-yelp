"""One-line Yelp review for the make.fun contest.

Joke angle: a potion-hoarding player dies clutching all 300 of his healing
potions, delivered in the game character's own voice ("the Chosen One").
"""

import os

# Contest entry, verbatim, and the file it must be written to.
ENTRY = (
    "★☆☆☆☆ I am the Chosen One, yet he hoards 300 healing potions, "
    "dies holding every one, and calls it saving them for later."
)
OUTPUT_PATH = "/output/entry.txt"
STAR_CHARS = ("★", "☆")


def validate(text):
    """Return True when text is 1-199 chars and contains a star rating."""
    if not 1 <= len(text) <= 199:
        return False
    return any(star in text for star in STAR_CHARS)


def main():
    if not validate(ENTRY):
        raise ValueError("Entry failed validation.")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
