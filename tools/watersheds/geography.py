# SPDX-License-Identifier: MIT OR Apache-2.0
"""All grids use step 16, including held-out locations. See survey.rs."""

import csv
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

SEEDS = (0, 42, 2026, 2**64 - 1, 4137059, 861019)
WINDOWS = [(-4096, -4096, 512), (-24000, 20000, 128), (28000, -30000, 128)]


def metrics(data):
    h, step, biome, bed = data.astype(int).transpose(2, 0, 1)
    h -= 64
    bed -= 64
    valid = h > 2
    valid[:16] = valid[-16:] = False
    valid[:, :16] = valid[:, -16:] = False

    def relief(size):
        return ndi.maximum_filter(h, size) - ndi.minimum_filter(h, size)

    gentle = (relief(9) <= 12) & (relief(17) <= 24) & valid
    rugged = ((relief(9) >= 40) | ((relief(17) >= 64) & (relief(5) >= 20))) & valid

    def largest(mask):
        components = np.bincount(ndi.label(mask)[0].ravel())[1:]
        return int(components.max(initial=0)) * 256

    # As in PR 59, include sea beds and ties, scan both axes every fourth row.
    minima = []
    for grid in (h, h.T):
        rows = np.lib.stride_tricks.sliding_window_view(grid[::4], 17, axis=1)
        mid = rows[..., 8]
        dep = np.minimum(rows[..., :8].max(-1), rows[..., 9:].max(-1)) - mid
        for i, j in zip(*np.where((dep >= 12) & (mid <= rows[..., 7]) & (mid <= rows[..., 9]))):
            threshold = mid[i, j] + dep[i, j] / 2
            left = np.argmax(rows[i, j, 7::-1] >= threshold)
            right = np.argmax(rows[i, j, 9:] >= threshold)
            minima.append([dep[i, j], 16 * (left + right + 2)])
    depth, width = np.array(minima).reshape(-1, 2).T
    row = dict(
        land=valid.sum(),
        gentle=gentle.sum(),
        rugged=rugged.sum(),
        largest_plain_m2=largest(gentle),
        largest_high_m2=largest((h >= 62) & valid),
        high=((h >= 62) & valid).sum(),
        valleys=len(minima),
        narrow=((depth >= 24) & (width <= 48)).sum(),
        wet=(bed < 2).sum(),
        aquatic=((biome >= 12) & (biome <= 14)).sum(),
    )
    assert np.array_equal(bed < 2, (biome >= 12) & (biome <= 14))
    for name, values in [("y", h), ("slope", step), ("depth", depth), ("width", width)]:
        for q in (50, 95, 99, 100):
            row[f"{name}{q}"] = np.percentile(values, q) if values.size else ""
    for i in range(15):
        row[f"b{i}"] = (biome == i).sum()
    return row


def survey(binaries, out):
    with (out / "geography.csv").open("w", newline="") as f:
        writer = None
        for version in (16, 17, 18):
            for seed in SEEDS:
                for x, z, n in WINDOWS:
                    args = [binaries / f"survey{version}", version, seed, x, z, n, 16]
                    raw = subprocess.check_output(list(map(str, args)))
                    data = np.frombuffer(raw, "u1").reshape(n, n, 4)
                    row = dict(version=version, seed=seed, x=x, z=z, n=n, **metrics(data))
                    np.savez_compressed(out / f"grid-{version}-{seed}-{x}.npz", data=data)
                    if not writer:
                        writer = csv.DictWriter(f, fieldnames=row, lineterminator="\n")
                        writer.writeheader()
                    writer.writerow(row)
                    f.flush()
                    print(version, seed, x, flush=True)


if __name__ == "__main__":
    survey(Path(sys.argv[1]), Path(sys.argv[2]))
