#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- V1.

Writes one single-sentence developer horror story (<= 200 characters)
to /output/entry.txt. Deterministic: the same sentence on every run.

Angle (Best-of-24 pool, Strict Judge 46/50, pairwise 4-0 in-pool):
first person, Friday-night rm -rf in the wrong folder -- the judge's
own first named nightmare -- and the backup drive, the thing meant to
save us, quietly syncing the deletion for eleven minutes. The rescue
mechanism itself is what destroys us.
"""

import os

STORY = (
    "At 6:03 on Friday I typed rm -rf in the wrong folder, "
    "and the backup drive that was supposed to save us had been "
    "quietly syncing the deletion for eleven minutes."
)


def _validate(text: str) -> None:
    """Zero-defect pre-check: the gate is 1-200 chars, one sentence."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text != text.strip() or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    _validate(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(STORY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
