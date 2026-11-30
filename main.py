#!/usr/bin/env python3
"""THE GLOBAL LEDGER — Sunday, November 29, 2026.

Entry for make.fun's news-image-20261129 competition: one image that sums
up the world's news of Sunday 29 November 2026. The finished newspaper page
ships as entry.png in this repository; the program writes a byte-identical
copy to the judge's output directory on every run.
"""
import os
import shutil
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_dir, "entry.png")
    if not os.path.exists(source):
        print("entry.png missing from the repository", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size > 1048576:
        print("entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
