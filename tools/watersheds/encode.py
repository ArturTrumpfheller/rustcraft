# SPDX-License-Identifier: MIT OR Apache-2.0
"""Encode the gallery's unmodified RGB readbacks as lossless PNG."""

from pathlib import Path
import csv
import sys

from PIL import Image


def encode(work, out):
    views = list(csv.DictReader((out / "raw/views.csv").open()))
    views.extend(csv.DictReader((out / "raw/survey-views.csv").open()))
    (out / "captures").mkdir(exist_ok=True)
    with (out / "raw/cameras.txt").open("w") as log:
        for version in (16, 17, 18):
            lines = (work / f"cap{version}.log").read_text().splitlines()
            lines.extend((work / f"extra{version}.log").read_text().splitlines())
            for key in ("CAVE_CAMERA", "TERRAIN_SCENE", "BIOME_SCENE"):
                assert sum(line.startswith(key) for line in lines) == len(views)
            for line in lines:
                if line.startswith(
                    ("CAVE_CAMERA", "TERRAIN_SCENE", "BIOME_SCENE", "DIAGNOSTIC_LIGHT")
                ):
                    print(line, file=log)
            for row in views:
                name = f"{row['name']}-{version}"
                with Image.open(work / f"ppm/{name}.ppm") as rgb:
                    assert rgb.size == (1280, 720) and rgb.mode == "RGB"
                    assert rgb.getcolors(64) is None, name
                    rgb.save(out / f"captures/{name}.png")


if __name__ == "__main__":
    encode(Path(sys.argv[1]), Path("docs/performance/slice43-alternative"))
