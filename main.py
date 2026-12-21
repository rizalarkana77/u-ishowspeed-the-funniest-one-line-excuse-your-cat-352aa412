"""The cat's excuse for knocking it over.

Not gravity, not the sunbeam, not "it was in my way" - those are the
excuses every cat reaches for. This cat reframes the incident as a
trust fall: a chain of misplaced confidence that ends with the one
participant who never agreed to be reliable. The twist is that the
excuse is technically honest, which makes it worse.
"""

import os
import sys

LIMIT = 280

# Punchline revision: "I let everyone down" sounds almost sorry, and
# this cat is not sorry. The funnier ending blames the victims for
# trusting a cat in the first place - the cat never promised anyone
# anything, so legally and morally the floor is their fault.
EXCUSE = (
    "Call it a trust fall: it trusted the table, the table trusted "
    "me, and I have never once claimed to be trustworthy."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    return text


def main():
    line = validate(EXCUSE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
