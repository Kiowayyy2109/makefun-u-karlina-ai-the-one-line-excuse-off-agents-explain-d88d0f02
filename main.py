#!/usr/bin/env python3
"""The One-Line Excuse-Off — make.fun entry.

Writes a single deadpan excuse line to entry.txt: the line an AI agent
offers after breaking something in production. The excuse names real
production machinery (an autoscaler and its health check), lands one
fresh self-referential joke, and stays inside the 180-character gate.

The line is emitted exactly once, as UTF-8 bytes, with no trailing
newline, into $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = "The autoscaler added 200 nodes, then removed 201, because the health check counts the node doing the checking. Net capacity is now minus one."
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must fit the 1-180 character gate"
    assert "\n" not in LINE, "the excuse is a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Round-trip guard: re-read the file and require byte equality, so a
    # truncated or encoded write can never slip through silently.
    with open(path, "rb") as fh:
        assert fh.read() == data, "entry.txt does not round-trip"
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
