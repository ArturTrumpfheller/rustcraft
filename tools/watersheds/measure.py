# SPDX-License-Identifier: MIT OR Apache-2.0
"""Run already-built arms serially with repeated counterbalanced orders."""

import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def measure(work, out, kinds):
    for kind in kinds:
        runs = []
        for order, versions in enumerate(((16, 17, 18), (18, 17, 16), (17, 18, 16), (16, 18, 17))):
            if kind == "stream" and order >= 2:
                break
            for version in versions:
                env = dict(os.environ)
                if kind == "traverse":
                    binary = work / f"traverse{version}"
                    args = [str(version)]
                elif kind == "core":
                    binary = work / f"core{version}/target/release/examples/stabilization_bench"
                    args = []
                    env.update(
                        RUSTCRAFT_BENCH_GENERATOR=str(version),
                        RUSTCRAFT_BENCH_BIOME_V2="1",
                        RUSTCRAFT_BENCH_SAMPLES="16",
                        RUSTCRAFT_BENCH_WARMUPS="3",
                    )
                else:
                    root = work / f"stream{version}"
                    ids = json.loads((root / "ids.json").read_text())
                    binary = root / "bench"
                    assert digest(binary) == ids["sha256"]
                    args = [
                        "slice32_streaming_measurements",
                        "--ignored",
                        "--nocapture",
                        "--test-threads=1",
                    ]
                    env.update(
                        S32_REPEATS="1",
                        S32_FRAMES="40",
                        S32_EXPECT_CORE=ids["core"],
                        S32_EXPECT_CLIENT=ids["client"],
                        S34_DISTANCE="1",
                    )
                stamp = digest(binary)
                start = time.monotonic()
                # Per-child usage from Linux wait4, including cold startup.
                with (work / "run.txt").open("wb") as log:
                    proc = subprocess.Popen([binary, *args], stdout=log, env=env)
                    _, status, usage = os.wait4(proc.pid, 0)
                    proc.returncode = os.waitstatus_to_exitcode(status)
                    assert proc.returncode == 0
                wall = time.monotonic() - start
                runs.append(
                    dict(
                        version=version,
                        order=order,
                        sha256=stamp,
                        wall_s=wall,
                        user_s=usage.ru_utime,
                        sys_s=usage.ru_stime,
                        rss_kib=usage.ru_maxrss,
                    )
                )
                raw = (work / "run.txt").read_text()
                if kind == "stream":
                    assert "1 passed" in raw and "S32_SAMPLE," in raw
                    states = [
                        line.split("S32_STATE,", 1)[1]
                        for line in raw.splitlines()
                        if "S32_STATE," in line
                    ]
                    assert len(states) == 24
                    (out / f"states-{version}-{order}.csv").write_text(
                        "scene,radius,repeat,hash,chunks,voxel_bytes,surfaces,mesh_bytes\n"
                        + "\n".join(states)
                        + "\n"
                    )
                    raw = "scene,radius,repeat,metric,index,value\n" + "".join(
                        line.split("S32_SAMPLE,", 1)[1] + "\n"
                        for line in raw.splitlines()
                        if "S32_SAMPLE," in line
                    )
                else:
                    assert len(raw.splitlines()) == (601 if kind == "traverse" else 289)
                with gzip.open(out / f"{kind}-{version}-{order}.csv.gz", "wt") as f:
                    f.write(raw)
                (out / f"{kind}.json").write_text(json.dumps(runs, indent=2) + "\n")
                print(kind, version, order, round(wall, 2), flush=True)


if __name__ == "__main__":
    measure(
        Path(sys.argv[1]).resolve(),
        Path(sys.argv[2]),
        sys.argv[3:] or ["core", "traverse", "stream"],
    )
