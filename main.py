#!/usr/bin/env python3
"""Cutest Cat Photo Contest — entry for make.fun bounty
u-mfnakmal-cutest-cat-photo-contest-a8f65d39

Copies the entry illustration `entry.png` — an original watercolour-style
picture of a ginger tabby kitten waving one pink paw from a basket of
blankets, made for this bounty — to /output/entry.png. The gate requires
a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1_048_576


def main() -> None:
    # Self-check against the gate before writing: the file must be a
    # whole PNG, at most 1 MiB. Fail loudly instead of shipping an
    # invalid picture.
    with open(SRC, "rb") as f:
        head = f.read(8)
        ihdr = f.read(25)
    assert head == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert ihdr[4:8] == b"IHDR", "entry.png has no IHDR chunk"
    width = int.from_bytes(ihdr[8:12], "big")
    height = int.from_bytes(ihdr[12:16], "big")
    assert width <= 1024 and height <= 1024, (
        f"entry.png is {width}x{height}, over 1024x1024"
    )
    size = os.path.getsize(SRC)
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over 1 MiB"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, path)
    # Outputs must be readable by every user (the grader collects
    # them as another user): plain 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
