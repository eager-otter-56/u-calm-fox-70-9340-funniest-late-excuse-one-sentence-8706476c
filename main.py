#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — entry writer.

Writes the single-sentence meeting-late excuse (125 chars) to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output). The excuse escalates a mundane
morning object into an absurd cause: the narrator's coffee mug sprouted
legs, chased pigeons, and only surrendered on a promised promotion.
"""

import os

ENTRY = "Sorry I'm late \u2014 my coffee mug sprouted legs, chased a flock of pigeons, and only surrendered when I promised it a promotion."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "readback mismatch"
    assert 1 <= len(written) <= 199, "gate: 1-199 chars, got %d" % len(written)
    assert written.strip() == written, "gate: no leading/trailing whitespace"
    assert "\n" not in written, "gate: single line"
    assert written.count(".") == 1 and written.endswith("."), "gate: one sentence"


if __name__ == "__main__":
    main()
