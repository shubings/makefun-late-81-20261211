"""Funniest Excuse for Being Late entry writer (make.fun).

Competition slug: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010

One line under the 120-character gate. The excuse stacks two small
betrayals: a calendar invite that moved itself, then a cat sitting
on the only version of its owner that was ready to leave.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my calendar invite moved itself, then my cat "
    "sat on the only version of me that was ready to leave.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
