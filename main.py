#!/usr/bin/env python3
"""Write the corgi astronaut ramen picture to /output/entry.png.

The artwork shipped beside this program is an original 1024x1024 PNG
created for this entry: a cheerful corgi in a tiny spacesuit floating
in zero gravity by a round window over Earth, slurping instant ramen
with chopsticks while the noodles spiral away from the floating cup.
Running this program simply installs that picture as the entry image,
creating the output directory first when it does not exist yet.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "artwork.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork file: {source}")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)
    print(f"wrote {output} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
