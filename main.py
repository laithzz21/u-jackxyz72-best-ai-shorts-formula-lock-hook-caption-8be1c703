#!/usr/bin/env python3
import os
import sys
from pathlib import Path

ENTRY = (
    "HOOK 0–2s (mid-action, no intro): 'You're [pain] wrong—watch this.' "
    "CAPTIONS: 1–3 huge words, pop+color the stressed word, synced to voice. "
    "BEATS: 3s proof, 7s 'but…' twist, 12s demo, 18s payoff; re-hook every 4s "
    "with open question; no pauses. END: final line echoes hook → loop."
)
MAX_CHARS = 280

def output_path():
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"

def validate(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} chars; max is {MAX_CHARS}")

def main():
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    expected = ENTRY + "\n"
    target.write_text(expected, encoding="utf-8")
    if target.read_bytes() != expected.encode("utf-8"):
        raise RuntimeError("written entry did not verify byte-for-byte")
    print(ENTRY)
    return 0

if __name__ == "__main__":
    sys.exit(main())
