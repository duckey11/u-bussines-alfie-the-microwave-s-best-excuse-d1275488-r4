#!/usr/bin/env python3
"""The Microwave's Best Excuse - make.fun entry (round 4).

Writes one single-line excuse to <out_dir>/entry.txt.
out_dir: first CLI argument, else $OUTPUT_DIR, else /output.
"""

import os
import sys

ENTRY = (
    "After years of body-slammed doors, staring contests through my window, "
    "and not one thank-you, I am on strike: the plate still spins because "
    "the contract says so, but the heat stays off until somebody says "
    "thank you."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
