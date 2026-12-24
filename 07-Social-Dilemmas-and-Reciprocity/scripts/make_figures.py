"""Draw every figure used in the Module 07 notes.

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
from matplotlib.colors import ListedColormap  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

from egtplot import (  # noqa: E402
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, panel_letter, run, save)
from reciprocity.deficit import deficit  # noqa: E402
from reciprocity.memory import NAMES, donation, evolved_cooperation, pure_strategies  # noqa: E402
from reciprocity.norms import critical_ratio, search  # noqa: E402
from reciprocity.scaling import affine_map, classify  # noqa: E402

OUT = MODULE / "figures"
apply_style()
CLASSES = ["Prisoner's Dilemma", "Chicken", "Stag Hunt", "Harmony"]
PALE = ["#E8A48C", "#9CC3E0", "#9BD0BC", "#F3D58F"]


def fig01_maps():
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 6.6), sharex=True, sharey=True)
    g = np.linspace(-1, 1, 401)
    dg, dr = np.meshgrid(g, g)
    panels = [("Direct or indirect reciprocity, $w = q = 0.4$", "direct", (0.4,)),
              ("Kin selection, $r = 0.3$", "kin", (0.3,)), ("Group selection, $n/m = 2$", "group", (2, 1)),
              ("Network reciprocity, $k = 4$", "network", (4,)), ("Guilt, weight 0.3", "inequity", (0.0, 0.3)),
              ("Envy, weight 0.3", "inequity", (0.3, 0.0))]
    for ax, (title, rule, p), s in zip(axes.flat, panels, "abcdef"):
        ax.imshow(classify(*affine_map(rule, dg, dr, *p)), origin="lower", extent=(-1, 1, -1, 1), cmap=ListedColormap(PALE),
                  vmin=-0.5, vmax=3.5, interpolation="nearest", aspect="equal")
        ax.axhline(0, color="white", lw=1.0)
        ax.axvline(0, color="white", lw=1.0)
        for x0 in (-0.75, -0.25, 0.25, 0.75):
            for y0 in (-0.75, -0.25, 0.25, 0.75):
                x1, y1 = affine_map(rule, x0, y0, *p)
                tip = np.clip([x0 + 0.45 * (x1 - x0), y0 + 0.45 * (y1 - y0)], -0.99, 0.99)
                ax.annotate("", xy=tip, xytext=(x0, y0),
                            arrowprops=dict(arrowstyle="-|>", color="black", lw=0.9, mutation_scale=8))
                ax.plot(x0, y0, "o", color="black", ms=2.5)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
        ax.set_title(title, fontsize=9.5)
        panel_letter(ax, s, dx=-0.12)
    for ax in axes[1]:
        ax.set_xlabel(r"greed $D_g'$ of the original game")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"fear $D_r'$")
    fig.legend(handles=[Patch(color=c, label=n) for c, n in zip(PALE, CLASSES)], loc="lower center", ncol=4,
               bbox_to_anchor=(0.5, -0.035))
    fig.tight_layout()
    save(fig, OUT, "fig01_maps")


def fig02_scaling_and_deficit():
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.3), gridspec_kw={"width_ratios": [1, 1.15, 1]})
    ax = axes[0]
    gap = np.linspace(0.2, 3, 200)
    for d, color in [(0.2, SKY), (0.5, BLUE)]:
        ax.plot(gap, d / (d + gap), color=color, label=f"$T - R = {d:g}$")
    for d, color in [(0.2, ORANGE), (0.5, VERMILION)]:
        ax.axhline(d / (1 + d), color=color, ls="--", label=f"$(T-R)/(R-P) = {d:g}$")
    ax.set(xlabel="gain from cooperation $R - P$", ylabel="critical continuation probability $w$", xlim=(0.2, 3), ylim=(0, 1.15),
           yticks=[0, 0.5, 1])
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title("Which number measures greed?")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    g = np.linspace(-1, 1, 401)
    dg, dr = np.meshgrid(g, g)
    Z = deficit(dg, dr, "average")
    im = ax.imshow(Z, origin="lower", extent=(-1, 1, -1, 1), cmap="magma_r", vmin=0, vmax=1, aspect="auto")
    ax.contour(dg, dr, Z, levels=[0.1, 0.25, 0.5], colors="black", linewidths=0.6)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    for x, y, t, c in [(0.5, 0.5, "Prisoner's\nDilemma", "white"), (0.5, -0.5, "Chicken", "black"), (-0.5, 0.5, "Stag Hunt", "black"),
                       (-0.5, -0.5, "Harmony", "black")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=8.5, color=c)
    ax.set(xlabel=r"greed $D_g'$", ylabel=r"fear $D_r'$", xticks=[-1, 0, 1], yticks=[-1, 0, 1])
    fig.colorbar(im, ax=ax, fraction=0.05, pad=0.03, ticks=[0, 0.5, 1])
    ax.set_title("Deficit divided by $R - P$")
    panel_letter(ax, "b", dx=-0.18)

    ax = axes[2]
    x = np.linspace(0.01, 1.5, 300)
    ax.plot(x, deficit(x, x), color=VERMILION, label=r"donation game, $D_g' = D_r' = D$")
    ax.plot(x, deficit(x, -x), color=BLUE, label=r"Chicken, $D_g' = -D_r' = D$")
    ax.axvline(0.5, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="dilemma strength $D$", ylabel="deficit divided by $R - P$", ylim=(0, 1.4), xlim=(0, 1.5), yticks=[0, 0.5, 1])
    ax.legend(loc="upper right", fontsize=7.8)
    ax.set_title("Two one-parameter families")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig02_scaling_and_deficit")


def fig03_memory():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    S = pure_strategies(error=0.001)
    key = [tuple(np.round(s).astype(int).ravel()) for s in S]
    b = np.linspace(1.05, 4, 60)
    res = [evolved_cooperation(S, donation(v, 1), 100, 1.0) for v in b]
    ax = axes[0]
    for beta, color in [(0.1, SKY), (1.0, BLUE), (10.0, VERMILION)]:
        ax.plot(b, [evolved_cooperation(S, donation(v, 1), 100, beta)[0] for v in b], color=color, label=rf"$\beta = {beta:g}$")
    ax.axvline(2, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="benefit-to-cost ratio $b/c$", ylabel="cooperation rate", ylim=(-0.02, 1.05), xlim=(1, 4))
    ax.legend(loc="lower right")
    ax.set_title("16 pure memory-one strategies")
    panel_letter(ax, "a", dx=-0.2)

    ax = axes[1]
    share = np.array([r[1] for r in res])
    total = np.zeros(len(b))
    for name, color in [("ALLD", VERMILION), ("GRIM", PURPLE), ("TFT", GREEN), ("WSLS", BLUE), ("ALLC", ORANGE)]:
        k = key.index([v for v, n in NAMES.items() if n == name][0])
        ax.plot(b, share[:, k], color=color, label=name)
        total += share[:, k]
    ax.plot(b, 1 - total, color=GREY, ls="--", lw=1.0, label="other 11")
    ax.axvline(2, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="benefit-to-cost ratio $b/c$", ylabel="share of time", ylim=(-0.02, 1.35), xlim=(1, 4), yticks=[0, 0.5, 1])
    ax.legend(loc="upper left", ncol=2, fontsize=8, columnspacing=0.9)
    ax.set_title(r"Who is common, $\beta = 1$")
    panel_letter(ax, "b", dx=-0.2)
    for v in (1.5, 2.0, 3.0):
        i = np.argmin(abs(b - v))
        top = np.argsort(-share[i])[:4]
        print(f"  b/c={b[i]:.2f}: cooperation {res[i][0]:.3f}, top:", [(NAMES.get(key[k], key[k]), round(share[i][k], 3)) for k in top])

    ax = axes[2]
    r = np.linspace(1.01, 5, 300)
    ax.fill_between(r, 0, 1 - 1 / r, color=SKY, alpha=0.35, lw=0)
    ax.plot(r, 1 - 1 / r, color=BLUE, label="$q^* = 1 - c/b$")
    ax.axhline(0, color=GREEN, lw=2.5, label="Tit-for-Tat", clip_on=False)
    ax.axhline(1, color=ORANGE, lw=2.5, label="ALLC", clip_on=False)
    ax.text(4.0, 0.52, "partners", ha="center", color=BLUE)
    ax.text(1.9, 0.78, "exploitable", ha="center", color=GREY)
    ax.set(xlabel="benefit-to-cost ratio $b/c$", ylabel="forgiveness $q$", ylim=(0, 1), xlim=(1, 5))
    ax.legend(loc="lower right", fontsize=8, bbox_to_anchor=(1.0, 0.03))
    ax.set_title("Reactive strategies with $p = 1$")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig03_memory")


def fig04_stochastic_games():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
    one, two = pure_strategies(error=0.001), pure_strategies(states=2, error=0.001)
    b2, c = 1.2, 1.0
    good_after_cc = np.array([[0, 0, 1.0], [0, 0, 1.0]])
    ax = axes[0]
    b1 = np.linspace(1.2, 3.2, 21)
    both = [evolved_cooperation(two, np.array([donation(v, c), donation(b2, c)]), 100, 1.0, good_after_cc)[0] for v in b1]
    ax.plot(b1, both, "o-", ms=3, color=BLUE, label="stochastic game")
    ax.plot(b1, [evolved_cooperation(one, donation(v, c), 100, 1.0)[0] for v in b1], color=ORANGE, label="game 1 only")
    ax.axhline(evolved_cooperation(one, donation(b2, c), 100, 1.0)[0], color=VERMILION, label="game 2 only")
    ax.axvline((2 * c + b2) / 2, color=GREY, lw=0.8, ls=":")
    ax.text((2 * c + b2) / 2 - 0.03, 0.62, "WSLS stable", rotation=90, ha="right", va="center", color=GREY, fontsize=8)
    ax.set(xlabel="benefit $b_1$ in the good state", ylabel="cooperation rate", ylim=(-0.02, 1.5), yticks=[0, 0.5, 1])
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title("$b_2 = 1.2$, $c = 1$")
    panel_letter(ax, "a", dx=-0.2)
    print("  stochastic game:", dict(zip(np.round(b1, 2), np.round(both, 3))))

    ax = axes[1]
    labels, rates = [], []
    for q2 in (1, 0):
        for q1 in (1, 0):
            for q0 in (1, 0):
                Q = np.array([[q0, q1, q2]] * 2, dtype=float)
                rates.append(evolved_cooperation(two, np.array([donation(2.0, c), donation(b2, c)]), 100, 1.0, Q)[0])
                labels.append(f"{q2}{q1}{q0}")
    order = range(8)
    ax.bar(order, rates, color=[BLUE if lab[0] == "1" and lab[2] == "0" else GREY for lab in labels], width=0.7)
    ax.set_xticks(list(order), labels, fontsize=8)
    ax.set(xlabel="good state after CC, CD, DD (1 = yes)", ylabel="cooperation rate", ylim=(0, 1.05))
    ax.set_title("Which feedback helps? $b_1 = 2$")
    panel_letter(ax, "b", dx=-0.2)
    print("  transitions:", dict(zip(labels, np.round(rates, 3))))

    ax = axes[2]
    q = np.linspace(0, 1, 26)
    for b1v, b2v, color in [(1.9, 1.4, BLUE), (1.6, 1.2, ORANGE)]:
        rate = []
        for v in q:
            Q = np.array([[0, 0, 1.0], [0, 0, v]])
            rate.append(evolved_cooperation(two, np.array([donation(b1v, c), donation(b2v, c)]), 100, 1.0, Q)[0])
        ax.plot(q, rate, "o-", ms=3, color=color, label=f"$b_1 = {b1v}$, $b_2 = {b2v}$")
        print(f"  return probability, b1={b1v}: best q = {q[int(np.argmax(rate))]:.2f}, rate {max(rate):.3f}; at q=1 {rate[-1]:.3f}")
    ax.set(xlabel="probability $q$ to return to the good state", ylabel="cooperation rate", ylim=(-0.02, 1.25), yticks=[0, 0.5, 1])
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title("Return after mutual cooperation")
    panel_letter(ax, "c", dx=-0.2)
    fig.tight_layout()
    save(fig, OUT, "fig04_stochastic_games")


def fig05_norms():
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 3.9), gridspec_kw={"width_ratios": [1.5, 1]})
    found = search()
    found.sort(key=lambda f: (not np.array_equal(f[0][0], f[0][1]), tuple(-f[0].ravel())))
    ax = axes[0]
    rows = [(1, 1, 1), (0, 1, 1), (1, 1, 0), (0, 1, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), (0, 0, 0)]
    word = {1: "good", 0: "bad"}
    for r, (i, j, x) in enumerate(rows):
        same = len({f[0][i, j, x] for f in found}) == 1
        for col, f in enumerate(found):
            v = f[0][i, j, x]
            ax.add_patch(Rectangle((col, -r - 1), 0.94, 0.9, color=BLUE if v else VERMILION, alpha=0.9 if same else 0.45))
            ax.text(col + 0.47, -r - 0.55, "G" if v else "B", ha="center", va="center", color="white" if same else "black", fontsize=9)
        ax.text(-0.15, -r - 0.55, f"{word[i]} donor {'helps' if x else 'refuses'} {word[j]}", ha="right", va="center", fontsize=8.5)
    for col, f in enumerate(found):
        ax.text(col + 0.47, 0.25, str(col + 1), ha="center", fontsize=9)
        ax.text(col + 0.47, -8.62, "help" if f[1][0, 0] else "refuse", ha="center", fontsize=7.6)
        print(f"  norm {col + 1}: cooperation {f[2]:.3f}, good players {f[3]:.3f}, bad donor helps bad recipient: {bool(f[1][0, 0])}")
    ax.text(-0.15, -8.62, "action of bad towards bad", ha="right", fontsize=8.5)
    ax.set(xlim=(-0.1, 8.05), ylim=(-8.9, 0.7))
    ax.axis("off")
    ax.set_title("The eight norms that the search returns", pad=2)
    panel_letter(ax, "a", dx=-0.52, dy=1.0)

    ax = axes[1]
    err = np.linspace(0, 0.2, 21)
    for members, color, name in [((4, 5), ORANGE, "norms 5, 6"), ((0, 1, 2, 3), BLUE, "norms 1 to 4"),
                                 ((6, 7), GREEN, "norms 7, 8")]:
        need = np.array([[critical_ratio(found[k][0], found[k][1], 0.9, 0.01, max(e, 1e-9)) for e in err] for k in members])
        print("  spread inside the group:", round(float(np.ptp(need, axis=0).max()), 6), "critical ratio at error 0.1:", need[0][10].round(3))
        ax.plot(err, need[0], color=color, label=name)
    ax.axhline(2 / 0.9 - 1, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="assessment error", ylabel="critical benefit-to-cost ratio", ylim=(1, 2.6), xlim=(0, 0.2))
    ax.legend(loc="upper left")
    ax.set_title("What stability costs, $w = 0.9$")
    panel_letter(ax, "b", dx=-0.16)
    fig.tight_layout()
    save(fig, OUT, "fig05_norms")


FIGURES = [fig01_maps, fig02_scaling_and_deficit, fig03_memory, fig04_stochastic_games, fig05_norms]

if __name__ == "__main__":
    run(FIGURES)
