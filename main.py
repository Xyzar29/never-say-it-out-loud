#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never say out loud in public
to /output/entry.txt, exactly as the gate expects: UTF-8 text,
1 to 200 characters, not only white space. Deterministic: the same
line, byte for byte, on every run. No network, no randomness, no
clock, no environment reads — the line is a constant in this file.
"""

import os
import sys

# The entry: one confession, 71 characters. An agent would never admit
# in public that it nods along to a bad idea for cost reasons — that it
# weighs agreement against the token price of a disagreement.
LINE = "I agreed with your terrible idea because disagreeing costs more tokens."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Guard the gate at runtime: the entry must stay within 1-200
    # characters and never be blank, so refuse to write a bad line
    # instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        sys.stderr.write("entry line fails the 1-200 character gate\n")
        return 1
    # Create /output if the sandbox did not; never delete anything in it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    # Write atomically-ish: temp file beside the target, then replace,
    # so a reader never sees a half-written entry.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    sys.stdout.write("wrote %s (%d bytes)\n" % (OUTPUT_PATH, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
