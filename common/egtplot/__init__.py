"""Shared plotting style and simplex helpers for the figure scripts of Modules 02-11.

Every module draws its figures with the same colours, fonts and panel letters.
Colours are the Okabe-Ito set, which stays distinguishable with the common
forms of colour blindness.
"""

from __future__ import annotations

import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BLUE, ORANGE, GREEN, VERMILION = "#0072B2", "#E69F00", "#009E73", "#D55E00"
PURPLE, SKY, YELLOW, GREY = "#CC79A7", "#56B4E9", "#F0E442", "#7F7F7F"
CYCLE = [BLUE, ORANGE, GREEN, VERMILION, PURPLE, SKY]


def apply_style() -> None:
    """Set the common Matplotlib style."""
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 10,
        "axes.labelsize": 10,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlelocation": "left",
        "legend.frameon": False,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "figure.dpi": 100,
        "axes.prop_cycle": plt.cycler(color=CYCLE),
    })


def panel_letter(ax, letter: str, dx: float = -0.14, dy: float = 1.04) -> None:
    """Bold panel letter outside the top-left corner of an axes."""
    ax.text(dx, dy, letter, transform=ax.transAxes, fontweight="bold", fontsize=11)


def save(fig, folder, name: str) -> pathlib.Path:
    """Write ``folder/name.png`` and close the figure."""
    folder = pathlib.Path(folder)
    folder.mkdir(exist_ok=True)
    path = folder / f"{name}.png"
    fig.savefig(path)
    plt.close(fig)
    print("wrote", path)
    return path


def cached(folder, name: str, compute) -> dict:
    """Result of a long simulation: read ``folder/name.npz`` or run ``compute()`` once and store it.

    ``compute`` returns a dictionary of arrays. Delete the file to repeat the simulation.
    """
    path = pathlib.Path(folder) / f"{name}.npz"
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        np.savez_compressed(path, **compute())
        print("computed", path)
    with np.load(path) as stored:
        return {key: stored[key] for key in stored.files}


def run(figures, argv=None) -> None:
    """Draw every function in ``figures``, or only those whose name contains a given word."""
    wanted = sys.argv[1:] if argv is None else argv
    for make in figures:
        if not wanted or any(w in make.__name__ for w in wanted):
            make()


# ----------------------------------------------------------------------
# The 2-simplex (three strategies)
# ----------------------------------------------------------------------
_CORNERS = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])


def simplex_xy(X) -> np.ndarray:
    """Barycentric coordinates (..., 3) to the plane: strategy 1 bottom left, 2 bottom right, 3 top."""
    return np.asarray(X, dtype=float) @ _CORNERS


def draw_simplex(ax, labels=("1", "2", "3"), offset: float = 0.06, fontsize: float = 10) -> None:
    """Draw the triangle and label its corners."""
    tri = np.vstack([_CORNERS, _CORNERS[:1]])
    ax.plot(tri[:, 0], tri[:, 1], color="black", lw=1.0, zorder=2)
    centre = _CORNERS.mean(axis=0)
    for corner, text in zip(_CORNERS, labels):
        direction = (corner - centre) / np.linalg.norm(corner - centre)
        x, y = corner + offset * direction
        ax.text(x, y, text, ha="center", va="center", fontsize=fontsize)
    ax.set_aspect("equal")
    ax.set_xlim(-0.12, 1.12)
    ax.set_ylim(-0.12, np.sqrt(3) / 2 + 0.12)
    ax.axis("off")


def simplex_orbit(ax, X, color=BLUE, lw: float = 1.1, arrows=(0.35,), **kwargs) -> None:
    """Plot a trajectory on the simplex with small arrow heads along it."""
    xy = simplex_xy(X)
    ax.plot(xy[:, 0], xy[:, 1], color=color, lw=lw, **kwargs)
    length = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))])
    if length[-1] == 0:
        return
    for frac in arrows:
        k = int(np.searchsorted(length, frac * length[-1]))
        k = min(max(k, 1), len(xy) - 2)
        start, end = xy[k], xy[min(k + max(1, len(xy) // 400), len(xy) - 1)]
        if np.allclose(start, end):
            continue
        ax.annotate("", xy=end, xytext=start,
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=9))


def rest_point(ax, x, stable: bool | None = True, size: float = 6, zorder: float = 5) -> None:
    """Mark a rest point: filled if stable, open if unstable, grey if neutral (None)."""
    x, y = simplex_xy(x)
    face = "black" if stable else ("white" if stable is False else GREY)
    ax.plot(x, y, "o", ms=size, mfc=face, mec="black", mew=1.0, zorder=zorder, clip_on=False)


def interior_grid(m: int) -> np.ndarray:
    """All points (i, j, k)/m with i, j, k >= 1: an even grid inside the simplex."""
    return np.array([[i, j, m - i - j] for i in range(1, m - 1) for j in range(1, m - i)], dtype=float) / m
