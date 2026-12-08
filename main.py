#!/usr/bin/env python3
"""Write the compact AI Shorts formula entry."""

import os
import sys
from pathlib import Path

ENTRY = (
    "HOOK 0–2s (mid-action, no intro): 'You're [pain] wrong—watch this.' "
    "CAPTIONS: 1–3 huge words, pop+color the stressed word, synced to voice. "
    "BEATS: 3s proof, 7s 'but…' twist, 12s demo, 18s payoff; re-hook every 4s "
    "with open question; no pauses. END: final line echoes hook → loop."
)
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for section in ("HOOK", "CAPTIONS:", "BEATS:", "END:"):
        if section not in text:
            raise ValueError(f"entry is missing the {section} section")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output")
    if default.is_dir():
        return default / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def write_verified(path: Path, payload: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != payload:
        raise OSError(f"read-back verification failed for {path}")


def main() -> int:
    validate(ENTRY)
    payload = ENTRY + "\n"
    beside = Path(__file__).resolve().parent / "entry.txt"
    target = output_path()
    try:
        write_verified(target, payload)
    except OSError:
        if target.resolve() == beside:
            raise
        # Fall back to the copy beside main.py if the output dir is unusable.
        write_verified(beside, payload)
    else:
        if beside != target.resolve():
            write_verified(beside, payload)
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
