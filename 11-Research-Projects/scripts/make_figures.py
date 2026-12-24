"""Draw every figure used in the Module 11 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute with the stored simulations)
    python scripts/make_figures.py fig03      # only figures whose name contains "fig03"

Long simulations are stored in ``data/``. Delete a file there to run it again (about 45 minutes for all).
"""

from __future__ import annotations

import csv
import pathlib
import sys

MODULE = pathlib.Path(__file__).resolve().parents[1]
ROOT = MODULE.parent
sys.path[:0] = [str(ROOT / "common"), str(MODULE / "src")] + [
    str(p) for p in sorted(ROOT.glob("[01][0-9]-*/src")) if p.parent != MODULE]

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, cached, panel_letter, run, save)
from finite.chains import fermi_process  # noqa: E402
from foundations.games import Game2x2  # noqa: E402
from projects import delay, exploration, rules, stats  # noqa: E402
from spatial import networks, simulate  # noqa: E402

OUT, DATA = MODULE / "figures", MODULE / "data"
SNOW = Game2x2(R=2, S=1, T=3, P=0)
apply_style()


# ----------------------------------------------------------------------
def fig01_statistics():
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 3.7), gridspec_kw={"wspace": 0.32})

    def runs():
        graph, out = networks.square_lattice(60), []
        for s in range(40):
            start = (np.random.default_rng(s).random(3600) < 0.5).astype(int)
            out.append(simulate.imitation(graph, [[1, 0], [1.02, 0]], start, K=0.1, sweeps=6000, seed=s)[0][:, 0])
        return {"path": np.array(out)}

    path = cached(DATA, "lattice_series", runs)["path"]
    ax = axes[0]
    cut = stats.warm_up(path[0])
    ax.plot(path[0], color=BLUE, lw=0.7)
    ax.axvspan(0, cut, color=VERMILION, alpha=0.2, lw=0)
    ax.axhline(path[:, 1000:].mean(), color="black", lw=0.9, ls="--")
    ax.set(xlabel="sweeps", ylabel="share of cooperators", xlim=(0, 1500), ylim=(0.15, 0.6))
    ax.set_title("One run and its warm-up")
    panel_letter(ax, "a")

    ax = axes[1]
    x = path[:, 1000:]
    lags = np.arange(0, 400, 4)
    rho = np.mean([[np.mean((v[: len(v) - k] - v.mean()) * (v[k:] - v.mean())) / v.var() for k in lags] for v in x], axis=0)
    ax.plot(lags, rho, color=BLUE)
    ax.axhline(0, color="black", lw=0.7)
    tau = np.mean([stats.autocorrelation_time(v) for v in x])
    ax.text(0.95, 0.9, rf"correlation time $\approx$ {tau:.0f} sweeps", transform=ax.transAxes, ha="right")
    ax.set(xlabel="lag (sweeps)", ylabel="autocorrelation", xlim=(0, 396))
    ax.set_title("Neighbouring sweeps are not independent")
    panel_letter(ax, "b")

    ax = axes[2]
    truth = x.mean()
    for k, (label, colour) in enumerate((("every sweep counted\nas independent", VERMILION), ("correlation taken\ninto account", BLUE))):
        hit = 0
        for i, v in enumerate(x[:20]):
            m, h = stats.mean_ci(v)
            if k == 0:
                h = 1.96 * v.std(ddof=1) / np.sqrt(len(v))
            inside = abs(m - truth) <= h
            hit += inside
            y = i + 24 * k
            ax.plot([m - h, m + h], [y, y], color=colour if inside else GREY, lw=1.4)
            ax.plot(m, y, ".", color=colour if inside else GREY, ms=4)
        ax.text(1.02, (10 + 24 * k) / 44, f"{label}\n{hit} of 20", color=colour, va="center", fontsize=8.5, transform=ax.transAxes)
    ax.axvline(truth, color="black", lw=0.9, ls="--")
    ax.set(xlabel="estimated share of cooperators", yticks=[], ylim=(-1, 44))
    ax.set_title("95% intervals from 20 runs")
    panel_letter(ax, "c", dx=-0.06)
    save(fig, OUT, "fig01_statistics")


# ----------------------------------------------------------------------
def fig02_reproductions():
    with open(DATA / "reproductions.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if float(r["published_value"]) > 0][::-1]
    fig, ax = plt.subplots(figsize=(8.6, 7.6))
    kinds = {"exact": (BLUE, "o", "exact calculation"), "simulation": (GREEN, "s", "simulation"), "stored": (ORANGE, "D", "long simulation, stored")}
    for y, r in enumerate(rows):
        published, ours, tolerance = (float(r[k]) for k in ("published_value", "our_value", "tolerance"))
        colour, marker, _ = kinds[r["kind"]]
        ax.plot([-100 * tolerance, 100 * tolerance], [y, y], color=GREY, lw=5, alpha=0.35, solid_capstyle="butt")
        agrees = r["agrees"] == "True"
        ax.plot(100 * (ours / published - 1), y, marker, color=colour if agrees else VERMILION, ms=6)
        for x, value in ((1.02, published), (1.14, ours)):
            text = f"{value:,.0f}" if value > 1000 else f"{value:.4g}"
            ax.text(x, y, text, transform=ax.get_yaxis_transform(), va="center", fontsize=8.5)
    for x, word in ((1.02, "published"), (1.14, "ours")):
        ax.text(x, len(rows), word, transform=ax.get_yaxis_transform(), va="center", fontsize=8.5, fontweight="bold")
    for colour, marker, label in kinds.values():
        ax.plot([], [], marker, color=colour, label=label)
    ax.plot([], [], "o", color=VERMILION, label="outside the tolerance")
    ax.plot([], [], color=GREY, lw=5, alpha=0.35, label="tolerance")
    ax.axvline(0, color="black", lw=0.7)
    ax.set_xscale("symlog", linthresh=0.1, linscale=0.6)
    ax.set(yticks=range(len(rows)), xlim=(-30, 30), ylim=(-0.7, len(rows) + 0.6), xlabel="deviation from the published value (%)",
           xticks=(-10, -1, -0.1, 0, 0.1, 1, 10), xticklabels=("-10", "-1", "-0.1", "0", "0.1", "1", "10"))
    ax.set_yticklabels([f"{r['short']} ({r['source']})" for r in rows], fontsize=8.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.08), fontsize=8.5, ncol=3)
    save(fig, OUT, "fig02_reproductions")


# ----------------------------------------------------------------------
def _planes():
    grid = np.linspace(-1, 1, 21)
    out = {"grid": grid}
    for rule in rules.RULES:
        out[f"{rule}_lattice"] = rules.plane(rule, grid)
        out[f"{rule}_mixed"] = np.array([[rules.mixed_state(rule, g, r) for g in grid] for r in grid])
    return out


def _noise_scan():
    grid, noises = np.linspace(-1, 1, 11), np.array([0.03, 0.1, 0.3, 1.0])
    effect = np.empty((3, len(noises)))
    for i, rule in enumerate(rules.RULES):
        for j, K in enumerate(noises):
            fixed = rules.plane(rule, grid, K=float(K))
            mixed = np.array([[rules.mixed_state(rule, g, r, K=float(K)) for g in grid] for r in grid])
            effect[i, j] = np.abs(fixed - mixed).mean()
    return {"noises": noises, "effect": effect}


def _ising_scan():
    d = np.arange(0.2, 0.61, 0.025)
    share = [rules.cooperation("learning", -v, v, K=0.1, L=100, sweeps=5000, keep=4000, start=1.0, seed=7) for v in d]
    mixed = [rules.mixed_state("learning", -v, v, K=0.1, start=0.9, t_end=2000) for v in d]
    return {"d": d, "share": np.array(share), "mixed": np.array(mixed)}


def fig03_rules():
    data = cached(DATA, "rule_planes", _planes)
    scan = cached(DATA, "rule_noise", _noise_scan)
    ising = cached(DATA, "rule_ising", _ising_scan)
    fig = plt.figure(figsize=(14.6, 6.8))
    gs = fig.add_gridspec(2, 6, width_ratios=[1, 1, 1, 0.05, 0.3, 1.15], wspace=0.28, hspace=0.42)
    names = {"imitation": "Imitation", "aspiration": "Aspiration", "learning": "Softmax learning"}
    for row in range(2):
        for col, rule in enumerate(rules.RULES):
            fixed, mixed = data[f"{rule}_lattice"], data[f"{rule}_mixed"]
            Z, cmap, lim = (fixed, "viridis", (0, 1)) if row == 0 else (fixed - mixed, "RdBu", (-1, 1))
            ax = fig.add_subplot(gs[row, col])
            im = ax.imshow(Z, origin="lower", extent=(-1.05, 1.05, -1.05, 1.05), cmap=cmap, vmin=lim[0], vmax=lim[1])
            ax.axhline(0, color="white" if row == 0 else GREY, lw=0.7)
            ax.axvline(0, color="white" if row == 0 else GREY, lw=0.7)
            ax.set(xlabel="$D_g'$", ylabel="$D_r'$" if col == 0 else "", xticks=(-1, 0, 1), yticks=(-1, 0, 1))
            ax.set_title(f"{names[rule]}, lattice" if row == 0 else "lattice minus mixed", fontsize=11)
            panel_letter(ax, "abcdef"[3 * row + col], dx=-0.16)
        fig.colorbar(im, cax=fig.add_subplot(gs[row, 3]), label="share of cooperators" if row == 0 else "difference")
    ax = fig.add_subplot(gs[0, 5])
    for i, (rule, colour) in enumerate(zip(rules.RULES, (VERMILION, GREEN, BLUE))):
        ax.semilogx(scan["noises"], scan["effect"][i], "o-", ms=4.5, color=colour, label=names[rule])
    ax.set(xlabel="noise $K$", ylabel="mean effect of the lattice", ylim=(0, 0.125))
    ax.set_title("How much does structure matter?", fontsize=11)
    ax.legend(fontsize=8, loc="upper right")
    panel_letter(ax, "g", dx=-0.2)
    ax = fig.add_subplot(gs[1, 5])
    fine = np.linspace(0.2, 0.6, 801)
    ax.plot(fine, [rules.ising_share(v, 0.1) for v in fine], color="black", lw=1.2, label="exact, lattice")
    ax.plot(ising["d"], ising["share"], "o", ms=5, color=BLUE, label="simulation, lattice")
    ax.plot(ising["d"], ising["mixed"], "--", color=ORANGE, label="mixed population")
    ax.set(xlabel="$d$ in the game $-D_g'=D_r'=d$", ylabel="share of cooperators", xlim=(0.2, 0.6), ylim=(0.45, 1.02))
    ax.set_title("Softmax learning, exact check", fontsize=11)
    ax.legend(fontsize=8, loc="lower right")
    panel_letter(ax, "h", dx=-0.2)
    save(fig, OUT, "fig03_rules")


# ----------------------------------------------------------------------
def fig04_delay():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    beta = 1.0
    limit = delay.critical_delay(delay.feedback(SNOW, beta)[1])
    ax = axes[0, 0]
    for tau, colour, shift in ((0.0, BLUE, 0), (5.0, GREEN, 0), (8.0, VERMILION, 0)):
        x, _ = delay.population(SNOW, beta, tau, 400, 300, seed=5)
        ax.plot(np.arange(len(x)), x, color=colour, lw=1, label=rf"$\tau={tau:g}$")
    ax.set(xlabel="sweeps", ylabel="share of cooperators", ylim=(0, 1), xlim=(0, 300))
    ax.set_title("400 players, Snowdrift game")
    ax.legend(loc="upper left", ncol=3, columnspacing=1, handlelength=1.4)
    panel_letter(ax, "a")

    ax = axes[0, 1]
    taus = np.array([0, 1, 2, 3, 4, 4.5, 5, 5.5])

    def variances():
        out = {}
        for N in (100, 400):
            for mu in (0.0, 0.05):
                v = []
                for tau in taus:
                    w = []
                    for s in range(12):
                        x, _ = delay.population(SNOW, beta, float(tau), N, 12_000, mu, seed=100 + s)
                        w.append(x[1000:].var() if len(x) > 6000 else np.nan)
                    v.append(np.nanmean(w) * N)
                out[f"v{N}_{int(100 * mu)}"] = np.array(v)
        return out

    var = cached(DATA, "delay_variance", variances)
    fine = np.linspace(0, 6.2, 300)
    for mu, colour in ((0.0, BLUE), (0.05, ORANGE)):
        ax.semilogy(fine, [delay.predicted_variance(SNOW, beta, t, 1, mu) for t in fine], color=colour, label=rf"theory, $\mu={mu:g}$")
        for N, marker in ((100, "o"), (400, "s")):
            ax.semilogy(taus, var[f"v{N}_{int(100 * mu)}"], marker, ms=5, mfc="white" if N == 100 else colour, mec=colour)
    ax.plot([], [], "o", mfc="white", mec="black", ms=5, label="$N=100$")
    ax.plot([], [], "s", color="black", ms=5, label="$N=400$")
    ax.axvline(limit, color=VERMILION, lw=1, ls="--")
    ax.set(xlabel=r"delay $\tau$ (sweeps)", ylabel=r"$N\cdot$ variance", xlim=(-0.2, 6.6), ylim=(0.3, 30))
    ax.set_title("Old news amplifies noise")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "b")

    sizes = (400, 1600)
    grid = np.round(np.arange(0, 1.61, 0.1), 2)

    def spreads():
        out = np.full((len(sizes), len(grid)), np.nan)
        for i, N in enumerate(sizes):
            for j, f in enumerate(grid):
                w = []
                for s in range(6):
                    x, end = delay.population(SNOW, beta, float(f * limit), N, 6000, seed=300 + s)
                    x = x[1000:] if np.isinf(end) else x[1000 : max(1000, int(end) - 50)]
                    if len(x) > 1000:
                        w.append(x.std())
                out[i, j] = np.mean(w) if w else np.nan
        return {"delay": grid, "sizes": np.array(sizes), "spread": out}

    spread = cached(DATA, "delay_cycle", spreads)["spread"]
    ax = axes[1, 0]
    below, above = np.linspace(0, 0.995, 200), np.linspace(1.0005, 1.6, 60)
    for i, (N, colour, marker) in enumerate(((400, GREEN, "o"), (1600, PURPLE, "s"))):
        ax.plot(below, [np.sqrt(delay.predicted_variance(SNOW, beta, f * limit, N)) for f in below], color=colour, lw=1.1)
        ax.plot(grid, spread[i], marker, ms=5, color=colour, label=f"$N={N}$")
    ax.plot(above, [delay.cycle(SNOW, beta, f * limit)[1][:-1].std() for f in above], color="black", lw=1.4, label="infinite population")
    ax.axvline(1, color=VERMILION, lw=1, ls="--")
    ax.set(xlabel=r"delay in units of $\tau_c$", ylabel="standard deviation of the share", ylim=(0, 0.38), xlim=(-0.03, 1.63))
    ax.set_title("From amplified noise to a cycle")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "c")

    fractions = np.array([0.0, 0.25, 0.5, 0.75, 1.0, 1.5])
    numbers = np.array([10, 14, 20, 28, 40, 56, 80, 112, 160])

    def lives():
        out = np.full((len(fractions), len(numbers)), np.nan)
        for i, f in enumerate(fractions):
            for j, N in enumerate(numbers):
                if f == 0:
                    out[i, j] = _exact_life(int(N), beta)
                    continue
                out[i, j] = delay.lifetimes(SNOW, beta, float(f * limit), int(N), 200, 400_000, seed=1000 * i + j).mean()
                if out[i, j] > 40_000:
                    break
        return {"life": out}

    life = cached(DATA, "delay_lifetimes", lives)["life"]
    ax = axes[1, 1]
    for i, (f, colour) in enumerate(zip(fractions, (BLUE, SKY, GREEN, ORANGE, VERMILION, PURPLE))):
        ok = np.isfinite(life[i]) & (life[i] < 1e7)
        ax.semilogy(numbers[ok], life[i][ok], "o-", ms=4.5, color=colour, label=rf"$\tau={f:g}\,\tau_c$" if f else r"$\tau=0$")
    ax.set(xlabel="population size $N$", ylabel="sweeps until one strategy is lost", ylim=(5, 3e9))
    ax.set_title("Old news shortens coexistence")
    ax.legend(loc="upper right", fontsize=8, ncol=3, columnspacing=1, handlelength=1.4)
    panel_letter(ax, "d")
    save(fig, OUT, "fig04_delay")


def _exact_life(N: int, beta: float) -> float:
    """Mean time to absorption (sweeps) from the middle without delay, from the exact chain."""
    plus, minus = fermi_process(SNOW.matrix(), N, beta)
    up, down = np.asarray(plus)[1:N], np.asarray(minus)[1:N]
    M = np.diag(up + down) - np.diag(up[:-1], 1) - np.diag(down[1:], -1)
    return float(np.linalg.solve(M, np.ones(N - 1))[N // 2 - 1] / N)


# ----------------------------------------------------------------------
def fig05_exploration():
    bs = np.linspace(1.0, 2.0, 11)
    mus = np.array([1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1])
    shown = (1e-3, 1e-2, 1e-1)
    kinds = ("loner", "defector", None)

    def shares(third, seeds):
        return np.array([[np.mean([exploration.late_mean(exploration.lattice(float(b), float(mu), third=third, sweeps=2500, seed=s))
                                   for s in seeds], axis=0) for b in bs] for mu in mus])

    def scan():
        return {"voluntary": shares("loner", (1, 2)), "control": shares("defector", (1, 2)), "two": shares(None, (1,))}

    def pay():
        return {"pay": np.array([[[exploration.welfare(float(b), mu, seed=s) for s in range(1, 7)] for b in bs] for mu in shown])}

    def mixed():
        return {name: np.array([[exploration.late_mean(exploration.mixed_population(float(b), float(mu), third=third)) for b in bs] for mu in mus])
                for name, third in zip(("voluntary", "control", "two"), kinds)}

    grid, mix, pays = (cached(DATA, name, f) for name, f in
                       (("exploration_lattice", scan), ("exploration_mixed", mixed), ("exploration_payoff", pay)))
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.32, "hspace": 0.42})
    ax = axes[0, 0]
    for mu, style in ((1e-3, "-"), (1e-1, ":")):
        i = int(np.argmin(np.abs(mus - mu)))
        for k, colour in enumerate((BLUE, VERMILION, GREEN)):
            ax.plot(bs, grid["voluntary"][i, :, k], "o" + style, ms=3.5, color=colour)
    for name, colour in (("cooperators", BLUE), ("defectors", VERMILION), ("loners", GREEN)):
        ax.plot([], [], color=colour, label=name)
    ax.plot([], [], "-", color="black", label=r"$\mu=0.001$")
    ax.plot([], [], ":", color="black", label=r"$\mu=0.1$")
    ax.set(xlabel="temptation $b$", ylabel="share on the lattice", ylim=(0, 0.8), xlim=(1, 2))
    ax.set_title("Voluntary participation in space")
    ax.legend(loc="upper left", fontsize=8, ncol=2)
    panel_letter(ax, "a")

    ax = axes[0, 1]
    j = int(np.argmin(np.abs(bs - 1.3)))
    for Z, name, colour, style, label in (
            (grid, "voluntary", BLUE, "o-", "lattice, voluntary"), (grid, "control", VERMILION, "o-", "lattice, compulsory, equal supply"),
            (grid, "two", ORANGE, "^:", "lattice, compulsory, two strategies"),
            (mix, "voluntary", BLUE, "s--", "mixed, voluntary"), (mix, "control", VERMILION, "s--", "mixed, compulsory, equal supply")):
        ax.semilogx(mus, Z[name][:, j, 0], style, ms=4.5, color=colour, label=label, mfc="white" if "--" in style else colour, lw=1.3)
    ax.set(xlabel=r"exploration $\mu$", ylabel="share of cooperators", ylim=(-0.01, 0.62))
    ax.set_title("Exploration at $b=1.3$")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "b")

    ax = axes[1, 0]
    gain = grid["voluntary"][:, :, 0] - grid["control"][:, :, 0]
    edges = np.append(3e-5, np.append(np.sqrt(mus[1:] * mus[:-1]), 0.6))
    im = ax.pcolormesh(np.append(bs - 0.05, bs[-1] + 0.05), edges, gain, cmap="RdBu", vmin=-0.35, vmax=0.35)
    ax.set_yscale("log")
    fig.colorbar(im, ax=ax, label="cooperators gained")
    ax.set(xlabel="temptation $b$", ylabel=r"exploration $\mu$")
    ax.set_title("Gain from the freedom not to play")
    panel_letter(ax, "c")

    ax = axes[1, 1]
    for i, (mu, colour) in enumerate(zip(shown, (BLUE, GREEN, ORANGE))):
        middle, half = zip(*(stats.replicate_ci(v) for v in pays["pay"][i]))
        ax.errorbar(bs, middle, yerr=half, fmt="o-", ms=4, color=colour, capsize=2.5, lw=1.3, label=rf"$\mu={mu:g}$")
    ax.axhline(0.3, color="black", lw=0.9, ls="--")
    ax.text(1.98, 0.305, r"payoff $\sigma$ of a loner", fontsize=8.5, va="bottom", ha="right")
    ax.set(xlabel="temptation $b$", ylabel="mean payoff per meeting", xlim=(0.98, 2.02), ylim=(0.28, 0.68))
    ax.set_title("What the population earns")
    ax.legend()
    panel_letter(ax, "d")
    save(fig, OUT, "fig05_exploration")


FIGURES = [fig01_statistics, fig02_reproductions, fig03_rules, fig04_delay, fig05_exploration]

if __name__ == "__main__":
    run(FIGURES)
