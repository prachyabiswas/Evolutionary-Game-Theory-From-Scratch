"""Draw every figure used in the Module 06 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute)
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
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, panel_letter, run, save)
from finite.chains import fermi_process, moran  # noqa: E402
from finite.diffusion import fixation_diffusion, langevin, lifetime_exponents  # noqa: E402
from finite.fixation import absorption_times, constant_fitness, fixation_from, fixation_pair  # noqa: E402
from finite.mutation import (  # noqa: E402
    abundance, rare_mutation_chain, rare_mutation_distribution, repeated_pd_with_cost, stationary,
    three_strategy_stationary)
from finite.simulate import simulate  # noqa: E402

OUT = MODULE / "figures"
apply_style()

GAMES = {"Prisoner's Dilemma": (((1, -0.3), (1.3, 0)), VERMILION), "Chicken": (((1, 0.5), (1.5, 0)), BLUE),
         "Stag Hunt": (((1, -0.5), (0.5, 0)), GREEN), "Harmony": (((1, 0.3), (0.7, 0)), ORANGE)}


def fig01_fixation():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    ax = axes[0]
    r = np.linspace(0.5, 2, 301)
    for N, color in [(10, SKY), (100, BLUE)]:
        ax.plot(r, [constant_fitness(v, N) for v in r], color=color, label=f"$N = {N}$")
    ax.plot(r, np.maximum(0, 1 - 1 / r), color=GREY, ls="--", lw=1.0, label=r"$N \to \infty$")
    runs = 3000
    for v in (0.7, 1.0, 1.3, 1.6, 1.9):
        A = np.array([[np.log(v)] * 2, [0, 0]])
        wins = sum(simulate(A, [1, 9], 1.0, 0.0, steps=4000, seed=s)[2][0] == 10 for s in range(runs))
        ax.plot(v, wins / runs, "o", color=SKY, mec="black", mew=0.6, ms=5)
    ax.set(xlabel="relative fitness $r$ of the mutant", ylabel="fixation probability", xlim=(0.5, 2), ylim=(-0.01, 0.56))
    ax.legend(loc="upper left")
    ax.set_title("Constant fitness")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    x = np.linspace(0.02, 0.98, 97)
    N, beta = 400, 1e-4
    pairs = np.array([fixation_pair(((1 - v, 0), (0, v)), N, beta) for v in x])
    ax.plot(x, (N * pairs[:, 0] - 1) / (beta * N), color=BLUE, label="one $A$ among $B$")
    ax.plot(x, (N * pairs[:, 1] - 1) / (beta * N), color=VERMILION, label="one $B$ among $A$")
    ax.axhline(0, color=GREY, lw=0.8)
    for v, s in [(1 / 3, "1/3"), (0.5, "1/2"), (2 / 3, "2/3")]:
        ax.axvline(v, color=GREY, lw=0.8, ls=":")
        ax.text(v, -0.365, s, ha="center", fontsize=8, color=GREY)
    ax.set(xlabel="unstable equilibrium $x^*$", ylabel=r"$(N\rho - 1)/(\beta N)$", xlim=(0, 1), ylim=(-0.38, 0.32))
    ax.legend(loc="upper center", ncol=1)
    ax.set_title("Coordination, weak selection")
    panel_letter(ax, "b", dx=-0.24)

    ax = axes[2]
    N = 50
    beta = np.logspace(-3, 1, 81)
    for name, (M, color) in GAMES.items():
        ax.semilogx(beta, [fixation_pair(M, N, b)[0] for b in beta], color=color, label=name)
    ax.axhline(1 / N, color=GREY, lw=0.8, ls="--")
    ax.text(1.2e-3, 1 / N + 0.012, "$1/N$", color=GREY, fontsize=8.5)
    ax.set(xlabel=r"intensity of selection $\beta$", ylabel="fixation probability of one C", ylim=(-0.02, 0.62))
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title("$N = 50$")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig01_fixation")


def fig02_times():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    beta = 1.0
    ax = axes[0]
    sizes = np.unique(np.round(np.logspace(1, 3, 21)).astype(int))
    neutral = [absorption_times(*fermi_process(np.zeros((2, 2)), N, 0.0))[1] / N for N in sizes]
    ax.loglog(sizes, neutral, color=GREY, ls="--", label="neutral")
    rows = [("D in a PD", ((0, 1.3), (-0.3, 1)), VERMILION), ("C in Harmony", GAMES["Harmony"][0], ORANGE),
            ("C in Chicken", GAMES["Chicken"][0], BLUE), ("C in a Stag Hunt", GAMES["Stag Hunt"][0], GREEN)]
    for name, M, color in rows:
        t = np.array([absorption_times(*fermi_process(M, N, beta))[1] / N if N < 260 or "Chicken" not in name else np.nan
                      for N in sizes])
        ax.loglog(sizes, t, color=color, label=name)
        print(f"  {name}: time/N at N=100: {t[np.argmin(abs(sizes - 100))]:.1f}, at N=1000: {t[-1]:.1f}")
    ax.set(xlabel="population size $N$", ylabel="fixation time / $N$", ylim=(5, 1e9))
    ax.legend(loc="upper left", fontsize=7.8)
    ax.set_title("If the mutant takes over, how long?")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    M = ((1, 0.4), (1.6, 0))
    for N, color, seed in [(30, SKY, 4), (300, BLUE, 4)]:
        _, path, _ = simulate(M, [int(0.4 * N), N - int(0.4 * N)], beta, 0.0, steps=N * 1500, record=N, seed=seed)
        ax.plot(np.arange(len(path)), path[:, 0], color=color, lw=0.8, label=f"$N = {N}$")
        dead = np.nonzero(path[:, 0] == 0)[0]
        print(f"  Chicken N={N}: cooperators gone at", dead[0] if len(dead) else "never (within the run)")
    ax.axhline(0.4, color="black", lw=1.0, ls="--")
    ax.set(xlabel="time (steps / $N$)", ylabel="share of cooperators", ylim=(-0.02, 1.0), xlim=(0, 1500))
    ax.legend(loc="upper right")
    ax.set_title("Chicken: coexistence is temporary")
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    sizes = np.arange(20, 321, 20)
    for M, color in [(((1, 0.4), (1.6, 0)), BLUE), (((1, 0.25), (1.75, 0)), PURPLE), (((1, 0.5), (1.5, 0)), ORANGE)]:
        t = np.array([absorption_times(*fermi_process(M, N, beta))[0] for N in sizes])
        s = min(lifetime_exponents(M, beta))
        ax.semilogy(sizes, t / t[-1] * np.exp(s * sizes[-1]), "o", ms=3.5, color=color)
        ax.semilogy(sizes, np.exp(s * sizes), color=color, lw=1.0, label=f"$S = {s:.3f}$")
        print(f"  exponent {s:.4f}, measured {np.log(t[-1] / t[-4]) / (sizes[-1] - sizes[-4]):.4f}")
    ax.set(xlabel="population size $N$", ylabel="lifetime (rescaled)")
    ax.legend(loc="upper left")
    ax.set_title(r"Lifetime grows like $e^{SN}$")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig02_times")


def fig03_mutation():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
    N = 50
    ax = axes[0]
    i = np.arange(N + 1) / N
    for name, (M, color) in GAMES.items():
        ax.semilogy(i, stationary(M, N, 1.0, 0.01), color=color, label=name)
    ax.set(xlabel="share of cooperators", ylabel="stationary probability", ylim=(1e-8, 60))
    ax.legend(loc="upper center", ncol=2, fontsize=7.5, columnspacing=0.8)
    ax.set_title(r"$N = 50$, $\beta = 1$, $u = 0.01$")
    panel_letter(ax, "a", dx=-0.22)

    ax = axes[1]
    u = np.logspace(-4, 0, 60) * 0.5
    for M, color, name in [(((1, -0.5), (0.5, 0.3)), VERMILION, "$x^* = 0.62$"), (((1, -0.5), (0.5, 0)), GREY, "$x^* = 0.50$"),
                           (((1, -0.3), (0.5, 0)), BLUE, "$x^* = 0.38$")]:
        ax.semilogx(u, [abundance(M, N, 0.2, v) for v in u], color=color, label=name)
        ax.semilogx(u, [abundance(M, N, 0.02, v) for v in u], color=color, ls="--", lw=1.0)
    ax.set(xlabel="mutation rate $u$", ylabel="mean share of cooperators", ylim=(-0.03, 1.35), yticks=[0, 0.5, 1])
    ax.legend(loc="upper left", ncol=1, fontsize=8)
    ax.set_title("Stag Hunts: no crossing of 1/2")
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    M = GAMES["Prisoner's Dilemma"][0]
    for v, color in [(0.001, BLUE), (0.01, GREEN), (0.1, ORANGE), (0.4, VERMILION)]:
        beta = np.logspace(-2.5, 1, 60)
        ax.semilogx(beta, [abundance(M, N, b, v) for b in beta], color=color, label=f"$u = {v:g}$")
    ax.set(xlabel=r"intensity of selection $\beta$", ylabel="mean share of cooperators", ylim=(-0.02, 0.62), yticks=[0, 0.25, 0.5])
    ax.legend(loc="lower left", fontsize=8)
    ax.set_title("Prisoner's Dilemma")
    panel_letter(ax, "c", dx=-0.22)
    fig.tight_layout()
    save(fig, OUT, "fig03_mutation")


def fig04_cycle():
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.3), gridspec_kw={"width_ratios": [0.95, 1, 1.25]})
    A = repeated_pd_with_cost(10)
    N, beta = 100, 0.01
    names, colors = ["ALLC", "ALLD", "TFT"], [BLUE, VERMILION, GREEN]
    P = rare_mutation_chain(A, N, beta) * 2 * N            # fixation probabilities in units of 1/N
    p = rare_mutation_distribution(A, N, beta)
    print("  fixation probabilities times N:\n", np.round(P, 4), "\n  shares", np.round(p, 3))
    ax = axes[0]
    pos = np.array([[0.5, 0.87], [0.1, 0.13], [0.9, 0.13]])
    for i in range(3):
        for j in range(3):
            if i != j and P[i, j] > 1:
                a, b = pos[i], pos[j]
                d = (b - a) / np.linalg.norm(b - a)
                ax.annotate("", xy=b - 0.17 * d, xytext=a + 0.17 * d,
                            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.2, mutation_scale=13))
                out = (a + b) / 2 - np.array([0.5, 0.4])                # write the number outside the triangle
                mid = (a + b) / 2 + 0.13 * out / np.linalg.norm(out)
                ax.text(*mid, f"{P[i, j]:.1f}", ha="center", va="center", fontsize=9)
    for k in range(3):
        ax.plot(*pos[k], "o", ms=36, color=colors[k], alpha=0.9)
        ax.text(*pos[k], f"{names[k]}\n{100 * p[k]:.0f} %", ha="center", va="center", color="white", fontsize=8, fontweight="bold")
    ax.set(xlim=(-0.12, 1.12), ylim=(-0.1, 1.08))
    ax.axis("off")
    ax.set_title("Invasions above the neutral level")
    panel_letter(ax, "a", dx=-0.12)

    ax = axes[1]
    b = np.logspace(-4, -0.5, 60)
    S = np.array([rare_mutation_distribution(A, N, v) for v in b])
    for k in range(3):
        ax.semilogx(b, S[:, k], color=colors[k], label=names[k])
    for v in (0.0003, 0.001, 0.003, 0.01, 0.03, 0.1):
        exact = three_strategy_stationary(A, N, v, 1e-4)
        print(f"  beta={v}: exact with u = 0.0001 {np.round(exact, 3)}, rare-mutation limit {np.round(rare_mutation_distribution(A, N, v), 3)}")
        for k in range(3):
            ax.plot(v, exact[k], "o", color=colors[k], mec="black", mew=0.6, ms=4.5)
    ax.axhline(1 / 3, color=GREY, lw=0.7, ls=":")
    ax.set(xlabel=r"intensity of selection $\beta$", ylabel="share of time", ylim=(0, 1.0))
    ax.legend(loc="upper left")
    ax.set_title("$N = 100$, rare mutations")
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    _, path, _ = simulate(A, [0, 100, 0], beta, 1e-4, steps=30_000_000, record=5000, seed=12)
    t = np.arange(len(path)) * 5000 / N / 1000
    ax.stackplot(t, path.T, colors=colors, alpha=0.9)
    ax.set(xlabel="time (thousand generations)", ylabel="composition", xlim=(0, t[-1]), ylim=(0, 1))
    ax.set_title("One run: cycles of cooperation and defection")
    panel_letter(ax, "c", dx=-0.14)
    fig.tight_layout()
    save(fig, OUT, "fig04_cycle")


def fig05_diffusion():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.1))
    M, beta, x0 = ((1, 0.5), (1.5, 0)), 1.0, 0.1
    from scipy.integrate import solve_ivp
    from finite.diffusion import drift
    F = drift(M, beta)
    for ax, N, s in [(axes[0], 50, "a"), (axes[1], 2000, "b")]:
        for seed in range(6):
            _, path, _ = simulate(M, [int(x0 * N), N - int(x0 * N)], beta, 0.0, steps=40 * N, record=max(1, N // 10), seed=seed)
            ax.plot(np.arange(len(path)) / 10, path[:, 0], color=SKY, lw=0.8, label="population" if seed == 0 else None)
        sol = solve_ivp(lambda t, x: F(x), (0, 40), [x0], t_eval=np.linspace(0, 40, 300), rtol=1e-8)
        ax.plot(sol.t, sol.y[0], color="black", lw=1.4, label="mean dynamic")
        ax.set(xlabel="time (steps / $N$)", ylabel="share of cooperators", ylim=(-0.02, 1.0), xlim=(0, 40))
        ax.legend(loc="upper left")
        ax.set_title(f"Chicken, $N = {N}$")
        panel_letter(ax, s, dx=-0.2)
    ax = axes[2]
    M, N = GAMES["Stag Hunt"][0], 100
    x = np.arange(N + 1) / N
    for beta, color in [(0.1, SKY), (1.0, BLUE), (5.0, VERMILION)]:
        phi = fixation_from(*fermi_process(M, N, beta))
        ax.plot(x, phi, color=color, label=rf"$\beta = {beta:g}$")
        g = np.linspace(0, 1, 26)
        ax.plot(g, [fixation_diffusion(M, N, beta, v) for v in g], "o", ms=3, mfc="white", color=color)
    ax.plot([], [], "o", ms=3, mfc="white", color=GREY, label="diffusion")
    ax.set(xlabel="initial share of cooperators", ylabel="probability of all-C", ylim=(-0.02, 1.05))
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title("Stag Hunt, $N = 100$")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig05_diffusion")


FIGURES = [fig01_fixation, fig02_times, fig03_mutation, fig04_cycle, fig05_diffusion]

if __name__ == "__main__":
    run(FIGURES)
