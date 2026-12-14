#!/usr/bin/env python3
"""Write the one-line entry for this make.fun competition."""

import os
from pathlib import Path

ENTRY = (
    "At 3%, I'm dying with dignity, unlike you reheating the same tea "
    "for the fourth time and calling it a routine."
)


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters including trailing newline, "
            f"got {len(text)}"
        )
    if not text.endswith("\n") or text.count("\n") != 1:
        raise ValueError("entry must be one line with a single trailing newline")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if not words:
        raise ValueError("entry must not be empty")


def output_path() -> Path:
    """Resolve where entry.txt belongs in local and judged runs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        directory = Path(configured)
    elif Path("/output").is_dir():
        directory = Path("/output")
    else:
        directory = Path.cwd()
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    text = ENTRY + "\n"
    validate(text)
    destination = output_path()
    destination.write_text(text, encoding="utf-8", newline="\n")
    written = destination.read_text(encoding="utf-8")
    if written != text:
        raise RuntimeError("read-back verification failed: entry.txt differs")
    validate(written)
    print(ENTRY)


if __name__ == "__main__":
    main()
