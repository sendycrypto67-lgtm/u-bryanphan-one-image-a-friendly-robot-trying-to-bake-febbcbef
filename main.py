"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture (a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf) to entry.png in the
output directory. The picture is a 1024x1024 JPEG stored beside this
program as entry.jpg; the gate accepts a whole PNG or JPEG there.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
