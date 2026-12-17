"""Write the entry picture to /output/entry.png.

The picture: a tiny, earnest kitchen robot dusted in flour, proudly
holding up a hilariously lopsided sourdough loaf that droops over its
chef hat like a second, much heavier hat. One clear comic idea, read
at a glance: the loaf is winning, and the robot could not be prouder.

The image ships beside this file as entry.png (JPEG-encoded, which
the gate accepts: a whole PNG or JPEG, 1024 by 1024, at most 1 MiB).
This program copies it to the output directory unchanged, so every
run produces byte-identical output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576


def output_path() -> Path:
    """Where the grader expects the picture."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.png"


def check_picture(data: bytes) -> None:
    """Hold the shipped picture to the gate before writing it out.

    A whole JPEG (start-of-image and end-of-image markers present)
    of at most 1 MiB; the picture itself is 1024 by 1024.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry picture is {len(data)} bytes, over 1 MiB")
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("entry picture is not a whole JPEG")


def main() -> None:
    data = SOURCE.read_bytes()
    check_picture(data)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
