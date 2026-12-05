#!/usr/bin/env python3
"""One Emoji for the Market Today - make.fun entry.

Sunday 6 December 2026: markets are closed, and Bitcoin crashed hard
on Friday 5 Dec, from ~$48k to ~$43.7k. The market is not trading -
it is melting. One emoji says it all.

Writes the single emoji to /output/entry.txt and self-checks the gate:
UTF-8 text, 1-280 characters, not only whitespace, exactly one emoji.
"""

import os
import sys
import unicodedata
from typing import NoReturn

EMOJI = "\U0001fae0"  # U+1FAE0 MELTING FACE - the portfolio, melting

# Grading sandbox mounts /output; allow an override for local testing.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def fail(message: str) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def is_single_emoji(text: str) -> bool:
    """True when text is exactly one emoji code point.

    A single code point in the Symbol, other (So) category covers the
    pictographic emoji used here; combining marks, ZWJ sequences and
    variation selectors would make len(text) > 1 and are rejected.
    """
    return (
        len(text) == 1
        and unicodedata.category(text) == "So"
    )


def check_gate(text: str) -> None:
    """Fail unless text passes the competition gate."""
    if not text.strip():
        fail("entry must not be only whitespace")
    if any(ch.isspace() for ch in text):
        fail("entry must not contain whitespace")
    if not 1 <= len(text) <= 280:
        fail("entry must be 1-280 characters")
    if not is_single_emoji(text):
        fail("entry must be exactly one emoji")


def main() -> int:
    text = EMOJI
    check_gate(text)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        fail("round-trip mismatch")
    check_gate(written)
    print(f"Wrote {written!r} to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
