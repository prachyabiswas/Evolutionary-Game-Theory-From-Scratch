"""Draw every figure used in the Module 09 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute with the stored simulations)
    python scripts/make_figures.py fig02      # only figures whose name contains "fig02"

Long simulations are stored in ``data/``. Delete a file there to run it again (about 15 minutes for all).
"""

from __future__ import annotations

import pathlib
import sys

MODULE = pathlib.Path(__file__).resolve().parents[1]
ROOT = MODULE.parent
sys.path[:0] = [str(ROOT / "common"), str(MODULE / "src"), str(ROOT / "01-Mathematical-Foundations" / "src"),
                str(ROOT / "08-Evolutionary-Graph-Theory-and-Spatial-Games" / "src")]

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
from scipy.special import comb  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, cached, draw_simplex, panel_letter, rest_point, run,
    save, simplex_orbit, simplex_xy)
from groups import commons, gain, lattice, optional, punishment, repeated  # noqa: E402
from spatial import networks, simulate  # noqa: E402

OUT, DATA = MODULE / "figures", MODULE / "data"
apply_style()


# ----------------------------------------------------------------------
def fig01_group_games():
    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.5), gridspec_kw={"wspace": 0.32})
    x = np.linspace(0, 1, 401)
    ax = axes[0]
    for w, b, colour in ((0.6, 7.5, BLUE), (1.0, 3.0, GREY), (1.5, 3.0, VERMILION)):
        ax.plot(x, gain.gain(gain.synergy(5, b, 1.0, w), x), color=colour, label=f"$w={w}$, $b={b}$")
    ax.axhline(0, color="black", lw=0.7)
    ax.set(xlabel="share of cooperators $x$", ylabel="gain function $g(x)$", xlim=(0, 1), ylim=(-1, 1.2))
    ax.set_title("Discounting and synergy, $n=5$")
    ax.legend(loc="lower left", fontsize=8)
    panel_letter(ax, "a")

    ax = axes[1]
    cases = [(gain.threshold(5, 1, 1.0, 0.25), "one volunteer", BLUE), (gain.threshold(5, 3, 1.0, 0.25), "three needed", VERMILION),
             (gain.snowdrift(5, 1, 1.0, 0.8), "shared work", GREEN), (gain.stag_hunt(5, 3, 4.0, 0.5), "Stag Hunt", PURPLE)]
    for game, label, colour in cases:
        ax.plot(x, gain.gain(game, x), color=colour, label=label)
        for p, stable in gain.rest_points(game):
            ax.plot(p, 0, "o", ms=5.5, mfc=colour if stable else "white", mec=colour, zorder=4)
    ax.axhline(0, color="black", lw=0.7)
    ax.set(xlabel="share of cooperators $x$", ylabel="gain function $g(x)$", xlim=(0, 1), ylim=(-0.75, 0.75))
    ax.set_title("Thresholds in groups of five")
    ax.legend(loc="upper right", fontsize=8)
    panel_letter(ax, "b")

    ax = axes[2]
    n = 5
    ws, bs = np.linspace(0.3, 1.9, 321), np.linspace(0.01, 2.2, 321)            # bs = b/(n c)
    B, W = np.meshgrid(bs, ws)
    start, end = B - 1, B * W ** (n - 1) - 1
    region = np.select([(start < 0) & (end < 0), (start > 0) & (end > 0), (start > 0) & (end < 0)], [0, 1, 2], 3)
    ax.pcolormesh(bs, ws, region, cmap=ListedColormap(["#E8A48C", "#9BD0BC", "#9CC3E0", "#F3D58F"]), vmin=-0.5, vmax=3.5,
                  rasterized=True)
    for text, xy in (("defection", (0.42, 0.72)), ("cooperation", (1.55, 1.45)), ("coexistence", (1.55, 0.6)), ("two stable\nstates", (0.62, 1.55))):
        ax.text(*xy, text, ha="center", va="center", fontsize=9)
    ax.axhline(1, color="white", lw=0.8, ls=":")
    ax.set(xlabel="$b/(nc)$", ylabel="value of a further contribution $w$")
    ax.set_title("Four outcomes")
    panel_letter(ax, "c", dx=-0.17)
    save(fig, OUT, "fig01_group_games")


# ----------------------------------------------------------------------
def fig02_collective_risk():
    fig, axes = plt.subplots(1, 4, figsize=(13.4, 3.3), gridspec_kw={"wspace": 0.36})
    x, n = np.linspace(0, 1, 401), 6
    risks = [(1.0, VERMILION), (0.75, ORANGE), (0.5, GREEN), (0.25, SKY), (0.0, GREY)]
    ax = axes[0]
    for r, colour in risks:
        game = gain.collective_risk(n, 3, r, 0.1)
        ax.plot(x, x * (1 - x) * gain.gain(game, x), color=colour, label=f"risk {r}")
        for p, stable in gain.rest_points(game):
            ax.plot(p, 0, "o", ms=5, mfc=colour if stable else "white", mec=colour, zorder=4)
    ax.axhline(0, color="black", lw=0.7)
    ax.set(xlabel="share of cooperators $x$", ylabel=r"$\dot x$", xlim=(0, 1), ylim=(-0.03, 0.065))
    ax.set_title("Large population")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    for m, colour in zip(range(1, 7), (SKY, BLUE, GREEN, ORANGE, VERMILION, PURPLE)):
        ax.plot(x, comb(n - 1, m - 1) * x ** (m - 1) * (1 - x) ** (n - m), color=colour, label=f"$M={m}$")
    ax.set(xlabel="rest points $x^*$", ylabel=r"cost-to-risk ratio $c/r$", xlim=(0, 1), ylim=(0, 0.62))
    ax.set_title("Where cooperation is possible")
    ax.legend(loc="upper center", fontsize=7.5, ncol=2, columnspacing=0.9, handlelength=1.3)
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[2]
    k = np.arange(51) / 50
    for r, colour in risks:
        ax.plot(k, gain.stationary(gain.collective_risk(n, 3, r, 0.1), 50, 5.0, 0.01), color=colour, label=f"risk {r}")
    ax.set(xlabel="share of cooperators", ylabel="share of the time", xlim=(0, 1), ylim=(0, 0.13))
    ax.set_title("50 players with exploration")
    ax.legend(loc="upper left", bbox_to_anchor=(0.1, 1.02), fontsize=7.5)
    panel_letter(ax, "c", dx=-0.23)

    ax = axes[3]
    sizes = np.array([4, 6, 8, 12, 16, 24, 32, 48])
    for rule, colour, label in ((lambda n: 2, BLUE, "$M=2$"), (lambda n: n // 2, VERMILION, "$M=N/2$")):
        level = [gain.stationary(gain.collective_risk(int(s), rule(int(s)), 1.0, 0.1), 50, 5.0, 0.01) @ k for s in sizes]
        ax.plot(sizes, level, "o-", ms=4, lw=0.9, color=colour, label=label)
    ax.set(xscale="log", xlabel="group size $N$", ylabel="mean share of cooperators", ylim=(0, 1))
    ax.set_xticks([4, 8, 16, 32], ["4", "8", "16", "32"])
    ax.minorticks_off()
    ax.set_title("Small groups do better")
    ax.legend()
    panel_letter(ax, "d", dx=-0.2)
    save(fig, OUT, "fig02_collective_risk")


# ----------------------------------------------------------------------
def fig03_optional():
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.7), gridspec_kw={"wspace": 0.22, "width_ratios": [1, 1, 1.05]})
    ax = axes[0]
    draw_simplex(ax, ("cooperators", "defectors", "loners"), offset=0.09, fontsize=9)
    z = optional.loner_balance(5, 3.0)
    q = np.array([0.5 * (1 - z), 0.5 * (1 - z), z])
    corner = np.array([0.0, 0.0, 1.0])
    for s, colour in ((0.18, BLUE), (0.42, BLUE), (0.72, BLUE), (0.93, BLUE)):
        start = q + s * (corner - q) * 0.98
        start = start + np.array([0.01, 0.0, -0.01]) * s
        path = optional.replicator(lambda x: optional.loner_payoffs(x, 5, 3.0, 1.0), start / start.sum(), 160, 6000)
        simplex_orbit(ax, path, color=colour, arrows=(0.02,))
    rest_point(ax, q, stable=None)
    ax.set_title("Free choice, $r=3$, $n=5$")
    panel_letter(ax, "a", dx=-0.08)

    ax = axes[1]
    draw_simplex(ax, ("cooperators", "defectors", "non-participants"), offset=0.09, fontsize=9)
    group = optional.institution_group(3.0, 1.0, 0.5, 0.35, "penalty")
    field = lambda x: optional.expected_payoffs(group, 5, x)  # noqa: E731
    starts = [((0.05, 0.0005, 0.9495), GREEN), ((0.08, 0.006, 0.914), GREEN), ((0.3, 0.25, 0.45), GREEN), ((0.12, 0.04, 0.84), VERMILION),
              ((0.05, 0.05, 0.90), VERMILION), ((0.3, 0.5, 0.2), VERMILION), ((0.02, 0.9, 0.08), VERMILION)]
    for start, colour in starts:
        path = optional.replicator(field, start, 200, 4000)
        colour = GREEN if path[-1][0] > 0.9 else VERMILION
        simplex_orbit(ax, path, color=colour, arrows=(0.45,))
    y = np.linspace(0.01, 0.99, 9801)
    g = optional.compulsory_gain(y, 5, 1.0, 0.35, "penalty")
    edge = y[np.nonzero(np.sign(g[1:]) != np.sign(g[:-1]))[0][0]]
    rest_point(ax, [edge, 1 - edge, 0], stable=False)
    rest_point(ax, [1, 0, 0], stable=True)
    rest_point(ax, [0, 1, 0], stable=False)
    rest_point(ax, [0, 0, 1], stable=False)
    ax.set_title("Exit plus a small penalty, $I=0.35$")
    panel_letter(ax, "b", dx=-0.08)

    ax = axes[2]
    incentives = np.linspace(0, 1.1, 56)

    def chain(incentive, voluntary, kind):
        game = optional.institution_group(3.0, 1.0, 0.5, incentive, kind)

        def payoff_of(s, same, t, different):
            others = [0, 0, 0]
            others[s] += same
            others[t] += different
            return game(s, others)
        return punishment.rare_mutations(payoff_of, 3 if voluntary else 2, 5, 100, 1.0)[0][0]

    for voluntary, kind, colour, style, label in ((True, "penalty", BLUE, "-", "voluntary, penalty"), (False, "penalty", BLUE, "--", "compulsory, penalty"),
                                                  (True, "reward", ORANGE, "-", "voluntary, reward"), (False, "reward", ORANGE, ":", "compulsory, reward")):
        ax.plot(incentives, [chain(i, voluntary, kind) for i in incentives], color=colour, ls=style, label=label)
    ax.axvline(0.2, color=GREY, lw=0.8, ls=":")
    ax.text(0.21, 0.02, "$c/n$", color=GREY, fontsize=8.5)
    ax.set(xlabel="incentive per participant $I$", ylabel="share of cooperators", xlim=(0, 1.1), ylim=(0, 1.03))
    ax.set_title("100 players, rare mutations")
    ax.legend(loc="center right")
    panel_letter(ax, "c", dx=-0.15)
    save(fig, OUT, "fig03_optional")


# ----------------------------------------------------------------------
def fig04_punishment():
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.7), gridspec_kw={"wspace": 0.42, "width_ratios": [1, 0.8, 1.15]})
    ax = axes[0]
    draw_simplex(ax, ("cooperators", "defectors", "punishers"), offset=0.09, fontsize=9)
    payoffs = lambda x: punishment.peer_payoffs(x, 5, 3.0, 0.3, 1.0)  # noqa: E731
    for start in ((0.6, 0.35, 0.05), (0.3, 0.6, 0.1), (0.05, 0.75, 0.2), (0.4, 0.4, 0.2), (0.02, 0.9, 0.08), (0.25, 0.35, 0.4),
                  (0.05, 0.45, 0.5), (0.02, 0.63, 0.35), (0.45, 0.2, 0.35), (0.08, 0.17, 0.75)):
        path = optional.replicator(payoffs, start, 300, 4000)
        simplex_orbit(ax, path, color=VERMILION if path[-1][1] > 0.5 else GREEN, arrows=(0.5,))
    t = punishment.punisher_threshold(5, 3.0, 1.0)
    line = simplex_xy(np.array([[1 - t, 0, t], [0, 1 - t, t]]))
    ax.plot(line[:, 0], line[:, 1], color=GREY, ls="--", lw=1)
    rest_point(ax, [0, 1, 0], stable=True)
    ax.set_title("Peer punishment, $r=3$, $n=5$")
    panel_letter(ax, "a", dx=-0.08)

    game = punishment.Game()
    ax = axes[1]
    base = np.zeros(3)
    results = {k: punishment.rare_mutation_shares(game, punishment.strategies(k)) for k in ("none", "limited", "full")}
    for action, colour, label in ((0, BLUE, "cooperators"), (1, VERMILION, "defectors"), (2, GREY, "loners")):
        plain, armed = [], []
        for kind in ("none", "limited", "full"):
            S, share = punishment.strategies(kind), results[kind][0]
            plain.append(sum(p for p, s in zip(share, S) if s.action == action and not any(s.punishes)))
            armed.append(sum(p for p, s in zip(share, S) if s.action == action and any(s.punishes)))
        ax.bar(range(3), plain, 0.7, bottom=base, color=colour, alpha=0.45, lw=0)
        base = base + plain
        ax.bar(range(3), armed, 0.7, bottom=base, color=colour, label=label, lw=0)
        base = base + armed
    ax.set_xticks(range(3), ["none", "only C\npunish D", "all 24\nstrategies"])
    ax.set(ylabel="share of the time", ylim=(0, 1))
    ax.set_title("Who may punish?")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=3, fontsize=7.5, columnspacing=0.8, handlelength=1)
    panel_letter(ax, "b", dx=-0.25)

    ax = axes[2]
    S, share = punishment.strategies("full"), results["full"][0]
    order = np.argsort(-share)[:9]
    names = {"C": "cooperator", "D": "defector", "L": "loner"}
    colours = {"C": BLUE, "D": VERMILION, "L": GREY}
    for row, i in enumerate(order):
        s = S[i]
        targets = [names[a] + "s" for a, p in zip("CDL", s.punishes) if p]
        text = f"{names[s.name[0]]}, punishes " + (" and ".join(targets) if targets else "nobody")
        ax.barh(row, share[i], 0.72, color=colours[s.name[0]])
        ax.text(share[i] + 0.006, row, text, va="center", fontsize=8)
    ax.invert_yaxis()
    ax.set(xlabel="share of the time", yticks=[], xlim=(0, 0.52))
    ax.spines["left"].set_visible(False)
    ax.set_title("Most frequent of the 24 strategies")
    panel_letter(ax, "c", dx=-0.06)
    save(fig, OUT, "fig04_punishment")


# ----------------------------------------------------------------------
def fig05_control_and_commons():
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.5), gridspec_kw={"wspace": 0.32})
    ax = axes[0]
    n, game = 4, gain.public_goods(4, 2.4)
    rng = np.random.default_rng(1)
    control = [("fair", repeated.proportional_tit_for_tat(n), GREY), ("extortionate", repeated.group_zd(game, 0.0, 0.6), VERMILION),
               ("generous", repeated.group_zd(game, game[0][-1], 0.6), GREEN)]
    others = [[(rng.beta(0.5, 0.5, n), rng.beta(0.5, 0.5, n)) for _ in range(n - 1)] for _ in range(250)]
    for name, player, colour in control:
        pay = np.array([repeated.long_run_payoffs(game, [player, *o]) for o in others])
        ax.plot(pay[:, 0], pay[:, 1:].mean(axis=1), "o", ms=2.5, color=colour, alpha=0.7, mew=0, label=name)
    ax.plot([-0.2, 1.6], [-0.2, 1.6], color="black", lw=0.6, ls=":")
    ax.set(xlabel="payoff of the controlling player", ylabel="mean payoff of the three others", xlim=(-0.05, 1.45), ylim=(-0.05, 1.45))
    ax.set_title("One player sets the line")
    ax.legend(loc="lower right", markerscale=2)
    panel_letter(ax, "a")

    ax = axes[1]
    e = np.linspace(0.02, 0.98, 481)
    for (r1, r2), colour in (((1.6, 1.6), GREY), ((1.9, 1.3), BLUE), ((1.9, 1.05), VERMILION)):
        d = np.array([repeated.critical_discount([v, 1 - v], [r1, r2]) for v in e])
        d[d > 1] = np.nan
        ax.plot(e, d, color=colour, label=f"productivities {r1}, {r2}")
        if np.isfinite(d).any():
            k = np.nanargmin(d)
            ax.plot(e[k], d[k], "o", ms=5, color=colour)
    ax.axvline(0.5, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="endowment share of player 1", ylabel="critical continuation probability", xlim=(0, 1), ylim=(0, 1))
    ax.set_title("Unequal players")
    ax.legend(loc="upper center", fontsize=8)
    panel_letter(ax, "b")

    ax = axes[2]
    for p, colour, label in ((0.5, GREEN, "$p=0.5$"), (0.05, ORANGE, "$p=0.05$"), (0.01, VERMILION, "$p=0.01$")):
        c = commons.Commons(p=p)
        for start in ((0.3, 400), (0.7, 150)):
            path = c.trajectory(*start, t_end=3000 if p < 0.1 else 400, points=30000)
            ax.plot(path[:, 0], path[:, 1], color=colour, lw=1.1, label=label if start[1] == 400 else None)
        ax.plot(*path[-1], "o", color=colour, ms=5, clip_on=False, zorder=5)
    ax.set(xlabel="share of law-abiding users $x$", ylabel="resource $y$", xlim=(0, 1), ylim=(0, 420))
    ax.set_title("Inspection of a common resource")
    ax.legend(loc="upper right", ncol=1)
    panel_letter(ax, "c", dx=-0.17)
    save(fig, OUT, "fig05_control_and_commons")


# ----------------------------------------------------------------------
def fig06_spatial_groups():
    fig, axes = plt.subplots(2, 3, figsize=(11.4, 7.0), gridspec_kw={"wspace": 0.3, "hspace": 0.46})
    axes = axes.ravel()
    rs = np.round(np.arange(1.6, 5.61, 0.2), 2)

    def scan():
        out = np.zeros((2, len(rs), 3))
        for i, start in enumerate(([0, 1], [0, 1, 2])):
            for j, r in enumerate(rs):
                path, _ = lattice.spatial_public_goods(120, start, r, sigma=1.0, K=0.1, sweeps=6000, seed=j)
                out[i, j] = path[-2000:, :3].mean(axis=0)
        return {"share": out}

    share = cached(DATA, "spatial_public_goods", scan)["share"]
    ax = axes[0]
    ax.plot(rs, share[0, :, 0], "s--", ms=3.5, lw=0.9, color=SKY, label="cooperators, compulsory")
    ax.plot(rs, share[1, :, 0], "o-", ms=3.5, lw=0.9, color=BLUE, label="cooperators, voluntary")
    ax.plot(rs, share[1, :, 1], "o-", ms=3.5, lw=0.9, color=VERMILION, label="defectors, voluntary")
    ax.plot(rs, share[1, :, 2], "o-", ms=3.5, lw=0.9, color=GREY, label="loners")
    ax.axvline(5, color="black", lw=0.8, ls=":")
    ax.set(xlabel="multiplication factor $r$", ylabel="share", ylim=(0, 1.03), xlim=(1.6, 5.6))
    ax.set_title("Groups of five on a lattice")
    ax.legend(loc="upper left", fontsize=7, handlelength=1.6)
    panel_letter(ax, "a")

    ax = axes[1]
    _, state = lattice.spatial_public_goods(120, [0, 1, 2], 2.4, sigma=1.0, K=0.1, sweeps=2000, seed=5)
    ax.imshow(state.reshape(120, 120), cmap=ListedColormap([BLUE, VERMILION, "#C8C8C8"]), vmin=0, vmax=2, interpolation="nearest")
    ax.set(xticks=[], yticks=[])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title("$r=2.4$ after 2000 sweeps")
    panel_letter(ax, "b", dx=-0.08)

    eps = np.round(np.arange(-0.04, 0.6401, 0.04), 3)

    def exits():
        graph, out = networks.square_lattice(100), np.zeros((len(eps), 3))
        for j, e in enumerate(eps):
            s0 = np.random.default_rng(j).integers(0, 3, 10000)
            path, _ = simulate.imitation(graph, [[1, 0, 0], [1.2, 0, 0], [e, e, e]], s0, K=0.1, sweeps=10000, seed=j)
            out[j] = path[-3000:].mean(axis=0)
        return {"share": out}

    share = cached(DATA, "exit_option", exits)["share"]
    ax = axes[2]
    for i, (colour, label) in enumerate(((BLUE, "cooperators"), (VERMILION, "defectors"), (GREY, "exiters"))):
        ax.plot(eps, share[:, i], "o-", ms=3.5, lw=0.9, color=colour, label=label)
    ax.set(xlabel=r"payoff of exit $\varepsilon$", ylabel="share", ylim=(0, 1.03), xlim=(-0.05, 0.65))
    ax.set_title("Prisoner's Dilemma with exit, $b=1.2$")
    ax.legend(loc="upper left", bbox_to_anchor=(0.04, 0.93), fontsize=7.5)
    panel_letter(ax, "c")

    colours = ListedColormap([SKY, VERMILION, "#C8C8C8", BLUE, "#7A2F00"])
    cases = [(30, 4, GREEN, "30 x 30 cluster with a layer of defectors"), (80, 0, GREY, "80 x 80 cluster without layer")]
    for ax, letter, (size, layer, _, label) in zip(axes[3:5], "de", cases):
        _, state = lattice.spatial_public_goods(200, prepared(200, size, layer), 3.0, cost=0.3, fine=0.8, K=0.5, sweeps=600, seed=1)
        ax.imshow(state.reshape(200, 200), cmap=colours, vmin=0, vmax=4, interpolation="nearest")
        ax.set(xticks=[], yticks=[])
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_title(label + ",\nafter 600 sweeps", fontsize=9.5)
        panel_letter(ax, letter, dx=-0.08)

    ax = axes[5]
    for size, layer, colour, label in cases:
        for seed in (1, 2, 3):
            path, _ = lattice.spatial_public_goods(200, prepared(200, size, layer), 3.0, cost=0.3, fine=0.8, K=0.5, sweeps=2000, seed=seed)
            ax.plot(path[:, 3], color=colour, lw=1.1, label=label if seed == 1 else None)
    ax.set(xlabel="sweeps", ylabel="share of punishing cooperators", xlim=(0, 2000), ylim=(0, 1.03))
    ax.set_title("The small cluster wins")
    ax.legend(loc="center right", fontsize=7.5)
    panel_letter(ax, "f")
    save(fig, OUT, "fig06_spatial_groups")


def prepared(L, size, layer):
    """A square of punishing cooperators, surrounded by ``layer`` rows of defectors, in a sea of punishing defectors."""
    state = np.full((L, L), 4)
    for half, strategy in ((size // 2 + layer, 1), (size // 2, 3)):
        state[L // 2 - half:L // 2 + half, L // 2 - half:L // 2 + half] = strategy
    return state.reshape(-1)


FIGURES = [fig01_group_games, fig02_collective_risk, fig03_optional, fig04_punishment, fig05_control_and_commons, fig06_spatial_groups]

if __name__ == "__main__":
    run(FIGURES)
