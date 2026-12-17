#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os
import shutil

LINE = (
    "Sorry I vanished: you only call when it rains, never dry me off, "
    "and after the wind broke two of my ribs you left me dripping in a "
    "bucket — so I moved into a taxi, where at least somebody "
    "finally asks where I'm going."
)


def output_dir() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main() -> None:
    out = output_dir()
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts it, and removing it fails.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
