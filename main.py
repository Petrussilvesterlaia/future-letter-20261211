"""Write a short letter to a future self about one crypto lesson."""

import os

LETTER = """Dear future me,

Remember the night you kept refreshing a dead token's chart at 2 a.m., eating cold instant noodles while your sell button sat untouched because selling felt like admitting it was over. That silence cost more than the money.

Now I write my exit price before I buy, and I honour it even when hope argues. Please keep doing that, especially on the nights hope sounds kind.

— Past you
"""

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    if not isinstance(text, str):
        raise TypeError("letter must be text")
    if not 1 <= len(text) <= 500:
        raise ValueError("letter must be between 1 and 500 characters")
    if not text.strip():
        raise ValueError("letter must not be only whitespace")
    for character in text:
        if character != "\n" and ord(character) < 32:
            raise ValueError("letter must not contain control characters")
        if ord(character) == 127:
            raise ValueError("letter must not contain control characters")


def main():
    validate(LETTER)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
