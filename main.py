"""A Cat Secretly Running a Christmas Bakery — make.fun picture entry.

Writes the bundled picture (entry.jpg, 819x1024 JPEG) to /output/entry.png.
The gate accepts a whole PNG or JPEG up to 1 MiB and 1024x1024 pixels.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
