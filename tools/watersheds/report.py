# SPDX-License-Identifier: MIT OR Apache-2.0
"""Regenerate summaries from retained raw CSV, JSON and JSONL files."""

from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path
from statistics import median

OUT = Path("docs/performance/slice43-alternative")
RAW = OUT / "raw"
ARMS = (16, 17, 18)


def emit(path, header, rows):
    with (OUT / path).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def series(kind, version):
    for path in sorted(RAW.glob(f"{kind}-{version}-*.csv.gz")):
        with gzip.open(path, "rt") as f:
            for row in csv.DictReader(f):
                yield path.name.split("-")[2][0], row


def distribution(values):
    v = sorted(values)
    return [len(v)] + [round(v[(len(v) - 1) * q // 100], 3) for q in (50, 95, 99, 100)]


def perf(kind):
    groups = defaultdict(list)
    for version in ARMS:
        for order, r in series(kind, version):
            if kind == "stream":
                fields = {r["metric"]: r["value"]}
                radius = r["radius"]
            elif kind == "core":
                fields = {
                    k: v
                    for k, v in r.items()
                    if k.endswith("_us")
                    or k
                    in (
                        "vertices_sampled",
                        "raw_peak_heap",
                        "peak_heap",
                        "raw_allocation_calls",
                        "raw_requested_bytes",
                        "vertices",
                        "mesh_bytes",
                    )
                }
                radius = "-"
            else:
                fields = {"first_us" if r["sequence"] == "0" else "next_us": r["elapsed_us"]}
                radius = "-"
            for scene in (r["scene"], "all"):
                for run in (order, "all"):
                    for k, v in fields.items():
                        groups[(version, run, scene, radius, k)].append(float(v))
                        if kind == "stream":
                            groups[(version, run, scene, "all", k)].append(float(v))
    emit(
        kind + ".csv",
        "generator order scene radius metric n p50 p95 p99 max",
        [
            list(key) + distribution(samples)
            for key, samples in sorted(groups.items())
            if key[1] == "all" or key[2] == "all"
        ],
    )
    runs = json.loads((RAW / f"{kind}.json").read_text())
    for version in ARMS:
        selected = [r for r in runs if r["version"] == version]
        assert len(selected) == (2 if kind == "stream" else 4)
        cpu = sum(r["user_s"] + r["sys_s"] for r in selected)
        wall = sum(r["wall_s"] for r in selected)
        rss = max(r["rss_kib"] for r in selected)
        print(
            kind,
            version,
            "CPU seconds",
            round(cpu, 2),
            "wall seconds",
            round(wall, 2),
            "RSS MiB",
            round(rss / 1024, 2),
        )
    if kind == "stream":
        for v in ARMS:

            def total(key):
                return sum(groups[v, "all", "all", "all", key])

            print(
                v,
                "worker CPU / wall",
                round(100 * total("worker_cpu_us") / total("worker_wall_us"), 2),
                "hits",
                total("cache_hits"),
                "misses",
                total("cache_misses"),
            )
    if kind == "core":
        for v in ARMS:
            samples = groups[v, "all", "all", "-", "raw_us"]
            print(v, "chunks/s", round(len(samples) * 16e6 / sum(samples), 2))


def terrain():
    rows = list(csv.DictReader((RAW / "geography.csv").open()))
    results = []
    for version in ARMS:
        for name in ["development", "held", "distant", "all"]:

            def include(r):
                if r["version"] != str(version):
                    return False
                held = r["seed"] in ("4137059", "861019")
                if name == "all":
                    return True
                if name == "distant":
                    return r["n"] == "128"
                return r["n"] == "512" and held == (name == "held")

            region = [r for r in rows if include(r)]

            def total(key):
                return sum(int(r[key]) for r in region)

            results.append(
                [version, name, total("land")]
                + [round(100 * total(k) / total("land"), 3) for k in ("gentle", "rugged", "high")]
                + [total("valleys"), total("narrow")]
                + [
                    median(float(r[k]) for r in region if r[k])
                    for k in (
                        "y50",
                        "y95",
                        "y99",
                        "slope99",
                        "depth50",
                        "width50",
                        "largest_plain_m2",
                        "largest_high_m2",
                    )
                ]
                + [total("wet")]
                + [total("b" + str(i)) for i in range(15)]
            )
    emit(
        "terrain.csv",
        "generator group land gentle_pct rugged_pct high_pct valleys narrow y50 y95 y99 slope99 depth50 width50 plain_m2 high_m2 wet "
        + " ".join(f"b{i}" for i in range(15)),
        results,
    )


def caves():
    results = []
    for version in ARMS:
        rows = list(map(json.loads, (RAW / f"caves-{version}.jsonl").read_text().splitlines()))
        assert len(rows) == 36
        for label, group in [
            ("previous", rows[:16]),
            ("new", rows[16:20]),
            ("primary", rows[20:]),
            ("all", rows),
        ]:
            mouths = [
                m for r in group for m in r["mouths"] if m["two_block"] or m["penetration"] >= 3
            ]
            results.append(
                [version, label, len(group), len(mouths)]
                + [sum(m[k] for m in mouths) for k in ("visible", "deep", "navigable")]
                + [sum(r[k] for r in group) for k in ("deep_cavity_cells", "deep_geology_cells")]
            )
    emit(
        "caves.csv",
        "generator group windows qualifying visible deep navigable deep_air deep_geology",
        results,
    )


def frames():
    times = [
        json.loads(line.removeprefix("INTERVALS Local(").removesuffix(")"))
        for line in (RAW / "frames.txt").read_text().splitlines()
        if line.startswith("INTERVALS ")
    ]
    assert len(times) == 6
    results = []
    for i, version in enumerate(ARMS):
        first, second = times[i], times[5 - i]
        for order, intervals in [("0", first), ("1", second), ("all", first + second)]:
            assert len(intervals) >= 90 and all(v > 0 for v in intervals)
            results.append(
                [
                    version,
                    order,
                    *distribution(intervals),
                    round(1000 * len(intervals) / sum(intervals), 2),
                ]
            )
    emit("frames.csv", "generator order n p50_ms p95_ms p99_ms max_ms fps", results)


def verify_caves(reference):
    # Compare identical archived outputs at all 32 overlapping sites.
    for version, suffix in [(16, "-baseline"), (17, "")]:
        with gzip.open(reference / f"exposure-v{version}{suffix}.jsonl.gz", "rt") as f:
            archive = {r["id"]: r for r in map(json.loads, f)}
        rows = list(map(json.loads, (RAW / f"caves-{version}.jsonl").read_text().splitlines()))
        common = [r for r in rows if r["id"] in archive]
        assert len(common) == 32
        for row in common:
            for field in (
                "sha256",
                "entrance_openings",
                "visible_entrance_openings",
                "navigable_entrance_openings",
                "deep_cavity_cells",
                "deep_geology_cells",
            ):
                assert row[field] == archive[row["id"]][field], (row["id"], field)
        print(version, "archive matches", len(common))


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        verify_caves(Path(sys.argv[1]))
    frames()
    terrain()
    caves()
    for kind in ("core", "traverse", "stream"):
        perf(kind)
