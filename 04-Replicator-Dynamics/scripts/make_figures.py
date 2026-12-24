"""Draw every figure used in the Module 04 notes.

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
from scipy.integrate import solve_ivp  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, draw_simplex, panel_letter, rest_point,
    run, save, simplex_orbit)
from foundations.dde import late_amplitude  # noqa: E402
from foundations.games import EXAMPLES, Game2x2  # noqa: E402
from replicator.bimatrix import bimatrix_trajectory  # noqa: E402
from replicator.core import rest_points, trajectory  # noqa: E402
from replicator.cyclic import coexistence_density, may_leonard, mutation_hopf_point, rps, sojourn_times  # noqa: E402
from replicator.delay import delayed_trajectory, rps_critical_delay  # noqa: E402
from replicator.twostrategy import average_final_cooperation, eigenvalues  # noqa: E402

OUT = MODULE / "figures"
apply_style()

ATTRACTOR = np.array([[0.0, 6.0, -4.0], [-3.0, 0.0, 5.0], [-1.0, 3.0, 0.0]])
NAMES = {"prisoners_dilemma": ("Prisoner's Dilemma", VERMILION), "chicken": ("Chicken", BLUE),
         "stag_hunt": ("Stag Hunt", GREEN), "harmony": ("Harmony", ORANGE)}


def fig01_two_strategies():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2), gridspec_kw={"width_ratios": [1.15, 1, 1]})
    ax = axes[0]
    m = 201
    g = np.linspace(-1, 1, m) + 1e-9
    Z = np.array([[average_final_cooperation(Game2x2(1, -dr, 1 + dg, 0)) for dg in g] for dr in g])
    im = ax.imshow(Z, origin="lower", extent=(-1, 1, -1, 1), cmap="cividis", vmin=0, vmax=1, aspect="auto")
    ax.axhline(0, color="white", lw=0.8)
    ax.axvline(0, color="white", lw=0.8)
    for x, y, s, c in [(0.5, 0.5, "Prisoner's\nDilemma", "white"), (0.5, -0.5, "Chicken", "white"),
                       (-0.5, 0.5, "Stag Hunt", "white"), (-0.5, -0.5, "Harmony", "black")]:
        ax.text(x, y, s, ha="center", va="center", color=c, fontsize=9)
    ax.set(xlabel=r"greed $D_g'$", ylabel=r"fear $D_r'$", xticks=[-1, 0, 1], yticks=[-1, 0, 1])
    ax.set_title("Mean final cooperation")
    fig.colorbar(im, ax=ax, fraction=0.05, pad=0.03, ticks=[0, 0.5, 1])
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    games = {"Prisoner's Dilemma": (0.5, 0.5, VERMILION), "Chicken": (0.5, -0.5, BLUE),
             "Stag Hunt": (-0.5, 0.5, GREEN), "Harmony": (-0.5, -0.5, ORANGE)}
    for name, (dg, dr, color) in games.items():
        game = Game2x2(1, -dr, 1 + dg, 0)
        for x0 in (0.1, 0.4, 0.6, 0.9):
            t, X = trajectory(game.matrix(), [x0, 1 - x0], 20, points=300)
            ax.plot(t, X[:, 0], color=color, lw=1.1, label=name if x0 == 0.1 else None)
    ax.set(xlabel="time", ylabel="share of cooperators $x$", ylim=(-0.02, 1.4), xlim=(0, 20), yticks=[0, 0.5, 1])
    ax.legend(loc="upper center", ncol=2, fontsize=7.5, columnspacing=1.0, handlelength=1.4)
    ax.set_title(r"One game of each class, $\vert D\vert = 0.5$")
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    dr = -0.5
    dg = np.linspace(-1, 1, 400)
    lam = {"all-D": [], "all-C": [], "mixed": []}
    for d in dg:
        e = eigenvalues(Game2x2(1, -dr, 1 + d, 0))
        for k in lam:
            lam[k].append(e.get(k, np.nan))
    ax.plot(dg, lam["all-D"], color=VERMILION, label="all-D")
    ax.plot(dg, lam["all-C"], color=ORANGE, label="all-C")
    ax.plot(dg, lam["mixed"], color=BLUE, label="mixture")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.text(-0.95, -0.92, "Harmony", fontsize=8.5, color=GREY)
    ax.text(0.45, -0.92, "Chicken", fontsize=8.5, color=GREY)
    ax.axvline(0, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel=r"greed $D_g'$ at fear $D_r' = -0.5$", ylabel="eigenvalue", xlim=(-1, 1), ylim=(-1.05, 1.75),
           yticks=[-1, -0.5, 0, 0.5, 1])
    ax.set_title("Stability changes at $D_g' = 0$")
    ax.legend(loc="upper left")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig01_two_strategies")


def _portrait(ax, A, starts, t_end, title, labels=("1", "2", "3"), color=BLUE, arrows=(0.4,), neutral=False):
    draw_simplex(ax, labels, offset=0.06 if len(labels[0]) == 1 else 0.11)
    for x0 in starts:
        _, X = trajectory(A, x0, t_end, points=3000)
        simplex_orbit(ax, X, color=color, arrows=arrows, lw=1.0)
    for r in rest_points(A):
        state = {"stable": True, "unstable": False, "undecided": None}[r.stability]
        rest_point(ax, r.x, stable=state)
    ax.set_title(title, fontsize=9.5, loc="center", pad=2 if len(labels[0]) == 1 else 12)


def fig02_portraits():
    fig, axes = plt.subplots(2, 3, figsize=(9.4, 6.0))
    ring = [(0.90, 0.05, 0.05), (0.05, 0.90, 0.05), (0.05, 0.05, 0.90), (0.5, 0.45, 0.05), (0.05, 0.5, 0.45),
            (0.45, 0.05, 0.5)]
    dominance = np.array([[1, 1, 1.0], [0, 0.5, 0.6], [0.5, 0.2, 0.3]])
    _portrait(axes[0, 0], dominance, ring[1:], 40, "strategy 1 dominates")
    coordination = np.diag([1.0, 1.2, 1.5])
    inner = [(0.42, 0.31, 0.27), (0.38, 0.36, 0.26), (0.36, 0.30, 0.34), (0.48, 0.38, 0.14), (0.52, 0.14, 0.34),
             (0.14, 0.50, 0.36), (0.40, 0.33, 0.27)]
    _portrait(axes[0, 1], coordination, inner, 60, "coordination: three basins")
    starts = [(0.62, 0.05, 0.33), (0.55, 0.40, 0.05), (0.05, 0.90, 0.05), (0.05, 0.30, 0.65), (0.80, 0.10, 0.10),
              (0.72, 0.03, 0.25)]
    _portrait(axes[0, 2], ATTRACTOR, starts, 60, "attractor that is not an ESS")
    r = ("Rock", "Paper", "Scissors")
    _portrait(axes[1, 0], rps(2, 1), [(0.90, 0.05, 0.05)], 60, "win 2, loss 1: spiral in", r, arrows=(0.1, 0.3, 0.6))
    _portrait(axes[1, 1], rps(1, 1), [(0.40, 0.33, 0.27), (0.55, 0.25, 0.20), (0.75, 0.15, 0.10)], 40,
              "win 1, loss 1: closed orbits", r, arrows=(0.05,))
    _portrait(axes[1, 2], rps(1, 1.5), [(0.36, 0.33, 0.31)], 120, "win 1, loss 1.5: to the boundary", r,
              arrows=(0.3, 0.55, 0.8))
    for ax, s in zip(axes.flat, "abcdef"):
        panel_letter(ax, s, dx=0.0, dy=0.98)
    fig.tight_layout(h_pad=1.0)
    save(fig, OUT, "fig02_portraits")


def fig03_cycles():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1), gridspec_kw={"width_ratios": [1.35, 1, 1]})
    ax = axes[0]
    t, X = trajectory(rps(1, 1.5), [0.4, 0.35, 0.25], 160, points=6000)
    for k, (name, color) in enumerate([("Rock", BLUE), ("Paper", ORANGE), ("Scissors", GREEN)]):
        ax.plot(t, X[:, k], color=color, lw=1.1, label=name)
    ax.set(xlabel="time", ylabel="share", xlim=(0, 160), ylim=(-0.02, 1.25), yticks=[0, 0.5, 1])
    ax.legend(loc="upper center", ncol=3, fontsize=8)
    ax.set_title("Heteroclinic cycle: win 1, loss 1.5")
    panel_letter(ax, "a")

    ax = axes[1]
    for loss, color in [(1.2, BLUE), (1.5, ORANGE), (2.0, GREEN)]:
        d = np.diff(sojourn_times(1.0, loss, visits=16))
        n = np.arange(1, len(d) + 1)
        ax.plot(n, d, "o", ms=3.5, color=color, label=f"loss {loss:g}")
        ax.plot(n[4:], d[-1] * loss ** (n[4:] - n[-1]).astype(float), color=color, lw=1.0)
        print(f"  loss {loss}: ratio of successive increments {d[-1] / d[-2]:.4f}")
    ax.set(yscale="log", xlabel="visit $n$", ylabel="increase of visit length")
    ax.legend(loc="upper left")
    ax.set_title("Growth by the factor loss / win")
    panel_letter(ax, "b", dx=-0.22)

    ax = axes[2]
    p, q, z = 1.0, 1.0, 0.0
    muH = mutation_hopf_point(p, q)
    s = coexistence_density(p, q)
    mus = np.linspace(0.1, 1.5, 29) * muH
    amp = []
    for mu in mus:
        F = may_leonard(p, q, z, mu)
        sol = solve_ivp(lambda t, y: F(y), (0, 6000), [s + 0.02, s, s - 0.02], rtol=1e-8, atol=1e-10,
                        t_eval=np.linspace(5400, 6000, 6000))
        amp.append(np.ptp(sol.y[0]))
    ax.plot(mus / muH, amp, "o-", ms=3.5, color=PURPLE, lw=1.0)
    ax.axvline(1, color=GREY, ls="--", lw=0.9)
    ax.text(1.03, 0.52, r"$\mu_H = 1/24$", color=GREY, fontsize=8.5)
    ax.set(xlabel=r"mutation rate $\mu/\mu_H$", ylabel="amplitude of species $A$", ylim=(-0.02, None))
    ax.set_title("Mutation damps the cycle")
    panel_letter(ax, "c", dx=-0.24)
    fig.tight_layout()
    save(fig, OUT, "fig03_cycles")


def fig04_two_populations():
    fig, axes = plt.subplots(1, 3, figsize=(10.0, 3.3))
    A, B = np.array([[1.0, -1.0], [-1.0, 1.0]]), np.array([[-1.0, 1.0], [1.0, -1.0]])
    ax = axes[0]
    for x0 in (0.58, 0.70, 0.82, 0.93):
        _, X, Y = bimatrix_trajectory(A, B, [x0, 1 - x0], [0.5, 0.5], 30, points=3000)
        ax.plot(X[:, 0], Y[:, 0], color=BLUE, lw=1.1)
        k = 40
        ax.annotate("", xy=(X[k + 12, 0], Y[k + 12, 0]), xytext=(X[k, 0], Y[k, 0]),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.0))
    ax.plot(0.5, 0.5, "o", mfc=GREY, mec="black", ms=6)
    ax.set_title("Matching Pennies: closed orbits")
    panel_letter(ax, "a", dx=-0.2)

    A, B = np.array([[2.0, 0.0], [0.0, 1.0]]), np.array([[1.0, 0.0], [0.0, 2.0]])
    ax = axes[1]
    rng = [(0.05, 0.75), (0.25, 0.65), (0.45, 0.52), (0.95, 0.10), (0.80, 0.17), (0.72, 0.24), (0.35, 0.02),
           (0.98, 0.40), (0.02, 0.45), (0.55, 0.97), (0.10, 0.92), (0.60, 0.02)]
    for x0, y0 in rng:
        _, X, Y = bimatrix_trajectory(A, B, [x0, 1 - x0], [y0, 1 - y0], 25, points=2000)
        color = GREEN if X[-1, 0] > 0.5 else VERMILION
        ax.plot(X[:, 0], Y[:, 0], color=color, lw=1.1)
        k = np.searchsorted(np.hypot(X[:, 0] - x0, Y[:, 0] - y0), 0.12)
        ax.annotate("", xy=(X[k + 8, 0], Y[k + 8, 0]), xytext=(X[k, 0], Y[k, 0]),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0))
    ax.plot([1, 0], [1, 0], "o", color="black", ms=6, clip_on=False, zorder=5)
    ax.plot(2 / 3, 1 / 3, "o", mfc="white", mec="black", ms=6)
    ax.set_title("Battle of the Sexes: a saddle")
    panel_letter(ax, "b", dx=-0.2)
    for ax in axes[:2]:
        ax.set(xlabel="population 1: share $x$ of strategy 1", ylabel="population 2: share $y$", xlim=(0, 1),
               ylim=(0, 1), xticks=[0, 0.5, 1], yticks=[0, 0.5, 1])

    # Hawk-Dove played inside one population and between two populations
    ax = axes[2]
    V, C = 2.0, 3.0
    H = np.array([[(V - C) / 2, V], [0, V / 2]])
    t, X = trajectory(H, [0.45, 0.55], 30, points=600)
    ax.plot(t, X[:, 0], color=BLUE, label="one population")
    t, X, Y = bimatrix_trajectory(H, H.T, [0.45, 0.55], [0.449, 0.551], 30, points=600)
    ax.plot(t, X[:, 0], color=VERMILION, label="two populations: first")
    ax.plot(t, Y[:, 0], color=ORANGE, label="two populations: second")
    ax.set(xlabel="time", ylabel="share of Hawks", ylim=(-0.03, 1.5), yticks=[0, 0.5, 1], xlim=(0, 30))
    ax.legend(loc="upper left")
    ax.set_title("Hawk-Dove with and without roles")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig04_two_populations")


def fig05_delay():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
    ax = axes[0]
    a = np.linspace(1.001, 6, 300)
    ax.plot(a, [rps_critical_delay(v, 1.0) for v in a], color=BLUE)
    best = a[np.argmax([rps_critical_delay(v, 1.0) for v in a])]
    top = rps_critical_delay(best, 1.0)
    print(f"  longest critical delay {top:.4f} at win/loss = {best:.3f}")
    ax.plot(best, top, "o", color="black", ms=4)
    ax.annotate(f"win {best:.2f}", (best, top), textcoords="offset points", xytext=(6, 4), fontsize=8.5)
    ax.fill_between(a, 0, [rps_critical_delay(v, 1.0) for v in a], color=SKY, alpha=0.25, lw=0)
    ax.text(3.2, 0.10, "mixture stable", color=GREY, fontsize=9)
    ax.set(xlabel="win (loss = 1)", ylabel=r"critical delay $\tau_c$", xlim=(1, 6), ylim=(0, None))
    ax.set_title("Rock-Paper-Scissors")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    win, loss = 2.0, 1.0
    tc = rps_critical_delay(win, loss)
    factors = np.linspace(0.5, 1.6, 23)
    amp = []
    for f in factors:
        tau = f * tc
        _, X = delayed_trajectory(rps(win, loss), [0.36, 0.33, 0.31], tau, 400, tau / 6)
        amp.append(late_amplitude(X[:, 0]))
    ax.plot(factors, amp, "o-", ms=3.5, lw=1.0, color=VERMILION)
    ax.axvline(1, color=GREY, ls="--", lw=0.9)
    ax.set(xlabel=r"delay $\tau/\tau_c$", ylabel="late amplitude of Rock", ylim=(-0.03, 1.05))
    ax.set_title(r"Win 2, loss 1: $\tau_c = %.3f$" % tc)
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    draw_simplex(ax, ("Rock", "Paper", "Scissors"), offset=0.11)
    for f, color in [(0.8, BLUE), (1.15, VERMILION)]:
        tau = f * tc
        _, X = delayed_trajectory(rps(win, loss), [0.55, 0.30, 0.15], tau, 160, tau / 6)
        keep = X if f < 1 else X[int(0.55 * len(X)):]
        simplex_orbit(ax, keep, color=color, arrows=(0.15,), lw=1.0)
    ax.plot([], [], color=BLUE, label=r"$\tau = 0.8\thinspace\tau_c$")
    ax.plot([], [], color=VERMILION, label=r"$\tau = 1.15\thinspace\tau_c$ (late)")
    rest_point(ax, np.full(3, 1 / 3), stable=None)
    ax.legend(loc="upper left", fontsize=8, bbox_to_anchor=(-0.12, 1.02))
    panel_letter(ax, "c", dx=-0.1)
    fig.tight_layout()
    save(fig, OUT, "fig05_delay")


FIGURES = [fig01_two_strategies, fig02_portraits, fig03_cycles, fig04_two_populations, fig05_delay]

if __name__ == "__main__":
    run(FIGURES)
