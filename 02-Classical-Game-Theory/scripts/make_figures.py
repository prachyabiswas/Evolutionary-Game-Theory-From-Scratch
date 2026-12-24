"""Draw every figure used in the Module 02 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures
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

from classical.bimatrix import EXAMPLES, BimatrixGame  # noqa: E402
from classical.bounded import level_k_guess, logit_path, undominated_bound  # noqa: E402
from classical.nash import support_enumeration  # noqa: E402
from classical.publicgoods import feasibility_threshold, most_cooperative_split  # noqa: E402
from classical.symmetric import efficiency_loss, social_optimum, welfare  # noqa: E402
from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, VERMILION, apply_style, panel_letter, run, save)
from foundations.games import EXAMPLES as GAMES  # noqa: E402
from foundations.games import Game2x2  # noqa: E402

OUT = MODULE / "figures"
apply_style()


def _best_reply_curves(game):
    """Best replies of a 2x2 game as polylines in the (x, y) square of first-strategy probabilities."""
    def curve(U):
        # U[own, other]; advantage of own strategy 0 when the other plays 0 with probability q
        q = np.linspace(0, 1, 2001)
        gain = (U[0, 0] - U[1, 0]) * q + (U[0, 1] - U[1, 1]) * (1 - q)
        own = (gain > 0).astype(float)
        return q, own

    q, x = curve(game.A)
    p, y = curve(game.B.T)
    return (x, q), (p, y)


def fig01_best_replies():
    fig, axes = plt.subplots(1, 4, figsize=(10.2, 2.7))
    names = [("prisoners_dilemma", "Prisoner's Dilemma"), ("stag_hunt", "Stag Hunt"),
             ("chicken", "Chicken"), ("matching_pennies", "Matching Pennies")]
    for ax, (key, title), letter in zip(axes, names, "abcd"):
        game = EXAMPLES[key]
        (x1, y1), (x2, y2) = _best_reply_curves(game)
        ax.plot(x1, y1, color=BLUE, lw=3.0, alpha=0.75, label="row player", solid_capstyle="round")
        ax.plot(x2, y2, color=ORANGE, lw=1.6, label="column player")
        for x, y in support_enumeration(game):
            ax.plot(x[0], y[0], "o", ms=7, mfc="black", mec="white", mew=0.8, zorder=5, clip_on=False)
        ax.set(xlim=(-0.04, 1.04), ylim=(-0.04, 1.04), xlabel="row: Pr(first strategy)")
        ax.set_aspect("equal")
        ax.set_xticks([0, 0.5, 1])
        ax.set_yticks([0, 0.5, 1])
        ax.set_title(title)
        panel_letter(ax, letter, dx=-0.2)
    axes[0].set_ylabel("column: Pr(first strategy)")
    axes[0].legend(loc="upper right", handlelength=1.4)
    fig.tight_layout(w_pad=1.2)
    save(fig, OUT, "fig01_best_replies")


def fig02_welfare():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw={"width_ratios": [1, 1.12]})
    ax = axes[0]
    x = np.linspace(0, 1, 400)
    styles = [("prisoners_dilemma", "Prisoner's Dilemma", VERMILION, 11), ("chicken", "Chicken", BLUE, 7),
              ("stag_hunt", "Stag Hunt", GREEN, 6), ("harmony", "Harmony", PURPLE, 11)]
    for key, label, colour, size in styles:
        game = GAMES[key]
        ax.plot(x, welfare(game, x), color=colour, lw=1.5, label=label)
        for s in game.stable_states():
            ax.plot(s, float(welfare(game, s)), "o", ms=size, color=colour, mec="black", mew=0.7,
                    zorder=6 - size / 20, clip_on=False)
    ax.set(xlim=(0, 1), ylim=(-0.02, 1.08), xlabel="cooperator fraction $x$", ylabel="mean payoff $W(x)$")
    ax.set_title("Welfare and where evolution stops")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "a")

    ax = axes[1]
    grid = np.linspace(-1, 1, 241)
    grid = grid[np.abs(grid) > 1e-9]
    loss = np.array([[efficiency_loss(Game2x2(1.0, -dr, 1.0 + dg, 0.0)) for dg in grid] for dr in grid])
    im = ax.pcolormesh(grid, grid, loss, cmap="cividis", shading="nearest", vmin=0, vmax=loss.max())
    ax.axhline(0, color="white", lw=0.9)
    ax.axvline(0, color="white", lw=0.9)
    ax.plot([0, 1], [-1, 0], color="white", lw=1.0, ls="--")
    for tx, ty, name, colour in [(0.5, 0.5, "Prisoner's\nDilemma", "black"), (-0.5, 0.5, "Stag Hunt", "black"),
                                 (0.27, -0.3, "Chicken", "white"), (-0.5, -0.5, "Harmony", "white")]:
        ax.text(tx, ty, name, ha="center", va="center", color=colour, fontsize=9)
    ax.set(xlabel="greed $D_g'$", ylabel="fear $D_r'$")
    ax.set_aspect("equal")
    ax.set_title("Welfare lost at the worst stable state")
    bar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    bar.set_label("loss, in units of $R - P$")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig02_welfare")


def fig03_repeated_games():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))
    ax = axes[0]
    dg = np.linspace(0, 1.6, 400)
    ax.plot(dg, dg / (1 + dg), color=BLUE, label="Grim")
    for dr, ls in [(0.3, "--"), (1.0, "-")]:
        ax.plot(dg, np.maximum(dg / (1 + dg), dg / (1 + dr)), color=ORANGE, ls=ls,
                label=f"Tit-for-Tat, $D_r' = {dr:g}$")
    ax.plot(dg, dg, color=GREEN, label="Win-Stay Lose-Shift")
    ax.axhline(1, color=GREY, lw=0.8, ls=":")
    ax.set(xlim=(0, 1.6), ylim=(0, 1.5), xlabel="greed $D_g'$", ylabel=r"critical discount factor $\delta_c$")
    ax.set_title("How long the shadow of the future must be")
    ax.legend(loc="upper left", borderaxespad=0.1, handlelength=1.6)
    panel_letter(ax, "a")

    ax = axes[1]
    share = np.linspace(0.02, 0.98, 481)
    for (r1, r2), colour, label in [((1.6, 1.6), BLUE, "$r_1 = r_2 = 1.6$"), ((1.9, 1.3), VERMILION, "$r_1 = 1.9$, $r_2 = 1.3$")]:
        ax.plot(share, [feasibility_threshold([s, 1 - s], [r1, r2]) for s in share], color=colour, label=label)
        ratio, best = most_cooperative_split(r1, r2)
        ax.plot(ratio / (1 + ratio), best, "o", color=colour, ms=6, mec="black", mew=0.7)
    ax.axhline(1, color=GREY, lw=0.8, ls=":")
    ax.set(xlim=(0, 1), ylim=(0, 1.5), xlabel="player 1's share of the endowment", ylabel=r"threshold $\delta_c$")
    ax.set_title("Public goods among unequals")
    ax.legend(loc="upper center", borderaxespad=0.0)
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig03_repeated_games")


def fig04_bounded_rationality():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))
    ax = axes[0]
    game = BimatrixGame([[9, 0], [0, 1]], [[0, 1], [1, 0]])
    lams = np.concatenate([np.linspace(0, 5, 501), np.linspace(5, 80, 300)[1:]])
    X, Y = logit_path(game, lams)
    ax.plot(X[:, 0], Y[:, 0], color=BLUE, lw=1.6)
    for lam in (0, 0.25, 0.5, 1, 2, 5):
        k = int(np.argmin(np.abs(lams - lam)))
        ax.plot(X[k, 0], Y[k, 0], "o", color=BLUE, ms=4)
        ax.annotate(rf"$\lambda = {lam:g}$", (X[k, 0], Y[k, 0]), textcoords="offset points",
                    xytext=(6, 3) if lam not in (0, 2, 5) else ((-8, 7) if lam == 0 else (-6, -13)), fontsize=8)
    ax.plot(0.5, 0.1, "*", color="black", ms=11, label="Nash equilibrium")
    ax.set(xlim=(0.4, 1.0), ylim=(0, 0.6), xlabel="row: Pr(high-payoff row)", ylabel="column: Pr(first column)")
    ax.set_title("Logit equilibria, asymmetric Matching Pennies")
    ax.legend(loc="upper right")
    panel_letter(ax, "a")

    ax = axes[1]
    rounds = np.arange(0, 11)
    ax.plot(rounds, undominated_bound(2 / 3, rounds), "s-", color=GREY, ms=4, label="largest undominated guess")
    ax.plot(rounds, level_k_guess(2 / 3, rounds), "o-", color=VERMILION, ms=4, label="level-$k$ guess")
    for k, text in [(1, "33.3"), (2, "22.2")]:
        ax.annotate(text, (k, level_k_guess(2 / 3, k)), textcoords="offset points", xytext=(-14, -12), fontsize=8)
    ax.set(xlim=(-0.3, 10.3), ylim=(0, 105), xlabel="steps of reasoning $k$", ylabel="guess")
    ax.set_title("Guess 2/3 of the average")
    ax.legend(loc="upper right")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, OUT, "fig04_bounded_rationality")


FIGURES = [fig01_best_replies, fig02_welfare, fig03_repeated_games, fig04_bounded_rationality]

if __name__ == "__main__":
    run(FIGURES)
