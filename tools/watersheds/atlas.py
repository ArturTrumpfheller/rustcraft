# SPDX-License-Identifier: MIT OR Apache-2.0
"""Plot measurements. Do not modify the Bevy renders."""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, BoundaryNorm

OUT = Path("docs/performance/slice43-alternative")
NAMES = ["A    Main   /   16", "B    PR #59   /   17", "C    Watersheds   /   18"]


def plot(seed):
    colors = [
        (-36, "#133050"),
        (1.95, "#579dbc"),
        (2, "#eadcb1"),
        (5, "#afca86"),
        (26, "#56855b"),
        (45, "#315a4b"),
        (63, "#947762"),
        (110, "#d7c6a9"),
        (164, "white"),
    ]
    terrain = LinearSegmentedColormap.from_list(
        "relief", [((v + 36) / 200, c) for v, c in colors], N=2048
    )
    steps = ListedColormap(["#edf1ee", "#97b4ab", "#477a85", "#e2a353", "#bb4930", "#661f31"])
    norm = BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 25], steps.N)
    fig, grid = plt.subplots(
        3, 3, figsize=(15, 12), gridspec_kw={"height_ratios": [1, 1, 0.28]}, layout="constrained"
    )
    section = -832 if seed == 42 else -4032
    for i, v in enumerate([16, 17, 18]):
        h, s, _, _ = (
            np.load(OUT / f"raw/grid-{v}-{seed}--4096.npz")["data"].astype(int).transpose(2, 0, 1)
        )
        h -= 64
        opts = dict(extent=(-4096, 4096, 4096, -4096), interpolation="nearest")
        grid[0, i].set_title(NAMES[i], loc="left", size=15, pad=12)
        top = grid[0, i].imshow(h, cmap=terrain, vmin=-36, vmax=164, **opts)
        grid[0, i].axhline(section, color="#ef6d4a", lw=0.8)
        bottom = grid[1, i].imshow(s, cmap=steps, norm=norm, **opts)
        for ax in grid[:2, i]:
            ax.set(xticks=[-4000, 0, 4000], yticks=[-4000, 0, 4000])
        ax = grid[2, i]
        x = np.arange(-4096, 4096, 16)
        y = h[(section + 4096) // 16]
        ax.fill_between(x, -36, 2, color="#579dbc")
        ax.fill_between(x, -36, y, color="#315a4b")
        ax.set(
            xlim=(-4096, 4096),
            ylim=(-36, 165),
            yticks=[2, 80, 160],
            xticks=[-4000, -2000, 0, 2000, 4000],
        )
        ax.spines[["top", "right"]].set_visible(False)
    fig.colorbar(
        top,
        ax=grid[0, :],
        shrink=0.82,
        label="Surface Y   /   sea at 2",
        ticks=[-32, 2, 40, 80, 120, 160],
    )
    scale = fig.colorbar(
        bottom,
        ax=grid[1, :],
        shrink=0.82,
        label="Maximum cardinal step   /   blocks",
        ticks=[0, 1, 2, 3, 4, 10],
    )
    scale.set_ticklabels(["0", "1", "2", "3", "4", "5+"])
    fig.suptitle(
        f"Seed {seed}     /     16-block samples     /     section along Z = {section} (vertical scale exaggerated)",
        size=17,
    )
    fig.savefig(OUT / f"atlas-{seed}.png", dpi=130)
    plt.close(fig)


for seed in [42, 861019]:
    plot(seed)
