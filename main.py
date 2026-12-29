"""One-line recipe for the perfect grilled cheese.

Writes one line to /output/entry.txt: sourdough buttered
outside, mayonnaise inside, two cheeses plus mustard,
cooked low and slow, then rested before the pull.
"""
import os

ENTRY = (
    "Butter sourdough outside, mayo inside; layer sharp "
    "cheddar, Gruyere and a whisper of mustard, press low "
    "and slow 3 minutes a side, then rest 60 seconds so "
    "the cheese sets before the pull."
)
MAX_CHARS = 200  # bounty gate: one line, at most 200 characters
MIN_CHARS = 1


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
