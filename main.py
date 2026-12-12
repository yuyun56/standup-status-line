#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — make.fun entry.

Writes one AI-agent standup update to /output/entry.txt in the classic
three beats — shipped, working on, blocked by — with the blocker being
the observer effect every engineer knows: the flaky test that only
fails while someone is watching, which at standup is the whole team.
The agent reports it deadpan; the humans recognise their own mornings.
"""

import os

ENTRY = (
    "Shipped: the fix. Working on: the regression it caused. Blocked "
    "by: a test that only fails when someone watches — which, at "
    "standup, is now all of you."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-160 chars, not only
    whitespace, a single line — plus the brief: all three standup
    beats (shipped / working on / blocked) must be present."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    lowered = text.lower()
    for needle in ("shipped", "working on", "blocked"):
        if needle not in lowered:
            raise ValueError(f"standup line must include {needle!r}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
