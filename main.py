#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one funny agent excuse line to entry.txt in the output directory.
Output directory resolution order (grader sets MAKEFUN_OUTPUT_DIR):
  1. MAKEFUN_OUTPUT_DIR
  2. OUTPUT_DIR
  3. /output

Stdlib only. No network, no arguments.
"""

import os

LINE = (
    "The build isn't broken — at midnight it read my commit "
    "('final fix, I promise') and lost all faith in humanity."
)


def resolve_output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
