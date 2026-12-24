"""Draw every figure used in the Module 08 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute with the stored simulations)
    python scripts/make_figures.py fig02      # only figures whose name contains "fig02"

Long simulations are stored in ``data/``. Delete a file there to run it again (about 25 minutes for all).
"""

from __future__ import annotations

import pathlib
import sys

MODULE = pathlib.Path(__file__).resolve().parents[1]
ROOT = MODULE.parent
sys.path[:0] = [str(ROOT / "common"), str(MODULE / "src"), str(ROOT / "01-Mathematical-Foundations" / "src"),
                str(ROOT / "04-Replicator-Dynamics" / "src")]

import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, cached, panel_letter, run, save)
from foundations import graphs as fg  # noqa: E402
from foundations.games import Game2x2  # noqa: E402
from replicator.twostrategy import final_cooperation  # noqa: E402
from spatial import exact, lattice, networks, pair, simulate, weak  # noqa: E402

OUT, DATA = MODULE / "figures", MODULE / "data"
apply_style()
STATES = ListedColormap([VERMILION, BLUE])           # defectors, cooperators


def step(W):
    return W / W.sum(axis=1, keepdims=True)


# ----------------------------------------------------------------------
def fig01_amplifiers():
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw={"wspace": 0.28})
    ax = axes[0]
    N, r = 10, np.linspace(0.5, 2.5, 81)
    well = (1 - 1 / np.where(r == 1, 1.0000001, r)) / (1 - np.where(r == 1, 1.0000001, r) ** -N)
    star, cycle = fg.star_graph(N - 1), fg.cycle_graph(N)
    for W, process, colour, label in ((star, "bd", GREEN, "star, birth-death"), (star, "db", VERMILION, "star, death-birth"),
                                      (cycle, "db", ORANGE, "cycle, death-birth")):
        ax.plot(r, [exact.mean_fixation(W, exact.constant_fitness(N, x), process) for x in r], color=colour, label=label)
    ax.plot(r, well, color="black", lw=1.4, label="Moran process")
    ax.plot(r[::8], [exact.mean_fixation(cycle, exact.constant_fitness(N, x), "bd") for x in r[::8]], "o", ms=4.5,
            mfc="white", mec="black", label="cycle, birth-death")
    ax.axvline(1, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="fitness $r$ of the mutant", ylabel="fixation probability", xlim=(0.5, 2.5), ylim=(0, None))
    ax.set_title("One mutant in a population of 10")
    ax.legend(loc="upper left")
    panel_letter(ax, "a")

    ax = axes[1]
    kinds = [("amplifier", GREEN), ("equivalent", GREY), ("neither", ORANGE), ("suppressor", VERMILION)]

    def count():
        table = np.zeros((4, 2, 4))
        for i, n in enumerate((4, 5, 6, 7)):
            for j, process in enumerate(("bd", "db")):
                found = [exact.classify_graph(W, process) for W in networks.connected_graphs(n)]
                table[i, j] = [found.count(k) for k, _ in kinds]
        return {"table": table}

    table = cached(DATA, "graph_classes", count)["table"]
    for i, n in enumerate((4, 5, 6, 7)):
        for j in range(2):
            x, base = i * 2.6 + j, 0.0
            share = table[i, j] / table[i, j].sum()
            for value, (name, colour) in zip(share, kinds):
                ax.bar(x, value, 0.86, bottom=base, color=colour, label=name if i == j == 0 else None)
                base += value
            ax.text(x, 1.02, ("Bd", "dB")[j], ha="center", fontsize=8.5)
    ax.set_xticks([i * 2.6 + 0.5 for i in range(4)],
                  [f"$N={n}$\n({int(table[i, 0].sum())})" for i, n in enumerate((4, 5, 6, 7))])
    ax.set(xlabel="nodes (number of graphs)", ylabel="share of all connected graphs", ylim=(0, 1.1), xlim=(-0.7, 13.6))
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.legend(loc="center right", fontsize=8.5, handlelength=1.0)
    ax.set_title("Every small graph, classified exactly", pad=10)
    panel_letter(ax, "b")
    save(fig, OUT, "fig01_amplifiers")


# ----------------------------------------------------------------------
def mixed_direction(k, N, share, seed):
    """Random k-regular network in which a share of the edges is one-way, half of them inward at every node."""
    rng = np.random.default_rng(seed)
    one = int(round(share * k / 2)) * 2
    D = np.zeros((N, N))
    if one:
        for a, b in nx.eulerian_circuit(nx.random_regular_graph(one, N, seed=seed)) if one > 2 else _euler(one, N, seed):
            D[a, b] = 1
    if k - one:
        for trial in range(200):
            G = nx.random_regular_graph(k - one, N, seed=int(rng.integers(1 << 30)))
            M = nx.to_numpy_array(G, nodelist=range(N))
            if not ((M > 0) & ((D + D.T) > 0)).any():
                break
        else:                                          # large k: resolve overlaps by swapping edges
            M = _separate(M, D, rng)
        D = D + M
    return D


def _euler(one, N, seed):
    G = nx.random_regular_graph(one, N, seed=seed)
    for part in nx.connected_components(G):
        yield from nx.eulerian_circuit(G.subgraph(part))


def _separate(M, D, rng):
    """Swap edges of M until it shares none with D (degrees are kept)."""
    taken = (D + D.T) > 0
    for _ in range(100000):
        bad = np.argwhere(np.triu((M > 0) & taken))
        if len(bad) == 0:
            return M
        a, b = bad[rng.integers(len(bad))]
        edges = np.argwhere(np.triu(M > 0))
        c, d = edges[rng.integers(len(edges))]
        if len({a, b, c, d}) == 4 and not (M[a, d] or M[c, b] or taken[a, d] or taken[c, b]):
            M[a, b] = M[b, a] = M[c, d] = M[d, c] = 0
            M[a, d] = M[d, a] = M[c, b] = M[b, c] = 1
    raise RuntimeError("no graph without overlaps found")


def fig02_regular_graphs():
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.5), gridspec_kw={"wspace": 0.42})
    ax = axes[0]
    ks = np.arange(2, 13)
    ax.plot(ks, ks, color=BLUE, label="death-birth, large $N$: $k$")
    ax.plot(ks, ks + 2, color=ORANGE, label="imitation, large $N$: $k+2$")
    ax.plot(ks, [fg.transitive_benefit_cost(60, k) for k in ks], color=BLUE, ls="--", label="death-birth, $N=60$")
    dots = [weak.critical_ratio(step(W), W / k, np.ones(60)) for k in (2, 3, 4, 6, 8, 10)
            for W in [nx.to_numpy_array(nx.random_regular_graph(k, 60, seed=1)) if k > 2 else fg.cycle_graph(60)]]
    ax.plot((2, 3, 4, 6, 8, 10), dots, "o", ms=4.5, color=BLUE, label="random graphs, exact")
    ax.set(xlabel="number of neighbours $k$", ylabel="critical $b/c$", xlim=(2, 12), ylim=(0, 20), xticks=[2, 4, 6, 8, 10, 12])
    ax.set_title("Cooperation on regular graphs")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[1]
    us = np.linspace(0.001, 0.5, 100)
    for k, colour in ((3, GREEN), (4, BLUE), (6, PURPLE)):
        ax.plot(us, [weak.critical_ratio_from_identity(weak.tree_identity(k, u), k, u) for u in us], color=colour)
        W = nx.to_numpy_array(nx.random_regular_graph(k, 600, seed=2))
        u_dots = np.array([0.05, 0.15, 0.25, 0.35, 0.45])
        q = [weak.identity_by_descent(W, u)[W > 0].mean() for u in u_dots]
        ax.plot(u_dots, [weak.critical_ratio_from_identity(a, k, u) for a, u in zip(q, u_dots)], "o", ms=4, color=colour)
        ax.text(0.505, weak.critical_ratio_from_identity(weak.tree_identity(k, 0.5), k, 0.5), f"$k={k}$", color=colour,
                va="center")
    ax.set(xlabel="mutation probability $u$", ylabel="critical $b/c$", xlim=(0, 0.5), ylim=(0, None))
    ax.set_title("Mutation makes cooperation harder")
    panel_letter(ax, "b", dx=-0.18)

    ax = axes[2]
    k, N, shares = 10, 300, np.arange(0, 1.01, 0.2)

    def scan():
        out = np.array([[[weak.directed_critical_ratio(mixed_direction(k, N, p, s), mode) for s in range(3)]
                         for p in shares] for mode in ("downstream", "upstream")])
        return {"ratio": out}

    ratio = cached(DATA, "one_way_edges", scan)["ratio"].mean(axis=2)
    p = np.linspace(0, 1, 200)
    ax.plot(p, (2 - p) ** 2 / (4 - 3 * p), color="black", label="large $k$ and $N$ (Su et al.)")
    ax.plot(shares, ratio[0] / k, "o-", ms=4.5, lw=0.8, color=BLUE, label="downstream, $k=10$, $N=300$")
    ax.plot(shares, ratio[1] / k, "s-", ms=4.5, lw=0.8, color=VERMILION, label="upstream")
    ax.axvline(2 / 3, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="share $p$ of one-way edges", ylabel="critical $b/c$ divided by $k$", xlim=(-0.02, 1.02), ylim=(0.8, 1.4))
    ax.set_title("Some one-way edges help")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "c", dx=-0.2)
    save(fig, OUT, "fig02_regular_graphs")


# ----------------------------------------------------------------------
def fig03_social_goods():
    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.5), gridspec_kw={"wspace": 0.34, "width_ratios": [1, 1, 1]})
    kinds = [("pp", "both per\nneighbour", BLUE), ("ff", "both\nfixed", ORANGE), ("pf", "benefit per\nneighbour", GREEN)]

    def scan():
        out = {}
        for kind, _, _ in kinds:
            out[kind] = np.array([weak.critical_ratio(step(W), *weak.social_good(W, kind)) for s in range(100)
                                  for W in [nx.to_numpy_array(nx.barabasi_albert_graph(100, 2, seed=s))]])
        return out

    ratios = cached(DATA, "social_goods", scan)
    ax = axes[0]
    rng = np.random.default_rng(0)
    for x, (kind, label, colour) in enumerate(kinds):
        v = ratios[kind]
        ax.plot(x + rng.uniform(-0.2, 0.2, len(v)), v, "o", ms=3, color=colour, alpha=0.6, mew=0)
        ax.plot([x - 0.3, x + 0.3], [np.median(v)] * 2, color="black", lw=1.6)
    ax.axhline(1, color=GREY, lw=0.9, ls="--")
    ax.text(2.45, 1.08, "$b = c$", color=GREY, ha="right", va="bottom", fontsize=8.5)
    ax.set_xticks(range(3), [k[1] for k in kinds])
    ax.set(ylabel="critical $b/c$", ylim=(0, 7), xlim=(-0.5, 2.5))
    ax.set_title("Three kinds of social goods")
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[1]
    W = fg.double_star(10)
    ratio = weak.critical_ratio(step(W), *weak.social_good(W, "ff"))
    for good, colour, label in (("ff", ORANGE, "both fixed"), ("pp", BLUE, "both per neighbour")):
        r = weak.critical_ratio(step(W), *weak.social_good(W, good))
        pay = np.sort(weak.payoffs_all_producers(W, good, 1.2 * r, 1.0))[::-1]
        ax.plot(np.arange(1, 23), pay, "o-", ms=4, lw=0.8, color=colour, label=f"{label}, $b/c={1.2 * r:.2f}$")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlabel="players, richest first", ylabel="payoff when all produce", xlim=(0, 23))
    ax.set_title("Wealth on two joined stars")
    ax.legend(loc="upper right", bbox_to_anchor=(1.03, 0.66), fontsize=8, handlelength=1.2)
    panel_letter(ax, "b", dx=-0.18)

    ax = axes[2]
    leaves = np.array([2, 3, 5, 8, 12, 20, 35, 60])
    for good, colour, label in (("pp", BLUE, "both per neighbour"), ("ff", ORANGE, "both fixed")):
        ax.plot(leaves, [weak.critical_ratio(step(W), *weak.social_good(W, good)) for n in leaves for W in [fg.double_star(n)]],
                "o-", ms=4, lw=0.9, color=colour, label=label)
    ax.axhline(1, color=GREY, lw=0.9, ls="--")
    ax.set(xscale="log", yscale="log", xlabel="leaves of each star", ylabel="critical $b/c$")
    ax.set_xticks([2, 5, 10, 20, 50], ["2", "5", "10", "20", "50"])
    ax.set_yticks([0.1, 0.2, 0.5, 1, 2, 5], ["0.1", "0.2", "0.5", "1", "2", "5"])
    ax.minorticks_off()
    ax.set_title("Hubs lower the bar")
    ax.legend(loc="lower left")
    panel_letter(ax, "c", dx=-0.18)
    save(fig, OUT, "fig03_social_goods")


# ----------------------------------------------------------------------
def fig04_lattices():
    fig = plt.figure(figsize=(11.4, 6.6))
    grid = fig.add_gridspec(2, 3, hspace=0.36, wspace=0.3)
    start = np.ones((99, 99), dtype=int)
    start[49, 49] = 0
    rng = np.random.default_rng(1)
    random = (rng.random((99, 99)) < 0.6).astype(int)
    shots = [(lattice.nowak_may(start, 1.9, 30)[-1], "One defector after 30 steps, $b=1.9$"),
             (lattice.nowak_may(random, 1.85, 200)[-1], "Random start after 200 steps, $b=1.85$")]
    for i, (state, title) in enumerate(shots):
        ax = fig.add_subplot(grid[0, i])
        ax.imshow(state, cmap=STATES, vmin=0, vmax=1, interpolation="nearest")
        ax.set(xticks=[], yticks=[])
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_title(title, fontsize=9.5)
        panel_letter(ax, "ab"[i], dx=-0.09)

    ax = fig.add_subplot(grid[0, 2])
    tail = [np.mean([s.mean() for s in lattice.nowak_may(random, b, 200)[120:]]) for b in np.arange(1.02, 2.2, 0.06)]
    ax.plot(np.arange(1.02, 2.2, 0.06), tail, "o-", ms=4, lw=0.9, color=BLUE)
    ax.axhline(12 * np.log(2) - 8, color=GREY, ls="--", lw=0.9)
    ax.text(1.02, 12 * np.log(2) - 8 + 0.02, "0.318", color=GREY)
    ax.set(xlabel="temptation $b$", ylabel="share of cooperators", ylim=(0, 1))
    ax.set_title("Deterministic imitation")
    panel_letter(ax, "c", dx=-0.17)

    ax = fig.add_subplot(grid[1, 0])
    Ts, Ks = np.round(np.arange(1.0, 1.0901, 0.004), 4), (0.02, 0.1, 0.4)

    def scan():
        graph, out = networks.square_lattice(100), np.zeros((len(Ks), len(Ts)))
        for i, K in enumerate(Ks):
            for j, T in enumerate(Ts):
                s0 = (np.random.default_rng(j).random(10000) < 0.5).astype(int)
                path, _ = simulate.imitation(graph, [[1, 0], [T, 0]], s0, K=K, sweeps=12000, seed=j)
                out[i, j] = path[-3000:, 0].mean()
        return {"cooperation": out}

    c = cached(DATA, "lattice_temptation", scan)["cooperation"]
    for row, K, colour in zip(c, Ks, (GREEN, BLUE, ORANGE)):
        ax.plot(Ts, row, "o-", ms=3, lw=0.9, color=colour, label=f"$K={K}$")
    ax.set(xlabel="temptation $T$", ylabel="share of cooperators", ylim=(0, 1), xlim=(1, 1.09))
    ax.set_title("Fermi rule on the square lattice")
    ax.legend()
    panel_letter(ax, "d", dx=-0.2)

    ax = fig.add_subplot(grid[1, 1])
    graph = networks.square_lattice(300)
    for T, colour in ((1.0, GREEN), (1.02, BLUE), (1.06, VERMILION)):
        s0 = (np.random.default_rng(5).random(90000) < 0.5).astype(int)
        path, _ = simulate.imitation(graph, [[1, 0], [T, 0]], s0, K=0.1, sweeps=3000, seed=3)
        ax.plot(np.arange(1, 3001), path[1:, 0], color=colour, label=f"$T={T}$")
    ax.set(xscale="log", xlabel="sweeps", ylabel="share of cooperators", ylim=(0, 0.7), xlim=(1, 3000))
    ax.set_title("Enduring, then expanding")
    ax.legend(loc="upper left")
    panel_letter(ax, "e", dx=-0.17)

    ax = fig.add_subplot(grid[1, 2])
    rs = np.round(np.arange(0.05, 1.0, 0.05), 3)

    def snowdrift():
        graph, out = networks.square_lattice(100), []
        for j, r in enumerate(rs):
            s0 = (np.random.default_rng(j).random(10000) < 0.5).astype(int)
            path, _ = simulate.imitation(graph, [[1, 1 - r], [1 + r, 0]], s0, K=0.1, sweeps=6000, seed=j)
            out.append(path[-2000:, 0].mean())
        return {"cooperation": np.array(out)}

    ax.plot(rs, cached(DATA, "lattice_snowdrift", snowdrift)["cooperation"], "o-", ms=3.5, lw=0.9, color=BLUE, label="square lattice")
    ax.plot([0, 1], [1, 0], color="black", label="well-mixed, $1-r$")
    ax.plot([0, 0.25, 0.75, 1], [1, 1, 0, 0], color=ORANGE, ls="--", label="weak selection, $k=4$")
    ax.set(xlabel="cost-to-benefit ratio $r$", ylabel="share of cooperators", xlim=(0, 1), ylim=(0, 1.03))
    ax.set_title("Snowdrift game")
    ax.legend(loc="upper right", bbox_to_anchor=(1.03, 1.02), fontsize=7.5, handlelength=1.4)
    panel_letter(ax, "f", dx=-0.17)
    save(fig, OUT, "fig04_lattices")


# ----------------------------------------------------------------------
GRID = np.round(np.linspace(-1, 1, 21), 2)


def dilemma_plane(graph, average, sweeps=2000, seed=0):
    """Cooperation for R = 1, P = 0, T = 1 + D_g', S = -D_r' on the whole plane (rows: D_r')."""
    N, out = len(graph[0]) - 1, np.zeros((21, 21))
    for i, dr in enumerate(GRID):
        for j, dg in enumerate(GRID):
            s0 = (np.random.default_rng(1000 * i + j + seed).random(N) < 0.5).astype(int)
            path, _ = simulate.imitation(graph, [[1, -dr], [1 + dg, 0]], s0, K=0.1, sweeps=sweeps, average=average,
                                         seed=1000 * i + j + seed)
            out[i, j] = path[-sweeps // 5:, 0].mean()
    return out


def fig05_dilemma_plane():
    def scan():
        return {"lattice": dilemma_plane(networks.square_lattice(60), False),
                "total": np.mean([dilemma_plane(networks.scale_free(3600, 4, seed=s), False, seed=s) for s in (1, 2)], axis=0),
                "average": np.mean([dilemma_plane(networks.scale_free(3600, 4, seed=s), True, seed=s) for s in (1, 2)], axis=0),
                "regular": dilemma_plane(networks.random_regular(3600, 4, seed=1), False)}

    data = cached(DATA, "dilemma_plane", scan)
    data["mixed"] = np.array([[final_cooperation(Game2x2(1.0, -dr, 1.0 + dg, 0.0)) for dg in GRID] for dr in GRID])
    fig, axes = plt.subplots(1, 5, figsize=(13.2, 3.1), gridspec_kw={"wspace": 0.16})
    panels = [("mixed", "well-mixed"), ("regular", "random regular"), ("lattice", "square lattice"),
              ("total", "scale-free, total payoff"), ("average", "scale-free, average payoff")]
    for ax, (key, title), s in zip(axes, panels, "abcde"):
        image = ax.imshow(data[key], origin="lower", extent=(-1.05, 1.05, -1.05, 1.05), cmap="cividis", vmin=0, vmax=1)
        ax.axhline(0, color="white", lw=0.7, ls=":")
        ax.axvline(0, color="white", lw=0.7, ls=":")
        ax.set(xticks=[-1, 0, 1], yticks=[-1, 0, 1], xlabel="greed $D_g'$")
        if key != "mixed":
            ax.set_yticklabels([])
        ax.set_title(f"{title}\nmean {data[key].mean():.3f}", fontsize=9)
        panel_letter(ax, s, dx=-0.1, dy=1.12)
    axes[0].set_ylabel("fear $D_r'$")
    fig.colorbar(image, ax=axes, shrink=0.8, pad=0.012, label="cooperation")
    save(fig, OUT, "fig05_dilemma_plane")


# ----------------------------------------------------------------------
def fig06_layers_and_cycles():
    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.5), gridspec_kw={"wspace": 0.3})
    Ts = np.round(np.arange(1.0, 1.2001, 0.0125), 4)

    def scan():
        graph, out = networks.square_lattice(100), np.zeros((4, len(Ts)))
        cases = ((0.0, False), (0.25, False), (0.5, False), (0.5, True))
        for i, (alpha, shuffle) in enumerate(cases):
            for j, T in enumerate(Ts):
                rng = np.random.default_rng(100 * i + j)
                s1, s2 = (rng.random((2, 10000)) < 0.5).astype(int)
                path, _, _ = simulate.coupled_layers(graph, [[1, 0], [T, 0]], s1, s2, alpha, 0.1, 5000, shuffle, seed=j)
                out[i, j] = path[-1000:].mean()
        return {"cooperation": out}

    c = cached(DATA, "coupled_layers", scan)["cooperation"]
    ax = axes[0]
    for row, colour, style, label in zip(c, (GREY, SKY, BLUE, VERMILION), ("-", "-", "-", "--"),
                                         ("isolated", r"$\alpha=0.25$", r"$\alpha=0.5$", r"$\alpha=0.5$, partners shuffled")):
        ax.plot(Ts, row, style, marker="o", ms=3, lw=0.9, color=colour, label=label)
    ax.set(xlabel="temptation $T$", ylabel="share of cooperators", ylim=(0, 1), xlim=(1, 1.2))
    ax.set_title("Two coupled lattices")
    ax.legend(loc="upper right")
    panel_letter(ax, "a", dx=-0.17)

    ax = axes[1]
    s0 = np.random.default_rng(3).integers(0, 3, 160**2)
    _, state = simulate.cyclic_invasion(networks.square_lattice(160), [1.0, 1.0, 1.0], s0, 2000, seed=4)
    ax.imshow(state.reshape(160, 160), cmap=ListedColormap([BLUE, ORANGE, GREEN]), interpolation="nearest")
    ax.set(xticks=[], yticks=[])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title("Rock-Paper-Scissors on a lattice")
    panel_letter(ax, "b", dx=-0.07)

    ax = axes[2]
    shares = np.array([0, 0.01, 0.02, 0.04, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5, 1.0])

    def shortcuts():
        out = np.zeros((2, len(shares)))
        for a, L in enumerate((60, 160)):
            for j, p in enumerate(shares):
                graph = small_world(L, p, seed=j)
                s0 = np.random.default_rng(j).integers(0, 3, L * L)
                path, _ = simulate.cyclic_invasion(graph, [1.0, 1.0, 1.0], s0, 4000, seed=j)
                out[a, j] = path[1000:, 0].std()
        return {"amplitude": out}

    amp = cached(DATA, "cyclic_small_world", shortcuts)["amplitude"]
    for row, L, colour in zip(amp, (60, 160), (SKY, BLUE)):
        ax.plot(shares, row, "o-", ms=3.5, lw=0.9, color=colour, label=f"$N={L * L}$")
    ax.set(xscale="symlog", xlabel="share of rewired links", ylabel="standard deviation of one share", ylim=(0, None), xlim=(0, 1.1))
    ax.set_xscale("symlog", linthresh=0.01)
    ax.set_xticks([0, 0.01, 0.1, 1], ["0", "0.01", "0.1", "1"])
    ax.set_title("Shortcuts synchronise the cycle")
    ax.legend(loc="upper left")
    panel_letter(ax, "c", dx=-0.2)
    save(fig, OUT, "fig06_layers_and_cycles")


def small_world(L, share, seed):
    """Square lattice in which a share of the links is rewired by degree-preserving swaps."""
    G = nx.grid_2d_graph(L, L, periodic=True)
    G = nx.convert_node_labels_to_integers(G, ordering="sorted")
    swaps = int(round(share * G.number_of_edges() / 2))
    if swaps:
        nx.double_edge_swap(G, nswap=swaps, max_tries=100 * swaps, seed=seed)
    return networks.neighbour_lists(G)


FIGURES = [fig01_amplifiers, fig02_regular_graphs, fig03_social_goods, fig04_lattices, fig05_dilemma_plane,
           fig06_layers_and_cycles]

if __name__ == "__main__":
    run(FIGURES)
