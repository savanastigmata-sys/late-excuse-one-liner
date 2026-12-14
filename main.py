"""Late-excuse one-liner entry.

Writes the excuse text to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output) for the make.fun grader.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Revised for tightness: one accusation, one pivot, twist in the last
# five words. Courtroom dignity, spent on a single banana.
EXCUSE = (
    "Sorry I'm late, the self-checkout accused me of stealing a banana, "
    "so I pleaded my case to a machine with no authority."
)

# Sealed-scorer gate: UTF-8 text of 1 to 160 characters, one sentence.
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse length {len(text)} outside 1..160")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be a single sentence")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    # Tightness budget from the judge brief: the funny beat lands once,
    # in a single clause. Two commas max keeps one pivot, no stacking.
    if text.count(",") > 2:
        raise ValueError("excuse stacks clauses; keep a single pivot")
    if len(text.split()) > 24:
        raise ValueError("excuse must read in one breath")
    return text


def render():
    """Return the exact entry.txt payload as bytes (deterministic)."""
    return (validate(EXCUSE) + "\n").encode("utf-8")


def resolve_output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; local runs fall back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = render()
    with open(path, "wb") as fh:
        fh.write(payload)
    return path


def main():
    write_entry(resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
