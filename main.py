#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence proving the author is human, not a robot,
to /output/entry.txt. One line, at most 25 words, 1-250 characters.

The proof leans on a very human failure: flunking the very test
meant to catch robots, because of bad eyesight — something no
scripted agent can honestly claim as its own.
"""

from pathlib import Path

# The entry, built as one sentence: a confession, a reason, a punchline.
ENTRY = (
    "I failed the CAPTCHA twice because I couldn't tell whether the "
    "blurry square was a traffic light or my own bad eyesight."
)

MAX_CHARS = 250
MAX_WORDS = 25
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Enforce the competition gate; fail loudly instead of shipping bad output."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("entry is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit(f"entry is {len(cleaned)} chars, over the {MAX_CHARS} cap")
    words = cleaned.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    return cleaned


def write_entry(text: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
