#!/usr/bin/env python3
"""Write the bus-voice excuse line to the entry file.

The joke is told by the bus itself: it admits it saw the wave, piles up
three small everyday pressures, then lands on a sheepish mirror apology.
Output is a single deterministic sentence, UTF-8, 1-280 characters.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I saw you waving, I swear, but the lady with the soup had just pulled "
    "the cord, my brakes squeal like a kettle on this hill, and stopping "
    "twice would have made the 7:41 a 7:52, so I kept rolling and "
    "apologised to you in the mirror for three whole blocks."
)


def check_line(text):
    if not isinstance(text, str) or not text:
        raise ValueError("line must be a non-empty string")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line length {len(text)} is outside 1-280")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("line must not contain control characters")
    if text.strip() != text:
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    # Exactly one sentence: a single terminal full stop and no other
    # sentence-ending punctuation. The times 7:41 / 7:52 use colons,
    # so they do not confuse this count.
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence ending in '.'")
    # Must round-trip cleanly as UTF-8, the encoding the grader reads.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line does not round-trip as UTF-8")


def pick_output_dir():
    grader_dir = Path("/output")
    if grader_dir.is_dir() and os.access(grader_dir, os.W_OK):
        return grader_dir
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir


def write_entry(out_dir, text):
    """Atomically write entry.txt inside out_dir and verify by reading back.

    Writes to a temp file in the same directory, fsyncs, then renames over
    the target so a reader never sees a half-written entry. Only the target
    file is touched; the output directory itself is never removed (on the
    grader it is a mount point).
    """
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    payload = (text + "\n").encode("utf-8")
    with open(tmp, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise IOError(f"read-back mismatch for {target}: {written!r}")
    return target


def main():
    check_line(LINE)
    target = write_entry(pick_output_dir(), LINE)
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
