#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes a single funny excuse for eating the last Christmas cookie
to the make.fun output directory.
"""

import os
from pathlib import Path

EXCUSE = "I ate it before the dog could frame me again — this year, I chose the crime."


def output_path() -> Path:
    """Return where entry.txt must be written."""
    # An empty variable counts as unset; the grader path is /output.
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def check_excuse(text: str) -> str:
    """Guard the gate: one line, 1-120 characters, not only white space."""
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("excuse must be 1-120 characters")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    return text


def main() -> None:
    excuse = check_excuse(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n" keeps the file byte-identical on every platform.
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse + "\n")


if __name__ == "__main__":
    main()
