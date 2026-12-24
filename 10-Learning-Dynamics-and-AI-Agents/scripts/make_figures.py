"""Draw every figure used in the Module 10 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures (about one minute with the stored simulations)
    python scripts/make_figures.py fig02      # only figures whose name contains "fig02"

Long simulations are stored in ``data/``. Delete a file there to run it again (about ten minutes for all).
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
    BLUE, GREEN, GREY, ORANGE, PURPLE, SKY, VERMILION, apply_style, cached, panel_letter, run, save)
from foundations.games import Game2x2  # noqa: E402
from foundations.learning import faq_rhs, hoeffding_samples, softmax  # noqa: E402
from learners import bandits, empirical, hedge, hybrid, mutation, social, temporal  # noqa: E402

OUT, DATA = MODULE / "figures", MODULE / "data"
STAG = np.array([[3.0, 0.0], [2.0, 1.0]])
SNOW = np.array([[2.0, 1.0], [3.0, 0.0]])
PENNIES = np.array([[1.0, -1.0], [-1.0, 1.0]])
apply_style()


# ----------------------------------------------------------------------
def fig01_mutation():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    ax = axes[0, 0]
    mu = np.logspace(-4, 0, 200)
    for gap, colour in ((0.2, VERMILION), (1.0, BLUE), (5.0, GREEN)):
        exact = (gap + 2 * mu - np.sqrt(gap**2 + 4 * mu**2)) / (2 * gap)
        ax.loglog(mu, exact, color=colour, label=f"disadvantage {gap:g}")
        ax.loglog(mu, mu / gap, color=colour, ls=":", lw=1)
    ax.axhline(0.5, color=GREY, lw=0.8, ls="--")
    ax.set(xlabel=r"switching rate $\mu$", ylabel="share of the inferior strategy", ylim=(1e-5, 1), xlim=(1e-4, 1))
    ax.set_title("Inflow over disadvantage")
    ax.legend(loc="lower right")
    panel_letter(ax, "a")

    ax = axes[0, 1]
    q = np.linspace(0.8, 1.0, 1201)
    roots = [(v, x, s) for v in q for x, s in mutation.two_strategy_rest_points(STAG, v)]
    for stable, colour, size in ((True, BLUE, 2.0), (False, ORANGE, 1.2)):
        pts = np.array([(v, x) for v, x, s in roots if s == stable])
        ax.plot(pts[:, 0], pts[:, 1], ".", ms=size, color=colour, label="stable" if stable else "unstable")
    for v, text in ((np.sqrt(3) / 2, "$q_1$"), (0.875, "$q_2$")):
        ax.axvline(v, color=GREY, lw=0.8, ls=":")
        ax.text(v + (-0.004 if text == "$q_1$" else 0.003), 0.95, text, color=GREY, ha="right" if text == "$q_1$" else "left")
    ax.set(xlabel="probability of a correct copy $q$", ylabel="share of cooperators at rest", xlim=(0.8, 1), ylim=(0, 1))
    ax.set_title("Stag Hunt with errors at birth")
    ax.legend(loc="lower left", markerscale=5)
    panel_letter(ax, "b")

    ax = axes[1, 0]
    A = np.array([[0, -1.9, 1.0], [1.0, 0, -1.9], [-1.9, 1.0, 0]])
    limit = mutation.cyclic_threshold(1.0, 1.9)
    rates = np.r_[np.linspace(0.004, 0.048, 12), 0.0495, 0.0505, np.linspace(0.053, 0.07, 5)]
    span = []
    for m in rates:
        _, X = mutation.trajectory(A, [0.4, 0.3, 0.3], 4000, None, m, 40_001)
        span.append((X[-8000:, 0].min(), X[-8000:, 0].max()))
    span = np.array(span)
    ax.fill_between(rates, span[:, 0], span[:, 1], color=BLUE, alpha=0.18, lw=0)
    ax.plot(rates, span, "o-", color=BLUE, ms=3.5, lw=1)
    ax.axvline(limit, color=VERMILION, lw=1, ls="--")
    ax.text(limit + 0.001, 0.8, r"$\mu_c = 0.05$", color=VERMILION)
    ax.axhline(1 / 3, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel=r"switching rate $\mu$", ylabel="range of the share of Rock", ylim=(0, 1), xlim=(0, 0.07))
    ax.set_title("Rock-Paper-Scissors, win 1, loss 1.9")
    panel_letter(ax, "c")

    ax = axes[1, 1]
    for correct, colour in ((1.0, GREY), (0.85, VERMILION), (0.7, BLUE)):
        t, x = mutation.delayed_trajectory(STAG, 0.45, 8.0, 240, correct, 0.0, (False, True), 0.05)
        ax.plot(t, x, color=colour, label=f"$q={correct:g}$")
    ax.set(xlabel="time", ylabel="share of cooperators", ylim=(0, 0.8), xlim=(0, 240))
    ax.set_title(r"Defectors use old information, $\tau=8$")
    ax.legend(loc="lower right", bbox_to_anchor=(1.0, 0.12))
    panel_letter(ax, "d")
    save(fig, OUT, "fig01_mutation")


# ----------------------------------------------------------------------
def fig02_hedge():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    ax = axes[0, 0]
    horizon = np.array([10, 30, 100, 300, 1000, 3000, 10000])
    rng, n = np.random.default_rng(3), 2
    random, nasty = [], []
    for T in horizon:
        eta, score, x_all, U = hedge.best_rate(T, n), np.zeros(n), [], np.zeros((T, n))
        for t in range(T):
            x = softmax(score, eta)
            U[t, int(x[0] >= 0.5)] = 1.0
            score += U[t]
            x_all.append(x)
        nasty.append(hedge.regret(U, np.array(x_all))[-1])
        runs = [rng.random((T, n)) for _ in range(40)]
        random.append(np.mean([hedge.regret(u, hedge.play(u, eta))[-1] for u in runs]))
    ax.loglog(horizon, np.sqrt(horizon * np.log(n) / 2), color="black", lw=1.2, label=r"bound $\sqrt{T\ln n/2}$")
    ax.loglog(horizon, nasty, "o-", ms=4, color=VERMILION, label="opponent who punishes the leader")
    ax.loglog(horizon, random, "s-", ms=4, color=BLUE, label="random payoffs")
    ax.set(xlabel="rounds $T$", ylabel="regret after $T$ rounds", ylim=(0.5, 200))
    ax.set_title("Regret of Hedge, two actions")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "a")

    ax = axes[0, 1]
    rounds = 3000
    for eta, colour in ((0.05, SKY), (0.1, BLUE)):
        X, Y = hedge.self_play(PENNIES, -PENNIES, [0.6, 0.4], [0.5, 0.5], eta, rounds)
        t = np.unique(np.logspace(0, np.log10(rounds), 220).astype(int))
        now = [hedge.duality_gap(PENNIES, X[i - 1], Y[i - 1]) for i in t]
        cx, cy = X.cumsum(axis=0), Y.cumsum(axis=0)
        mean = [hedge.duality_gap(PENNIES, cx[i - 1] / i, cy[i - 1] / i) for i in t]
        ax.loglog(t, now, color=colour, lw=0.9, ls="--")
        ax.loglog(t, mean, color=colour, label=rf"$\eta={eta}$")
    ax.plot([], [], color="black", ls="--", lw=0.9, label="strategies of the round")
    ax.plot([], [], color="black", label="average strategies")
    ax.set(xlabel="round", ylabel="gain from deviating", ylim=(5e-3, 4))
    ax.set_title("Matching Pennies: averages settle, play does not")
    ax.legend(loc="lower left", fontsize=8)
    panel_letter(ax, "b")

    ax = axes[1, 0]
    G = np.array([[1.0, 0.6], [2.2, 0.0]])
    for eta in np.linspace(3, 12, 700):
        orbit = np.unique(hedge.attractor(G, eta, 0.3, 1500, 150).round(5))
        ax.plot(np.full(len(orbit), eta), orbit, ",", color=BLUE, alpha=0.6, rasterized=True)
    ax.axhline(1 / 3, color=VERMILION, lw=0.9, ls="--")
    ax.text(3.1, 0.355, "time average, always 1/3", color=VERMILION, fontsize=8.5)
    ax.axvline(5, color=GREY, lw=0.8, ls=":")
    ax.set(xlabel=r"learning rate $\eta$", ylabel="shares visited", xlim=(3, 12), ylim=(0, 1))
    ax.set_title("One population playing a Snowdrift game")
    panel_letter(ax, "c")

    ax = axes[1, 1]
    t = np.linspace(0, 40, 801)
    for gap, colour in ((0.25, SKY), (0.5, BLUE)):
        ax.semilogy(t, 1 / (1 + np.exp(gap * t)), color=colour, label=f"entropy, disadvantage {gap}")
        flat = np.maximum(0, (1 - gap * t) / 2)
        ax.semilogy(t[flat > 0], flat[flat > 0], color=colour, ls="--", label=f"quadratic, disadvantage {gap}")
    ax.set(xlabel="time", ylabel="probability of the dominated action", ylim=(1e-6, 1), xlim=(0, 40))
    ax.set_title("The penalty decides how fast bad actions vanish")
    ax.legend(loc="upper right", fontsize=8)
    panel_letter(ax, "d")
    save(fig, OUT, "fig02_hedge")


# ----------------------------------------------------------------------
def fig03_own_payoffs():
    fig, axes = plt.subplots(2, 3, figsize=(13.2, 7.6), gridspec_kw={"wspace": 0.32, "hspace": 0.4})
    ax = axes[0, 0]
    alphas = np.array([0.03, 0.05, 0.08, 0.12, 0.2, 0.3, 0.45, 0.6, 0.8])
    fine = np.linspace(0.02, 0.9, 200)
    for x0, colour in ((0.5, BLUE), (0.1, VERMILION)):
        ax.plot(fine, [bandits.cross_lock_in(0.6, 0.4, a, x0) for a in fine], color=colour, label=f"start at {x0}")
        sim = [(bandits.cross_runs(0.6, 0.4, a, x0, 4000, seed=5) > 0.5).mean() for a in alphas]
        ax.plot(alphas, sim, "o", ms=5, mfc="white", mec=colour)
    ax.set(xlabel=r"learning rate $\alpha$", ylabel="ends at the better action", ylim=(0, 1.02), xlim=(0, 0.92))
    ax.set_title("Cross learning locks in")
    ax.legend(loc="lower left")
    panel_letter(ax, "a")

    ax = axes[0, 1]
    tau, alpha = 0.4, 0.002

    def simulate():
        X, Y = bandits.q_learning(PENNIES, -PENNIES, alpha, tau, 60_000, [0.9, 0.1], [0.5, 0.5], seed=4, record=20)
        return {"x": X[:, 0], "y": Y[:, 0]}

    sim = cached(DATA, "q_learners_pennies", simulate)
    ax.plot(sim["x"], sim["y"], color=SKY, lw=0.6, alpha=0.9, label="two Q-learners")
    f = faq_rhs(PENNIES, -PENNIES, 1.0, tau)
    sol = solve_ivp(f, (0, 60), [0.9, 0.1, 0.5, 0.5], t_eval=np.linspace(0, 60, 3000), rtol=1e-9, atol=1e-11)
    ax.plot(sol.y[0], sol.y[2], color=BLUE, lw=1.6, label="mean dynamic")
    ax.plot(0.5, 0.5, "o", color="black", ms=4)
    ax.set(xlabel="player 1, probability of heads", ylabel="player 2, probability of heads", xlim=(0, 1), ylim=(0, 1), aspect="equal")
    ax.set_title(rf"Q-learning in Matching Pennies, $\tau={tau}$")
    ax.legend(loc="lower left", fontsize=8)
    panel_letter(ax, "b", dx=-0.2)

    ax = axes[0, 2]
    for A, colour, label in (([[2, 0], [0, 1]], BLUE, "payoffs 2 and 1"), ([[1, 0], [0, 1]], GREEN, "payoffs 1 and 1")):
        points = [(t, x, s) for t in np.linspace(0.02, 0.9, 700) for x, s in bandits.logit_equilibria(A, t)]
        for stable in (True, False):
            p = np.array([(t, x) for t, x, s in points if s == stable])
            ax.plot(p[:, 0], p[:, 1], ".", ms=1.8 if stable else 0.7, color=colour, label=label if stable else None)
    ax.axvline(0.3212, color=BLUE, lw=0.8, ls=":")
    ax.axvline(0.5, color=GREEN, lw=0.8, ls=":")
    ax.set(xlabel=r"temperature $\tau$", ylabel="logit equilibria $x$", xlim=(0, 0.9), ylim=(0, 1))
    ax.set_title("Exploration removes equilibria")
    ax.legend(loc="lower right", markerscale=6)
    panel_letter(ax, "c")

    ax = axes[1, 0]
    rates, rounds, gamma = [0.7, 0.5, 0.4], 12_000, 0.05

    def exp3_runs():
        return {"p": np.array([bandits.exp3(rates, rounds, gamma, s)[0][::60, 0] for s in range(40)])}

    p = cached(DATA, "exp3_runs", exp3_runs)["p"]
    t = np.arange(rounds)[::60]
    ax.plot(t, p[:12].T, color=SKY, lw=0.6, alpha=0.8)
    ax.plot(t, p.mean(axis=0), color=BLUE, lw=1.8, label="mean of 40 learners")
    ax.plot(t, bandits.exp3_mean_path(rates, rounds, gamma)[::60, 0], color="black", ls="--", lw=1.3, label="replicator with exploration")
    full = (1 - gamma) * bandits.softmax_rows(gamma * np.arange(rounds)[:, None] * np.array(rates))[::60, 0] + gamma / 3
    ax.plot(t, full, color=VERMILION, lw=1.2, label="Hedge, all payoffs seen")
    ax.set(xlabel="round", ylabel="probability of the best action", ylim=(0, 1), xlim=(0, 5000))
    ax.set_title(r"EXP3, success rates 0.7, 0.5, 0.4")
    ax.legend(loc="lower right", fontsize=8)
    panel_letter(ax, "d")

    ax = axes[1, 1]
    risk = np.linspace(0, 1, 200)                       # Dr'/(Dr' - Dg'): the usual threshold of the Stag Hunt
    for k, colour in ((1, GREY), (2, SKY), (5, BLUE), (25, PURPLE)):
        ax.plot(risk, 1 - (1 - risk) ** (1 / k), color=colour, label=rf"$\kappa={k}$")
    ax.set(xlabel=r"usual threshold $(P-S)/(P-S+R-T)$", ylabel="threshold of lenient learners", xlim=(0, 1), ylim=(0, 1))
    ax.set_title("Leniency enlarges the good basin")
    ax.legend(loc="upper left")
    panel_letter(ax, "e")

    ax = axes[1, 2]
    for rule, colour, label in (("iga", GREY, "constant rate"), ("wolf", BLUE, "win or learn fast"), ("wpl", VERMILION, "weighted learner")):
        z = bandits.gradient_path(PENNIES, -PENNIES, 0.8, 0.5, rule, 0.5, 1.0, t_end=14 if rule != "wpl" else 40)
        ax.plot(z[:, 0], z[:, 1], color=colour, lw=1.2, label=label)
    ax.plot(0.5, 0.5, "o", color="black", ms=4)
    ax.set(xlabel="player 1, probability of heads", ylabel="player 2, probability of heads", xlim=(0, 1), ylim=(0, 1), aspect="equal")
    ax.set_title("Gradient learners in Matching Pennies")
    ax.legend(loc="lower left", fontsize=8)
    panel_letter(ax, "f", dx=-0.2)
    save(fig, OUT, "fig03_own_payoffs")


# ----------------------------------------------------------------------
def fig04_states():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    pennies, dilemma = temporal.two_state_matching_pennies(), temporal.two_state_prisoners_dilemma()
    X0 = temporal.policies([[0.01, 0.3], [0.99, 0.4]])
    ax = axes[0, 0]
    for kind, colour, label in (("actor-critic", VERMILION, "actor-critic"), ("sarsa", BLUE, "SARSA")):
        path = temporal.learn(pennies, X0, 1500, 0.02, 5.0, 0.1, kind)
        ax.plot([pennies.mean_rewards(X)[0] for X in path], color=colour, lw=1.1, label=label)
    ax.axhline(0.5, color=GREY, lw=0.7, ls=":")
    ax.set(xlabel="learning step", ylabel="mean reward of player 1", ylim=(0, 1), xlim=(0, 1500))
    ax.set_title(r"Matching Pennies with two states, $\alpha=0.02$")
    ax.legend(loc="lower right")
    panel_letter(ax, "a")

    ax = axes[0, 1]
    path = temporal.learn(pennies, X0, 700, 0.8, 5.0, 0.1, "actor-critic")
    r = np.array([pennies.mean_rewards(X)[0] for X in path])
    stop = temporal.learn(pennies, X0, 700, 0.8, 5.0, 0.1, "actor-critic", 1e-6)
    ax.plot(r, color=VERMILION, lw=0.9)
    ax.axvline(len(stop) - 1, color="black", lw=1, ls="--")
    ax.annotate("a stopping rule of $10^{-6}$\nends the run here", (len(stop) - 1, 0.62), (150, 0.8), fontsize=8.5,
                arrowprops={"arrowstyle": "->", "lw": 0.8})
    ax.set(xlabel="learning step", ylabel="mean reward of player 1", ylim=(0, 1.02), xlim=(0, 700))
    ax.set_title(r"Actor-critic, $\alpha=0.8$: corners are left again")
    panel_letter(ax, "b")

    ax = axes[1, 0]
    gammas = np.linspace(0, 0.95, 39)
    for start, style in (([[0.5, 0.5], [0.5, 0.5]], ":"), ([[0.51, 0.49], [0.49, 0.51]], "-")):
        for kind, colour in (("sarsa", BLUE), ("actor-critic", VERMILION)):
            level = [dilemma.mean_rewards(temporal.learn(dilemma, temporal.policies(start), 8000, 0.2, 5.0, g, kind, 1e-10)[-1]).mean()
                     for g in gammas]
            ax.plot(gammas, level, style, color=colour)
    for style, colour, label in (("-", BLUE, "SARSA"), ("-", VERMILION, "actor-critic"), ("-", "black", "start 0.51 and 0.49"), (":", "black", "equal start")):
        ax.plot([], [], style, color=colour, label=label)
    ax.axhline(3.5, color=GREY, lw=0.8, ls="--")
    ax.text(0.02, 3.6, "always cooperate", color=GREY, fontsize=8.5)
    ax.set(xlabel=r"discount factor $\gamma$", ylabel="mean reward per player", ylim=(1, 5.6), xlim=(0, 0.95))
    ax.set_title("Prisoner's Dilemma with two states")
    ax.legend(loc="upper left", fontsize=8)
    panel_letter(ax, "c")

    ax = axes[1, 1]
    batches = np.array([10, 30, 100, 300, 1000, 3000])
    start = temporal.policies([[0.3, 0.3], [0.7, 0.4]])

    def errors():
        out = np.empty((2, len(batches)))
        for a, alpha in enumerate((0.05, 0.2)):
            limit = temporal.learn(pennies, start, 200, alpha, 5.0, 0.9, "sarsa")
            for b, K in enumerate(batches):
                d = [temporal.batch_learners(pennies, start, 200, int(K), alpha, 5.0, 0.9, "sarsa", s) - limit for s in range(6)]
                out[a, b] = np.sqrt(np.mean(np.array(d)[:, 100:] ** 2))
        return {"error": out}

    err = cached(DATA, "batch_errors", errors)["error"]
    for a, (alpha, colour) in enumerate(((0.05, SKY), (0.2, BLUE))):
        ax.loglog(batches, err[a], "o-", ms=4.5, color=colour, label=rf"$\alpha={alpha}$")
    ax.loglog(batches, err[1, 2] * np.sqrt(100 / batches), color="black", lw=0.9, ls="--", label=r"$\propto 1/\sqrt{K}$")
    ax.set(xlabel="interactions per update $K$", ylabel="distance from the limit")
    ax.set_title("Finite batches")
    ax.legend()
    panel_letter(ax, "d")
    save(fig, OUT, "fig04_states")


# ----------------------------------------------------------------------
def fig05_dilemmas():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    ax = axes[0, 0]
    five = social.tipping_game(5, impact=-20)
    keep, leave = social.tipping_thresholds(5, impact=-20)
    others = np.arange(5)
    for gamma, style, tone in ((0.2, ":", 0.6), (0.9, "-", 1.0)):
        c, d = social.schelling(five, gamma)
        ax.plot(others, c, "o" + style, color=BLUE, ms=4, alpha=tone, label=rf"cooperate, $\gamma={gamma}$")
        ax.plot(others, d, "s" + style, color=VERMILION, ms=4, alpha=tone, label=rf"defect, $\gamma={gamma}$")
    ax.set(xlabel="cooperating co-players", ylabel="discounted payoff", xticks=others)
    ax.set_title("Schelling diagram, five players")
    ax.legend(fontsize=7.8, loc="lower right")
    panel_letter(ax, "a")

    ax = axes[0, 1]
    game = social.tipping_game()
    gammas = np.r_[np.linspace(0.0, 0.7, 60), np.linspace(0.7, 0.995, 200)]
    path = []
    for g in gammas:
        R, S, T, P = social.discounted_payoffs(game, g)
        path.append(((T - R) / (R - P), (P - S) / (R - P)))
    path = np.array(path)
    ax.axhline(0, color="black", lw=0.7)
    ax.axvline(0, color="black", lw=0.7)
    ax.plot(path[:, 0], path[:, 1], color=PURPLE, lw=1.8)
    keep, leave = social.tipping_thresholds()
    for g, shift in ((0.0, (-36, 4)), (0.5, (6, -4)), (keep, (7, -2)), (0.9, (-8, -15)), (leave, (-22, 9))):
        R, S, T, P = social.discounted_payoffs(game, g)
        x, y = (T - R) / (R - P), (P - S) / (R - P)
        ax.plot(x, y, "o", ms=5, color=PURPLE)
        ax.annotate(rf"$\gamma={g:.3g}$", (x, y), shift, textcoords="offset points", fontsize=8.5)
    for text, xy in (("Prisoner's Dilemma", (0.15, 1.95)), ("Stag Hunt", (-0.85, 1.95)), ("Harmony", (-0.85, -0.42))):
        ax.text(*xy, text, color=GREY, fontsize=9)
    ax.set(xlabel="$D_g'$ (greed)", ylabel="$D_r'$ (fear)", xlim=(-0.95, 2.4), ylim=(-0.5, 2.2))
    ax.set_title("The future moves the game through the plane")
    panel_letter(ax, "b")

    ax = axes[1, 0]
    grid = np.linspace(0.4, 0.99, 48)

    def learned():
        rng = np.random.default_rng(0)
        out = np.empty((2, len(grid)))
        starts = [temporal.policies(rng.random((2, 2))) for _ in range(30)]
        for k, guilt in enumerate((0.0, 0.2)):
            env = social.inequity_averse(social.tipping_game(), 0.0, guilt)
            for i, g in enumerate(grid):
                out[k, i] = np.mean([temporal.learn(env, X0, 6000, 0.2, 5.0, g, "actor-critic", 1e-9)[-1][:, 0, 0].mean() for X0 in starts])
        return {"share": out}

    share = cached(DATA, "tipping_learners", learned)["share"]
    for k, (guilt, colour) in enumerate(((0.0, BLUE), (0.2, GREEN))):
        low, high = social.tipping_thresholds(guilt=guilt)
        ax.plot(grid, share[k], "o-", ms=3.2, lw=1, color=colour, label=f"guilt {guilt:g}")
        ax.axvline(low, color=colour, lw=1, ls="--")
    ax.axvline(high, color="black", lw=1, ls=":")
    ax.set(xlabel=r"discount factor $\gamma$", ylabel="cooperation learned", ylim=(-0.02, 1.02), xlim=(0.4, 1))
    ax.set_title("Learners in the tipping environment")
    ax.legend(loc="upper left")
    panel_letter(ax, "c")

    ax = axes[1, 1]

    def repeated():
        noisy = social.memory_one_learners(1, -0.25, 1.25, 0, 0.3, 0.99, 0.1, 4096, 100, 400, 7)
        calm = social.memory_one_limit(1, -0.25, 1.25, 0, 0.3, 0.99, 0.1, 200, 250, 7)
        return {"noisy": noisy, "calm": calm}

    data = cached(DATA, "memory_one_learners", repeated)
    steps = np.arange(len(data["noisy"]))
    for k, (name, colour) in enumerate((("always defect", VERMILION), ("GRIM", ORANGE), ("Win-Stay Lose-Shift", BLUE))):
        ax.plot(steps, data["noisy"][:, k], color=colour, label=name)
        ax.axhline(data["calm"][k], color=colour, lw=0.9, ls="--")
    ax.set(xlabel="updates (4096 rounds each)", ylabel="share of pairs", ylim=(0, 1.02), xlim=(0, len(steps) - 1))
    ax.set_title("Learners in a repeated dilemma")
    ax.legend(loc="center right", fontsize=8, bbox_to_anchor=(1.0, 0.68))
    panel_letter(ax, "d")
    save(fig, OUT, "fig05_dilemmas")


# ----------------------------------------------------------------------
def fig06_bots():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    ax = axes[0, 0]
    z = np.linspace(0, 0.999, 500)
    for beta, colour in ((0.1, SKY), (0.5, BLUE), (1.0, GREEN), (3.0, VERMILION)):
        ax.plot(z, [hybrid.zealot_level(v, beta, 1.0) for v in z], color=colour, label=rf"$\beta={beta}$")
        ax.plot(hybrid.critical_zealots(beta, 1.0), 1, "o", color=colour, ms=4.5)
    ax.set(xlabel="committed cooperators, share of all", ylabel="cooperation of the others", xlim=(0, 1), ylim=(0, 1.03))
    ax.set_title("Copied bots in a donation game, cost 1")
    ax.legend(loc="lower right", bbox_to_anchor=(0.8, 0.12))
    panel_letter(ax, "a")

    ax = axes[0, 1]
    for N, colour in ((50, SKY), (100, BLUE), (200, PURPLE)):
        shares = np.arange(int(0.3 * N), int(0.95 * N) + 1)
        ax.semilogy(shares / N, [hybrid.absorption_time(N, int(s), 1.0, 1.0) for s in shares], color=colour, label=f"$N={N}$")
    ax.axvline(hybrid.critical_zealots(1.0, 1.0), color=VERMILION, lw=1, ls="--")
    ax.text(0.645, 1e7, r"$1-e^{-\beta c}$", color=VERMILION)
    ax.set(xlabel="committed cooperators, share of all", ylabel="rounds until all cooperate", ylim=(1, 1e9), xlim=(0.3, 0.95))
    ax.set_title(r"Waiting time in finite populations, $\beta=1$")
    ax.legend()
    panel_letter(ax, "b")

    ax = axes[1, 0]
    snow = Game2x2(R=1, S=0.5, T=1.2, P=0)
    grid = np.linspace(0, 0.95, 120)
    for phi, copied, colour, style, label in ((0.0, False, VERMILION, "-", "defecting bots, met only"), (1.0, False, BLUE, "-", "cooperating bots, met only"),
                                              (0.0, True, VERMILION, "--", "defecting bots, also copied"), (1.0, True, BLUE, "--", "cooperating bots, also copied")):
        level = [max(x for x, s in hybrid.rest_points(snow, b, phi, 5.0, copied, 2001) if s) for b in grid]
        ax.plot(grid, level, style, color=colour, label=label)
    ax.set(xlabel="bots, share of all", ylabel="cooperation of the others", ylim=(-0.02, 1.02), xlim=(0, 0.95))
    ax.set_title(r"Snowdrift game, $\beta=5$")
    ax.legend(loc="lower left", fontsize=7.8)
    panel_letter(ax, "c")

    ax = axes[1, 1]
    stag = Game2x2(R=1, S=-0.2, T=0.6, P=0)
    for copied, colour, label in ((False, BLUE, "met only"), (True, GREEN, "also copied")):
        lines = {True: [], False: []}
        for b in np.linspace(0, 0.45, 400):
            for x, s in hybrid.rest_points(stag, b, 1.0, 5.0, copied, 4001):
                lines[s].append((b, x))
        for s, pts in lines.items():
            pts = np.array(pts)
            ax.plot(pts[:, 0], pts[:, 1], ".", ms=2.4 if s else 0.8, color=colour, label=label if s else None)
    ax.set(xlabel="cooperating bots, share of all", ylabel="cooperation of the others", ylim=(-0.02, 1.02), xlim=(0, 0.45))
    ax.set_title(r"Stag Hunt, $\beta=5$: how many bots tip the group")
    ax.legend(loc="center right", markerscale=5)
    panel_letter(ax, "d")
    save(fig, OUT, "fig06_bots")


# ----------------------------------------------------------------------
def fig07_measuring():
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4), gridspec_kw={"wspace": 0.3, "hspace": 0.42})
    ax = axes[0, 0]
    counts = empirical.compositions(2, 2)
    table = np.zeros((3, 2))
    for row, c in enumerate(counts):
        for i in np.nonzero(c)[0]:
            rest = c.copy()
            rest[i] -= 1
            table[row, i] = SNOW[i, np.nonzero(rest)[0][0]]
    x = np.linspace(0.001, 0.999, 300)
    for rule, colour, label in ((empirical.focal_payoffs, BLUE, "average per player"), (empirical.expected_payoffs, VERMILION, "average per group")):
        diff = np.array([np.subtract(*rule(counts, table, [v, 1 - v])) for v in x])
        ax.plot(x, x * (1 - x) * diff, color=colour, label=label)
        root = x[np.nonzero(np.diff(np.sign(diff)))[0][0]]
        ax.plot(root, 0, "o", color=colour, ms=5.5)
    ax.axhline(0, color="black", lw=0.7)
    ax.set(xlabel="share of cooperators $x$", ylabel=r"$\dot x$", xlim=(0, 1))
    ax.set_title("Two ways to average a payoff table")
    ax.legend(loc="lower left")
    panel_letter(ax, "a", dx=-0.18)

    ax = axes[0, 1]
    A = np.array([[0.6, 0.0], [1.0, 0.2]])                                    # Prisoner's Dilemma with payoffs in [0, 1]
    n = np.unique(np.logspace(0, 3.6, 24).astype(int))
    for spread, colour in ((0.2, SKY), (0.5, BLUE)):
        ax.semilogx(n, [empirical.chance_of_right_replies(A, spread, int(k), 4000) for k in n], "o-", ms=3.5, color=colour,
                    label=f"standard deviation {spread}")
    bound = [np.prod([1 - 2 * np.exp(-2 * 0.1**2 * k)] * 4).clip(0) if 2 * np.exp(-2 * 0.1**2 * k) < 1 else 0 for k in n]
    ax.semilogx(n, bound, color=VERMILION, ls="--", label=r"guarantee, $\varepsilon=0.1$")
    ax.axvline(hoeffding_samples(0.1, 0.05, 4), color=GREY, lw=0.8, ls=":")
    ax.set(xlabel="games per entry", ylabel="all best replies are right", ylim=(0, 1.02))
    ax.set_title("How many games are enough?")
    ax.legend(loc="lower left", fontsize=7.8, bbox_to_anchor=(-0.01, 0.02))
    panel_letter(ax, "b")

    ax = axes[1, 0]
    agent = [0.97, 0.05, 0.1, 0.03]
    partners = (([1, 1, 1, 1], BLUE, "cooperating partner"), ([0.5] * 4, VERMILION, "random partner"))
    for shift, (partner, colour, label) in zip((-0.12, 0.12), partners):
        play = empirical.transcript(agent, partner, 200, 0.0, 11)
        mean, low, high, visits = empirical.estimate_memory_one(play[:, 0], play[:, 1])
        pos = np.arange(4) + shift
        ax.errorbar(pos, mean, [mean - low, high - mean], fmt="o", ms=5, color=colour, capsize=3, label=label)
        for p, h, v in zip(pos, high, visits):
            ax.text(p, min(h, 1) + 0.02, str(v), ha="center", fontsize=7.5, color=colour)
    ax.plot(np.arange(4), agent, "k_", ms=22, mew=1.5, label="true value")
    ax.set(xticks=np.arange(4), ylim=(-0.03, 1.16), ylabel="probability of cooperation")
    ax.set_xticklabels(empirical.CONTEXTS)
    ax.set_xlabel("outcome of the previous round (own action first)")
    ax.set_title("A strategy read from 200 rounds")
    ax.legend(loc="center", fontsize=8, bbox_to_anchor=(0.6, 0.62))
    panel_letter(ax, "c")

    ax = axes[1, 1]
    error = np.logspace(-4, -0.6, 80)
    for name, p, colour in (("GRIM", [1, 0, 0, 0], VERMILION), ("Tit-for-Tat", [1, 0, 1, 0], ORANGE),
                            ("generous, forgives 1/3", [1, 1 / 3, 1, 1 / 3], GREEN), ("Win-Stay Lose-Shift", [1, 0, 0, 1], BLUE)):
        ax.semilogx(error, [empirical.long_run_cooperation(p, p, e) for e in error], color=colour, label=name)
    ax.set(xlabel="probability of a slip per action", ylabel="cooperation with a copy of itself", ylim=(0, 1.02), xlim=(1e-4, 0.25))
    ax.set_title("What unforgiving agents do to each other")
    ax.legend(loc="center left", fontsize=8, bbox_to_anchor=(0.0, 0.27))
    panel_letter(ax, "d")
    save(fig, OUT, "fig07_measuring")


FIGURES = [fig01_mutation, fig02_hedge, fig03_own_payoffs, fig04_states, fig05_dilemmas, fig06_bots, fig07_measuring]

if __name__ == "__main__":
    run(FIGURES)
