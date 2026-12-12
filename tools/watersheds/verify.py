# SPDX-License-Identifier: MIT OR Apache-2.0
"""Integrity checks for the recorded three-way evidence, run from the project root."""

import csv
import json
from pathlib import Path
import re
import sys

from PIL import Image

from report import ARMS, OUT, RAW, series


def gallery():
    rows = []
    for filename in ["views.csv", "survey-views.csv"]:
        rows.extend(csv.DictReader((RAW / filename).open()))
    log = (RAW / "cameras.txt").read_text().splitlines()
    assert len(rows) == len(set(row["name"] for row in rows)) == 17
    for v in ARMS:
        lines = [line for line in log if f"generator={v} " in line]
        cameras = [line for line in lines if line.startswith("CAVE_CAMERA")]
        settings = [line for line in lines if line.startswith("TERRAIN_SCENE")]
        for row, cam, scene in zip(rows, cameras, settings, strict=True):
            assert f"seed={row['seed']} " in cam and f"radius={row['radius']} " in scene
            eye, direction = re.findall(r"Vec3\((.*?)\)", cam)
            assert list(map(float, eye.split(","))) == [float(row[k]) for k in ("x", "y", "z")]
            assert list(map(float, direction.split(","))) == [
                float(row[k]) for k in ("dx", "dy", "dz")
            ]
            name = row["name"] + "-" + str(v) + ".png"
            assert name in (OUT / "comparison.md").read_text()
            with Image.open(OUT / "captures" / name) as image:
                assert image.size == (1280, 720)
                image.verify()
    print("51 matched camera and PNG checks passed")


def paths():
    for path in OUT.glob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if not link.startswith("https://"):
                assert (OUT / link.split("#")[0]).exists(), link


def samples():
    for kind in ("core", "traverse"):
        expected = None
        for v in ARMS:
            records = list(series(kind, v))
            assert len(records) == 4 * (288 if kind == "core" else 600)
            fields = (
                ("scene", "seed", "chunk_x", "chunk_z", "sample")
                if kind == "core"
                else ("scene", "seed", "cx", "cz", "pass", "sequence")
            )
            keys = [(order, *(row[k] for k in fields)) for order, row in records]
            assert expected is None or keys == expected
            expected = keys
            if kind == "core":
                for metric in ("block_crc", "geometry_crc", "light_crc"):
                    hashes = {}
                    for _, row in records:
                        name = row["scene"]
                        assert hashes.setdefault(name, row[metric]) == row[metric], (
                            v,
                            name,
                            metric,
                        )
    for v in ARMS:
        states = [
            list(csv.DictReader((RAW / f"states-{v}-{order}.csv").open())) for order in range(2)
        ]
        assert len(states[0]) == 24 and states[0] == states[1], v
        assert all(
            float(row["value"]) == 0 for _, row in series("stream", v) if row["metric"] == "failed"
        )
        assert len(list(csv.DictReader((RAW / f"ecology-{v}.csv").open()))) == 600
        for mode, hashes in json.loads((RAW / f"volumes-{v}.json").read_text()).items():
            assert len(hashes) == 36, mode
    print("Matched core and traversal schedules, stable CRCs and final stream states passed")


if __name__ == "__main__":
    gallery()
    if "--gallery" not in sys.argv:
        samples()
        paths()
