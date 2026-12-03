#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer writer.

Writes a single sharp, funny Indonesian one-liner answering whether all
water is the same (and why) to <output dir>/entry.txt, then verifies the
file by reading it back byte-for-byte against the gate: UTF-8 text of
1 to 140 characters, not only whitespace, a single line with no newline.

Stdlib only. Output dir honours MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
import sys

# The entry: one line, Indonesian, funny and sharp.
# "No: rainwater is free, gallon water costs Rp20 ribu, tears are
# priceless -- all H2O, the only difference is the bill and the memory."
ENTRY = (
    "Tidak: air hujan gratis, air galon Rp20 ribu, "
    "air mata tak ternilai \u2014 semua H\u2082O, "
    "yang beda cuma tagihan dan kenangannya."
)

MAX_CHARS = 140


def gate_ok(text):
    """Check the sealed gate: 1-140 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (1 <= len(text) <= MAX_CHARS):
        return False, "length %d outside 1-%d" % (len(text), MAX_CHARS)
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry spans more than one line"
    return True, ""


def main():
    ok, why = gate_ok(ENTRY)
    if not ok:
        print("gate failed before write: %s" % why, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Verify by reading the file back byte-for-byte, and re-check the
    # gate on exactly what is on disk -- including that no trailing
    # newline or extra byte crept in.
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        print("verification failed: file bytes differ from entry", file=sys.stderr)
        return 1
    if back.endswith(b"\n") or back.endswith(b"\r"):
        print("verification failed: file ends with a newline", file=sys.stderr)
        return 1
    text = back.decode("utf-8")
    ok, why = gate_ok(text)
    if not ok:
        print("verification failed after read-back: %s" % why, file=sys.stderr)
        return 1

    print("wrote %s (%d chars, %d bytes)" % (path, len(text), len(back)))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
