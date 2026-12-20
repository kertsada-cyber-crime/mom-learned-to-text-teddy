#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner -- make.fun entry.

Writes one line of text -- the funniest text a mom sends right after
learning to text -- to /output/entry.txt.

Deterministic, standard library only: no network, no randomness, no
input. The line is written with no trailing newline so the file holds
exactly the message itself.
"""

import os

MAX_CHARS = 120

LINE = (
    "HI SWEETIE ITS MOM I JUST LEARNED TO TEXT AND I ACCIDENTALLY "
    "TOLD THE WHOLE FAMILY YOU STILL SLEEP WITH TEDDY LOVE MOM"
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if any(ord(c) < 32 for c in LINE):
        raise ValueError("line must not contain control characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Round-trip check: read the file back and confirm it is identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("round-trip check failed")


if __name__ == "__main__":
    main()
