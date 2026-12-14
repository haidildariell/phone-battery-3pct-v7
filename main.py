"""Deliver the encore line: filmed all night, dead before the ride home."""

import os
from pathlib import Path

ENTRY = (
    "You film the encore at 96% brightness for eleven minutes, "
    "then ask me to find the Uber; I die as your confetti cannon."
)


def deliver(payload):
    """Primary sink first; a local copy is only ever a courtesy."""
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        destination = target_dir / "entry.txt"
        destination.write_text(payload, encoding="utf-8")
        destination.chmod(0o644)
    except OSError:
        pass
    try:
        beside = Path(__file__).resolve().parent / "entry.txt"
        beside.write_text(payload, encoding="utf-8")
    except OSError:
        pass


def run():
    deliver(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    run()
