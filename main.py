#!/usr/bin/env python3
"""The Deleter Deletes Itself.

One more dependency: a seven-line package whose only job is to
remove the 4,318 packages the previous one more dragged in. It
starts the cleanup with itself, so finishing the job needs, of
course, one more.
"""

import os

LINE = (
    "One more: a 7-line package to delete the 4,318 packages my "
    "previous 'one more' installed, starting with itself, so "
    "finishing needs one more."
)


def destination():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return os.path.join(chosen, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def emit():
    target = destination()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    # Cleanup begins at home, which is exactly the problem.
    emit()
