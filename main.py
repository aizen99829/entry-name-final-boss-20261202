#!/usr/bin/env python3
"""Name the Final Boss — entry for make.fun bounty
u-shino-name-the-final-boss-bba81f6d.

Prints a single original final-boss name and nothing else.
Deterministic: the same name on every run.
"""

import os
import sys

# The name itself — invented for this bounty, not borrowed from any
# existing game. Four words, easy to pronounce, dark and regal:
# "Malachar" sounds like a fallen king's name, and "the Hollow King"
# tells the player at once that the final fight is against a ruler
# whose crown outlived his soul. Short enough to remember, heavy
# enough to say out loud before the last battle.
BOSS_NAME = "Malachar the Hollow King"


def write_entry_file(name):
    """Best-effort: mirror the name into entry.txt under the output dir.

    The output dir is MAKEFUN_OUTPUT_DIR when set, otherwise /output.
    Any failure (missing dir, unwritable) is silently ignored so the
    program still exits 0 with the name already printed.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(name + "\n")
    except OSError:
        pass


def main():
    # Print first, flush, and only then touch the filesystem — stdout
    # must contain exactly one line, the boss name, and nothing else.
    # No file is ever written into the current working directory.
    print(BOSS_NAME, flush=True)
    write_entry_file(BOSS_NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
