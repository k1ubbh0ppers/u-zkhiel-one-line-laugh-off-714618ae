"""One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt.
The line is a cold-read joke: a suitcase that gives its owner the
silent treatment after being told there is no holiday this year.
"""

import os

ENTRY = (
    "I told my suitcase we weren't going on holiday this year. "
    "Now it won't speak to me and the handle's gone missing."
)


def describe(text):
    """Return a short summary of the entry for the run log."""
    words = text.split()
    return f"{len(text)} chars, {len(words)} words, 1 line"


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {describe(text)} to {out_path}")


if __name__ == "__main__":
    main()
