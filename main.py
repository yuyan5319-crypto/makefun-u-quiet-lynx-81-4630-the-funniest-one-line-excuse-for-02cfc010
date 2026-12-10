#!/usr/bin/env python3
"""Write one original one-line excuse for being late."""

import os
import re
from pathlib import Path

# Revised for punch and headroom under the 120-character gate: the cat
# is the culprit, the order is absurdly specific, and "intervention"
# lands as the final beat instead of trailing off with the departure.
EXCUSE = (
    "Sorry I'm late: my cat ordered 40 pounds of catnip on my laptop, "
    "so I had to stage an intervention before leaving."
)


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(text)}")
    # Count sentence-ending punctuation only when followed by space/end,
    # so abbreviations or domains would not be miscounted.
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if len(endings) != 1:
        raise ValueError(f"excuse must be one sentence, got {len(endings)}")


def main() -> None:
    check(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    check(written)
    if written != EXCUSE:
        raise ValueError("written excuse did not round-trip")


if __name__ == "__main__":
    main()
