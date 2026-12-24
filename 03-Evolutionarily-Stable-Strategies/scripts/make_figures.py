"""Draw every figure used in the Module 03 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about half a minute)
    python scripts/make_figures.py fig02      # only figures whose name contains "fig02"
"""

from __future__ import annotations

import pathlib
import sys

MODULE = pathlib.Path(__file__).resolve().parents[1]
ROOT = MODULE.parent
sys.path[:0] = [str(ROOT / "common"), str(MODULE / "src"), str(ROOT / "01-Mathematical-Foundations" / "src")]

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, VERMILION, apply_style, draw_simplex, panel_letter, rest_point, run,
    save, simplex_orbit)
from ess.adaptive import ContinuousSnowdrift, simulate_traits  # noqa: E402
from ess.hawkdove import attrition_payoff, hawk_dove, hawk_dove_bourgeois  # noqa: E402
from ess.randomgames import ess_statistics, probability_no_pure_ess  # noqa: E402
from ess.stability import invasion_barrier, payoff  # noqa: E402
from foundations.games import Game2x2  # noqa: E402
from foundations.odes import integrate  # noqa: E402

OUT = MODULE / "figures"
apply_style()

STABLE = ContinuousSnowdrift(b1=7, b2=-1.5, c1=4.6, c2=-1.0)
BRANCHING = ContinuousSnowdrift(b1=6, b2=-1.4, c1=4.56, c2=-1.6)


def fig01_invasion():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))
    ax = axes[0]
    A = Game2x2(4, 0, 3, 2).matrix()
    e = np.linspace(0, 1, 200)
    x, y = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    mix = (1 - e)[:, None] * x + e[:, None] * y
    ax.plot(e, mix @ A[0], color=BLUE, label="resident: Stag")
    ax.plot(e, mix @ A[1], color=VERMILION, label="mutant: Hare")
    bar = invasion_barrier(A, x, y)
    ax.axvline(bar, color=GREY, ls="--", lw=0.9)
    ax.annotate("invasion barrier 1/3", (bar, 0.35), textcoords="offset points", xytext=(6, 0), color=GREY, fontsize=8.5)
    ax.set(xlim=(0, 1), ylim=(0, 4.4), xlabel=r"share of mutants $\varepsilon$", ylabel="payoff")
    ax.set_title("A strict equilibrium repels small invasions")
    ax.legend(loc="upper right")
    panel_letter(ax, "a")

    ax = axes[1]
    V, C = 2.0, 3.0
    A = hawk_dove(V, C)
    h = np.linspace(0, 1, 200)
    pop = np.stack([h, 1 - h], axis=1)
    ax.plot(h, pop @ A[0], color=VERMILION, label="Hawk")
    ax.plot(h, pop @ A[1], color=BLUE, label="Dove")
    p = np.array([V / C, 1 - V / C])
    ax.plot(h, [payoff(A, p, q) - payoff(A, q, q) for q in pop], color=GREEN, ls="--",
            label="advantage of the ESS")
    ax.plot(V / C, V / 2 * (1 - V / C), "o", color="black", ms=6, zorder=5)
    ax.axhline(0, color=GREY, lw=0.7)
    ax.set(xlim=(0, 1), ylim=(-0.6, 2.2), xlabel="share of Hawks in the population", ylabel="payoff")
    ax.set_title("Hawk-Dove with $V = 2$, $C = 3$")
    ax.legend(loc="upper right")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig01_invasion")


def fig02_contests():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw={"width_ratios": [1, 1.15]})
    ax = axes[0]
    A = hawk_dove_bourgeois(2, 3)

    def replicator(t, x):
        f = A @ x
        return x * (f - x @ f)

    draw_simplex(ax, ("Hawk", "Dove", "Bourgeois"), offset=0.13)
    starts = [(0.9, 0.08, 0.02), (0.05, 0.93, 0.02), (0.5, 0.48, 0.02), (0.72, 0.18, 0.10), (0.2, 0.7, 0.1),
              (0.3, 0.35, 0.35), (0.6, 0.02, 0.38), (0.02, 0.58, 0.40)]
    for s in starts:
        _, X = integrate(replicator, np.array(s) / np.sum(s), (0, 60), 0.02, "rk4")
        simplex_orbit(ax, X, color=BLUE, lw=1.0, arrows=(0.45,))
    rest_point(ax, [0, 0, 1], True)
    rest_point(ax, [2 / 3, 1 / 3, 0], False)
    rest_point(ax, [1, 0, 0], False)
    rest_point(ax, [0, 1, 0], False)
    ax.set_title("Ownership settles the contest", pad=14)
    panel_letter(ax, "a", dx=-0.1)

    ax = axes[1]
    V = 4.0
    t = np.linspace(0, 12, 300)
    for mean, colour, label in [(V / 2, VERMILION, "rivals too impatient: mean $V/2$"), (V, "black", "equilibrium: mean $V$"),
                                (2 * V, BLUE, "rivals too patient: mean $2V$")]:
        ax.plot(t, attrition_payoff(t, 1 / mean, V), color=colour, label=label)
    ax.set(xlim=(0, 12), xlabel="waiting time $t$", ylabel="expected payoff")
    ax.set_title("War of attrition, $V = 4$")
    ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.92))
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig02_contests")


def fig03_random_games(samples=6000):
    ns = np.arange(2, 7)
    stats = [ess_statistics(int(n), samples if n < 6 else samples // 2, rng=int(n)) for n in ns]
    for n, s in zip(ns, stats):
        print(n, {k: round(v, 4) for k, v in s.items()}, "exact no pure:", round(probability_no_pure_ess(int(n)), 4))
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))
    ax = axes[0]
    fine = np.arange(2, 7)
    ax.plot(fine, [probability_no_pure_ess(int(n)) for n in fine], color=BLUE, label=r"no pure ESS: $(1 - 1/n)^n$")
    ax.plot(ns, [s["no_pure_ess"] for s in stats], "o", color=BLUE, ms=5, label="no pure ESS, simulated")
    ax.plot(ns, [s["no_ess"] for s in stats], "s-", color=VERMILION, ms=5, label="no ESS at all, simulated")
    ax.axhline(np.exp(-1), color=GREY, lw=0.8, ls="--")
    ax.text(6.15, np.exp(-1), "1/e", color=GREY, va="center", fontsize=9)
    ax.set(xticks=ns, ylim=(0, 0.62), xlabel="number of strategies $n$", ylabel="share of random games")
    ax.set_title("Games without an ESS")
    ax.legend(loc="upper left")
    panel_letter(ax, "a")
    ax = axes[1]
    ax.plot(ns, [s["mean_number"] for s in stats], "o-", color=GREEN, ms=5, label="mean number of ESS")
    ax.plot(ns, [s["several"] for s in stats], "s-", color=ORANGE, ms=5, label="share with more than one ESS")
    ax.set(xticks=ns, ylim=(0, 2.4), xlabel="number of strategies $n$", ylabel="value")
    ax.set_title("Several ESS are common")
    ax.legend(loc="upper left")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig03_random_games")


def fig04_adaptive_dynamics():
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.6))
    grid = np.linspace(0, 1, 401)
    residents, mutants = np.meshgrid(grid, grid)
    for row, (game, name) in enumerate([(STABLE, "Continuously stable strategy"), (BRANCHING, "Branching point")]):
        ax = axes[row, 0]
        s = game.invasion_fitness(mutants, residents)
        ax.contourf(residents, mutants, s, levels=[-10, 0, 10], colors=["white", "#A6CEE3"])
        ax.contour(residents, mutants, s, levels=[0], colors="black", linewidths=0.9)
        x = game.singular()
        ax.plot(x, x, "o", color=VERMILION, ms=6, zorder=5)
        ax.set(xlabel="resident investment $x$", ylabel="mutant investment $y$")
        ax.set_aspect("equal")
        ax.set_title(name)
        plus = [(0.25, 0.62), (0.88, 0.5)] if row == 0 else [(0.6, 0.93), (0.6, 0.2)]
        minus = [(0.6, 0.93), (0.55, 0.15)] if row == 0 else [(0.12, 0.05), (0.93, 0.97)]
        for px, py in plus:
            ax.text(px, py, "+", ha="center", va="center", fontsize=14)
        for px, py in minus:
            ax.text(px, py, "$-$", ha="center", va="center", fontsize=14)
        panel_letter(ax, "ac"[row], dx=-0.22)

        ax = axes[row, 1]
        generations = 60000
        times, traits = simulate_traits(game, x0=0.2, population=2000, generations=generations,
                                        record_every=200, rng=3)
        edges = np.linspace(0, 1, 121)
        H = np.array([np.histogram(t, bins=edges)[0] for t in traits]).T.astype(float)
        H[H == 0] = np.nan
        ax.pcolormesh(np.append(times, times[-1] + 200) / 1000, edges, np.log10(H), cmap="viridis_r", rasterized=True)
        ax.axhline(x, color=VERMILION, lw=0.9, ls="--")
        ax.set(xlim=(0, generations / 1000), ylim=(0, 1), xlabel="time (1000 generations)", ylabel="investments present")
        ax.set_title("Simulated population of 2000")
        panel_letter(ax, "bd"[row])
        final = traits[-1]
        print(name, "final mean", round(final.mean(), 3), "sd", round(final.std(), 3),
              "low group", round(final[final < x].mean() if (final < x).any() else np.nan, 3),
              "high group", round(final[final > x].mean() if (final > x).any() else np.nan, 3),
              "share high", round((final > x).mean(), 3))
    fig.tight_layout()
    save(fig, OUT, "fig04_adaptive_dynamics")


FIGURES = [fig01_invasion, fig02_contests, fig03_random_games, fig04_adaptive_dynamics]

if __name__ == "__main__":
    run(FIGURES)
