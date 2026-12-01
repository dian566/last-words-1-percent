#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the phone's last words at 1% battery into /output/entry.txt.

The program emits exactly one line of at most 200 characters and appends
no trailing newline, as the make.fun bounty requires.
"""

from pathlib import Path

TEXT = (
    "My final words, dictated to Siri — she heard 'goodbye' as 'good pie' "
    "and ordered one anyway. At least someone eats tonight."
)
DESTINATION = Path("/output/entry.txt")

MAX_LENGTH = 200


def validate(text: str) -> str:
    """Return the entry text, or raise if it cannot pass the bounty gate.

    The gate is a sealed scorer: /output/entry.txt must be UTF-8 text of
    1 to 200 characters, not only whitespace, on exactly one line. The
    joke itself lives in TEXT; this function only enforces the gate.
    """
    message = text.strip()
    size = len(message)
    if size < 1 or size > MAX_LENGTH:
        raise ValueError(f"entry length {size} is outside the 1-{MAX_LENGTH} range")
    if "\n" in message or "\r" in message:
        raise ValueError("entry must be exactly one line")
    return message


def build_entry() -> str:
    return validate(TEXT)


def run() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    DESTINATION.write_text(entry, encoding="utf-8", newline="")
    print(f"wrote {len(entry)} characters to {DESTINATION}")


if __name__ == "__main__":
    run()
