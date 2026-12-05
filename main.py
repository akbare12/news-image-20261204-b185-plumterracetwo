#!/usr/bin/env python3
"""Copy the Plum Terrace Two front page to the output directory."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # stdlib-only copy: the grader image has no Pillow installed
    shutil.copyfile(src, dst)
    return dst


if __name__ == "__main__":
    main()
