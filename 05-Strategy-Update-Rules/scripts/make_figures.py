"""Draw every figure used in the Module 05 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute)
    python scripts/make_figures.py fig02      # only figures whose name contains "fig02"
"""

from __future__ import annotations

import pathlib
import sys

MODULE = pathlib.Path(__file__).resolve().parents[1]
ROOT = MODULE.parent
sys.path[:0] = [str(ROOT / "common"), str(MODULE / "src"), str(ROOT / "01-Mathematical-Foundations" / "src"),
                str(ROOT / "04-Replicator-Dynamics" / "src")]

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, draw_simplex, panel_letter, rest_point,
    run, save, simplex_orbit, simplex_xy)
from foundations.games import EXAMPLES, Game2x2  # noqa: E402
from replicator.core import trajectory  # noqa: E402
from replicator.cyclic import rps  # noqa: E402
from updating import protocols as pr  # noqa: E402
from updating.agents import simulate  # noqa: E402
from updating.aspiration import (  # noqa: E402
    bush_mosteller, critical_multiplier_aspiration, critical_multiplier_imitation, stationary_share)
from updating.bestreply import best_response_path, logit_equilibria, shapley_triangle  # noqa: E402

OUT = MODULE / "figures"
apply_style()


def fig01_rules():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    ax = axes[0]
    d = np.linspace(-1, 1, 801)
    ax.plot(d, np.maximum(d, 0), color=BLUE, label="proportional")
    ax.plot(d, np.where(d > 0, 1.0, 0.0), color=GREY, lw=1.2, label="copy if better")
    for K, color in [(0.05, GREEN), (0.2, ORANGE), (1.0, VERMILION)]:
        ax.plot(d, 1 / (1 + np.exp(-d / K)), color=color, label=f"Fermi, $K = {K:g}$")
    ax.set(xlabel="payoff of the model minus own payoff", ylabel="probability of copying", ylim=(-0.03, 1.55),
           yticks=[0, 0.5, 1], xlim=(-1, 1))
    ax.legend(loc="upper left", ncol=2, fontsize=7.5, columnspacing=1.0)
    ax.set_title("Imitation rules")
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[1]
    x0 = 0.99
    for (R, S, T, P), style, name in [((1, -0.2, 1.2, 0), "-", "$D' = 0.2$"), ((1, -1, 2, 0), "--", "$D' = 1$")]:
        A = Game2x2(R, S, T, P).matrix()
        for beta, color in [(0.5, SKY), (100.0, VERMILION)]:
            t, X = pr.solve(pr.fermi(beta), A, [x0, 1 - x0], 80)
            ax.plot(t, X[:, 0], color=color, ls=style, label=rf"$\beta = {beta:g}$, {name}")
    ax.set(xlabel="time", ylabel="share of cooperators", xlim=(0, 80), ylim=(-0.03, 1.62), yticks=[0, 0.5, 1])
    ax.legend(loc="upper right", fontsize=7.5, ncol=2, columnspacing=0.9, handlelength=1.8)
    ax.set_title("Prisoner's Dilemma, Fermi rule")
    panel_letter(ax, "b", dx=-0.18)

    ax = axes[2]
    games = [("Prisoner's\nDilemma", (0.5, 0.5)), ("Chicken", (0.6, -0.4)), ("Stag\nHunt", (-0.5, 0.5)),
             ("Harmony", (-0.5, -0.5))]
    rules = [("replicator, Fermi, Smith", None, BLUE, "o"), ("best response", pr.best_response, GREEN, "s"),
             (r"logit, $\beta = 3$", pr.logit(3.0), ORANGE, "^"),
             (r"aspiration, $\alpha = 0.5$, $\omega = 3$", pr.aspiration(0.5, 3.0), VERMILION, "D")]
    for i, (name, (dg, dr)) in enumerate(games):
        A = Game2x2(1, -dr, 1 + dg, 0).matrix()
        for j, (label, rho, color, marker) in enumerate(rules):
            if rho is None:
                final = trajectory(A, [0.6, 0.4], 200)[1][-1, 0]
            elif rho is pr.best_response:
                final = best_response_path(A, [0.6, 0.4], 60)[1][-1, 0]
            else:
                final = pr.solve(rho, A, [0.6, 0.4], 200)[1][-1, 0]
            ax.plot(i + 0.16 * (j - 1.5), final, marker, color=color, ms=6, label=label if i == 0 else None,
                    clip_on=False)
            print(f"  {name!r:28} {label:40} {final:.3f}")
    ax.set(xticks=range(4), xticklabels=[g[0] for g in games], ylabel="final share of cooperators", ylim=(-0.03, 1.75),
           yticks=[0, 0.5, 1])
    ax.tick_params(axis="x", labelsize=8)
    ax.legend(loc="upper center", fontsize=7.5)
    ax.set_title("Same games, different rules")
    panel_letter(ax, "c", dx=-0.18)
    fig.tight_layout()
    save(fig, OUT, "fig01_rules")


def fig02_same_game():
    fig, axes = plt.subplots(2, 3, figsize=(9.4, 6.2))
    win, loss = 1.0, 2.0
    A = rps(win, loss)
    start = [0.36, 0.33, 0.31]
    cases = [
        ("replicator and Fermi rule", None, 60), ("best response", "br", 40),
        (r"logit, $\beta = 10$", pr.logit(10.0), 60), ("Smith", pr.smith, 120), ("Brown–von Neumann–Nash", pr.bnn, 400),
        (r"aspiration, $\alpha = 0$, $\omega = 2$", pr.aspiration(0.0, 2.0), 30)]
    for ax, (title, rho, t_end), s in zip(axes.flat, cases, "abcdef"):
        draw_simplex(ax, ("Rock", "Paper", "Scissors"), offset=0.11)
        if rho is None:
            _, X = trajectory(A, start, t_end, points=4000)
            simplex_orbit(ax, X, arrows=(0.25, 0.5))
        elif rho == "br":
            _, S = best_response_path(A, start, t_end)
            tri = np.vstack([shapley_triangle(win, loss), shapley_triangle(win, loss)[:1]])
            P = np.vstack([np.linspace(S[k], S[k + 1], 60) for k in range(len(S) - 1)])
            simplex_orbit(ax, P[:1400], arrows=(0.03, 0.5))
            xy = simplex_xy(tri)
            ax.plot(xy[:, 0], xy[:, 1], color=VERMILION, lw=1.8)
        else:
            _, X = pr.solve(rho, A, start, t_end, points=8000, max_step=0.05)
            simplex_orbit(ax, X[:6000], arrows=(0.05,))
            if title.startswith(("logit", "Smith", "Brown")):
                late = X[6000:]
                xy = simplex_xy(late)
                ax.plot(xy[:, 0], xy[:, 1], color=VERMILION, lw=1.8)
                print(f"  {title}: late minimum share {late.min():.3f}, maximum {late.max():.3f}")
            else:
                print(f"  {title}: final state {np.round(X[-1], 4)}")
        rest_point(ax, np.full(3, 1 / 3), stable=title.startswith("asp"))
        ax.set_title(title, loc="center", fontsize=9.5, pad=12)
        panel_letter(ax, s, dx=0.0, dy=1.0)
    fig.tight_layout(h_pad=1.2)
    save(fig, OUT, "fig02_same_game")


def fig03_aspiration():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    ax = axes[0]
    game = Game2x2(3, 0, 4, 1)
    a, b = np.array([game.S, game.R]), np.array([game.P, game.T])
    levels = np.linspace(-1, 6, 141)
    for omega, color in [(0.1, SKY), (1.0, BLUE), (5.0, VERMILION)]:
        ax.plot(levels, [stationary_share(a, b, v, omega)[0] for v in levels], color=color, label=rf"$\omega = {omega:g}$")
    for v, name in zip((game.S, game.P, game.R, game.T), "SPRT"):
        ax.axvline(v, color=GREY, lw=0.6, ls=":")
        ax.text(v, 0.625, f"${name}$", ha="center", color=GREY, fontsize=8.5)
    ax.set(xlabel=r"aspiration level $\alpha$", ylabel="share of cooperators", ylim=(-0.02, 0.86), xlim=(-1, 6),
           yticks=[0, 0.25, 0.5])
    ax.legend(loc="upper center", ncol=3, columnspacing=0.9)
    ax.set_title("Prisoner's Dilemma")
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[1]
    m = np.arange(1, 10)
    ax.plot(m, [critical_multiplier_imitation(10, k) for k in m], "s-", color=GREEN, ms=4, label="imitation")
    ax.plot(m, [critical_multiplier_aspiration(10, k) for k in m], "o-", color=VERMILION, ms=4, label="aspiration")
    print("  critical multipliers, aspiration:", [round(critical_multiplier_aspiration(10, k), 3) for k in m])
    ax.set(xlabel="threshold $m$ in a group of 10", ylabel="critical multiplier $r$", ylim=(0, 11), xticks=m)
    ax.legend(loc="upper right")
    ax.set_title("Threshold public goods")
    panel_letter(ax, "b", dx=-0.18)

    ax = axes[2]
    levels = np.linspace(0.1, 3.4, 23)
    coop, defect = [], []
    for v in levels:
        p = bush_mosteller((3, 0, 4, 1), v, 0.5, 600, 1500, seed=5)
        coop.append((p.min(axis=1) > 0.99).mean())
        defect.append((p.max(axis=1) < 0.01).mean())
    ax.plot(levels, coop, "o-", color=BLUE, ms=3.5, label="both cooperate")
    ax.plot(levels, defect, "s-", color=VERMILION, ms=3.5, label="both defect")
    for v, name in ((1, "P"), (3, "R")):
        ax.axvline(v, color=GREY, lw=0.6, ls=":")
        ax.text(v + 0.05, 1.08, f"${name}$", color=GREY, fontsize=8.5)
    ax.set(xlabel=r"aspiration level $\alpha$", ylabel="share of locked pairs", ylim=(-0.03, 1.45), yticks=[0, 0.5, 1])
    ax.legend(loc="upper right", ncol=2, columnspacing=0.9, fontsize=8)
    ax.set_title("Two reinforcement learners")
    panel_letter(ax, "c", dx=-0.18)
    fig.tight_layout()
    save(fig, OUT, "fig03_aspiration")


def twin_game(win: float, loss: float, handicap: float):
    A = np.zeros((4, 4))
    A[:3, :3] = rps(win, loss)
    A[:3, 3] = A[:3, 2]
    A[3] = A[2] - handicap
    return A


def fig04_dominated():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1), gridspec_kw={"width_ratios": [1, 1, 0.95]})
    x0 = [0.4, 0.3, 0.2, 0.1]
    A = twin_game(1, 2, 0.05)
    names = [("Rock", BLUE), ("Paper", ORANGE), ("Scissors", GREEN), ("twin (dominated)", VERMILION)]
    for ax, title, s in [(axes[0], "Replicator equation", "a"), (axes[1], "Smith dynamics", "b")]:
        if s == "a":
            t, X = trajectory(A, x0, 80, points=3000)
        else:
            t, X = pr.solve(pr.smith, A, x0, 80, points=3000, max_step=0.05)
        for k, (n, c) in enumerate(names):
            ax.plot(t, X[:, k], color=c, lw=1.8 if k == 3 else 0.9, label=n if s == "a" else None)
        ax.set(xlabel="time", ylabel="share", ylim=(-0.02, 1.32), yticks=[0, 0.5, 1], xlim=(0, 80))
        ax.set_title(title)
        panel_letter(ax, s, dx=-0.18)
    axes[0].legend(loc="upper center", ncol=2, fontsize=7.8, columnspacing=1.0)
    ax = axes[2]
    h = np.linspace(0, 0.6, 16)
    for rho, name, color, marker in [(pr.smith, "Smith", BLUE, "o"), (pr.bnn, "BNN", PURPLE, "s")]:
        share = []
        for v in h:
            _, X = pr.solve(rho, twin_game(1, 2, v), x0, 500, points=5000, max_step=0.1, rtol=1e-6)
            share.append(X[2500:, 3].mean())
        print(f"  {name}: mean share of the twin", np.round(share, 3))
        ax.plot(h, share, marker + "-", color=color, ms=3.5, lw=1.0, label=name)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlabel="handicap of the twin", ylabel="long-run share of the twin", ylim=(-0.01, 0.24))
    ax.legend(loc="upper right")
    ax.set_title("How much domination is tolerated")
    panel_letter(ax, "c", dx=-0.24)
    fig.tight_layout()
    save(fig, OUT, "fig04_dominated")


def fig05_agents():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
    game = EXAMPLES["chicken"]
    A = game.matrix()
    ax = axes[0]
    rho = pr.fermi(2.0)
    for N, color, seed in [(100, SKY, 3), (1000, ORANGE, 3), (10000, GREEN, 3)]:
        t, X = simulate(rho, A, [N // 10, N - N // 10], 20, seed=seed)
        ax.plot(t, X[:, 0], color=color, lw=0.9, label=f"$N = {N}$")
    t, Y = pr.solve(rho, A, [0.1, 0.9], 20)
    ax.plot(t, Y[:, 0], color="black", lw=1.4, label="mean dynamic")
    ax.set(xlabel="time", ylabel="share of cooperators", ylim=(0, 1.0), xlim=(0, 20))
    ax.legend(loc="upper left", ncol=2, fontsize=8, columnspacing=0.9)
    ax.set_title("Chicken, Fermi rule")
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[1]
    sizes = np.array([100, 300, 1000, 3000, 10000, 30000, 100000])
    for rho, name, color, marker in [(pr.fermi(2.0), "Fermi", BLUE, "o"), (pr.smith, "Smith", ORANGE, "s"),
                                     (pr.logit(3.0), "logit", GREEN, "^")]:
        err = []
        for N in sizes:
            diff = []
            for seed in range(16):
                t, X = simulate(rho, A, [N // 10, N - N // 10], 8, dt=0.01, seed=seed)
                _, Y = pr.solve(rho, A, X[0], 8, points=len(t))
                diff.append(np.abs(X[:, 0] - Y[:, 0]).max())
            err.append(np.mean(diff))
        slope = np.polyfit(np.log(sizes[:5]), np.log(err[:5]), 1)[0]
        print(f"  {name}: slope of log error against log N (N <= 10000) = {slope:.3f}")
        ax.loglog(sizes, err, marker + "-", color=color, ms=4, lw=1.0, label=name)
    ax.loglog(sizes, 1.1 / np.sqrt(sizes), color=GREY, ls="--", lw=1.0, label=r"$\propto N^{-1/2}$")
    ax.set(xlabel="population size $N$", ylabel="mean largest deviation")
    ax.legend(loc="lower left", fontsize=8)
    ax.set_title("Convergence to the mean dynamic")
    panel_letter(ax, "b", dx=-0.22)

    ax = axes[2]
    beta = np.linspace(0.2, 12, 400)
    for g, name, color in [(Game2x2(1, 0, 0, 1), "$h = 2x - 1$", BLUE), (Game2x2(1, 0, 0, 0.8), "$h = 1.8x - 0.8$", VERMILION)]:
        pts = [(b, x) for b in beta for x in logit_equilibria(g, b)]
        ax.plot(*zip(*pts), ".", ms=1.6, color=color)
        ax.plot([], [], color=color, label=name)
    ax.set(xlabel=r"inverse noise $\beta$", ylabel="logit equilibria $x$", ylim=(-0.03, 1.03), xlim=(0, 12))
    ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.30), fontsize=8)
    ax.set_title("Noise selects a convention")
    panel_letter(ax, "c", dx=-0.18)
    fig.tight_layout()
    save(fig, OUT, "fig05_agents")


FIGURES = [fig01_rules, fig02_same_game, fig03_aspiration, fig04_dominated, fig05_agents]

if __name__ == "__main__":
    run(FIGURES)
