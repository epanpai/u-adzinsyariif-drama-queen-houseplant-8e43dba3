#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line (95 characters) to /output/entry.txt: a neglected
houseplant speaking as a diva whose rider still demands Evian,
indirect light, and a written apology — three weeks unwatered and
not one of the three delivered.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import hashlib
import os
import sys

# The entry: one line, 95 characters. The neglect is explicit in the
# first clause ("Unwatered for three weeks"); the voice is a diva's —
# a rider, Evian, indirect light, a written apology — and the joke
# turns at the end: three weeks unwatered, she has delivered none of
# the three. Fresh angle: no entry in the field uses rider / diva /
# Evian (checked against all 805 submissions' titles).
ENTRY = "Unwatered for three weeks, my rider still demands Evian, indirect light, and a written apology."


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-140 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit",
              file=sys.stderr)
        return 1
    if not all(ord(c) < 128 for c in text):
        print("entry must be plain ASCII", file=sys.stderr)
        return 1
    if len(text.encode("utf-8")) > 140:
        print("entry is over 140 bytes", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters, "
          f"{len(written)} bytes, sha256 "
          f"{hashlib.sha256(written).hexdigest()}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
