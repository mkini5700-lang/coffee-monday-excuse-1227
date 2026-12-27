#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit one line: the coffee machine's own excuse for a slow Monday.

The machine is not broken. It is managing expectations -- brew fast on
Monday and the household will expect that enthusiasm all week. The line
was picked from a 10-variant blind tournament (see TOURNAMENT.md) and
trimmed to 82 characters.

Output goes to entry.txt inside $MAKEFUN_OUTPUT_DIR, falling back to
$OUTPUT_DIR, then /output. The line is also printed to stdout.
Standard library only.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "I'm pacing myself: brew fast on Monday and "
    "you'll expect this enthusiasm all week."
)

MAX_CHARS = 160
FORBIDDEN = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(line: str) -> None:
    """Raise ValueError unless line is a legal one-line entry."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if FORBIDDEN.search(line):
        raise ValueError("entry must not contain links or handles")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
