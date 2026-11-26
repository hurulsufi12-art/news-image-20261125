"""Sum up 25 November's world news in one image.

Copies the pre-rendered entry.png (shipped beside this file) to
<output>/entry.png. Standard library only, no image libraries, no
network, deterministic: the image is never redrawn at runtime.
"""
import os
import shutil
import sys
from pathlib import Path

ASSET_NAME = "entry.png"
MAX_BYTES = 1048576


def copy_entry(out_dir):
    """Copy the shipped asset to <out_dir>/entry.png; 0 on success."""
    src = Path(__file__).resolve().parent / ASSET_NAME
    if not src.is_file():
        return 1
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / ASSET_NAME
    shutil.copyfile(src, dst)
    if dst.stat().st_size > MAX_BYTES:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(copy_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
