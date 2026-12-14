"""Draw every figure used in the Module 01 notes.

Usage (from the module folder):
    python scripts/make_figures.py            # all figures
    python scripts/make_figures.py fig05      # only figures whose name contains "fig05"

Figures are written to ``figures/``.
"""

from __future__ import annotations

import pathlib
import sys

import matplotlib
import matplotlib.ticker

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

MODULE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(MODULE / "src"))

from foundations.dde import late_amplitude, solve_dde  # noqa: E402
from foundations.feedback import (  # noqa: E402
    EnvironmentalGame, tilman_rhs, weitz_interior, weitz_logit_rhs, weitz_rhs)
from foundations.games import EXAMPLES, Game2x2  # noqa: E402
from foundations.maps import kl_divergence, mwu_two_player, replicator_two_player  # noqa: E402
from foundations.graphs import (  # noqa: E402
    complete_graph, critical_benefit_cost, cycle_graph, double_star, stars_on_complete_hubs,
    transitive_benefit_cost)
from foundations.markov import (  # noqa: E402
    aspiration_rates, birth_death_stationary, equalizer_strategy, fermi, memory_one_payoffs, zd_strategy)
from foundations.multiplayer import (  # noqa: E402
    gain_coefficients, gain_function, interior_equilibria, public_goods_game, volunteers_dilemma)
from foundations.odes import integrate, logistic_exact  # noqa: E402

OUT = MODULE / "figures"

# Okabe-Ito colours: distinguishable with the common forms of colour blindness.
BLUE, ORANGE, GREEN, VERMILION = "#0072B2", "#E69F00", "#009E73", "#D55E00"
PURPLE, SKY, GREY = "#CC79A7", "#56B4E9", "#7F7F7F"

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 10,
    "axes.labelsize": 10,
    "legend.fontsize": 9,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlelocation": "left",
    "legend.frameon": False,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "figure.dpi": 100,
})


def panel_letter(ax, letter):
    ax.text(-0.14, 1.04, letter, transform=ax.transAxes, fontweight="bold", fontsize=11)


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print("wrote", OUT / f"{name}.png")


# ----------------------------------------------------------------------
def fig01_growth_models():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9))
    t = np.linspace(0, 10, 400)
    r, x0 = 1.0, 0.02
    ax = axes[0]
    ax.plot(t, x0 * np.exp(r * t), color=ORANGE, label="exponential, $x_0 e^{rt}$")
    ax.plot(t, logistic_exact(t, x0, r), color=BLUE, label="logistic, $K=1$")
    ax.axhline(1.0, color=GREY, lw=0.8, ls=":")
    ax.axhline(0.5, color=GREY, lw=0.8, ls=":")
    ax.text(5.2, 1.05, "carrying capacity $K$", color=GREY, fontsize=8)
    ax.text(5.2, 0.42, "fastest growth at $K/2$", color=GREY, fontsize=8)
    ax.set(ylim=(0, 1.25), xlabel="time $t$", ylabel="population $x(t)$")
    ax.set_title("Growth with and without a limit ($r = 1$)")
    ax.legend(loc="lower right")
    panel_letter(ax, "a")

    ax = axes[1]
    t = np.linspace(0, 12, 400)
    for c, col in [(0.5, SKY), (1.0, BLUE), (2.0, PURPLE)]:
        # donation game: dx/dt = -c x (1 - x), a logistic decay
        ax.plot(t, logistic_exact(t, 0.99, -c), color=col, label=f"cost $c = {c:g}$")
    ax.set(ylim=(0, 1.02), xlabel="time $t$", ylabel="fraction of cooperators $x$")
    ax.set_title("Donation game: cooperators decay logistically")
    ax.legend(loc="upper right")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig01_growth_models")


# ----------------------------------------------------------------------
def fig02_phase_lines():
    fig, axes = plt.subplots(1, 4, figsize=(7.6, 2.4), sharey=True)
    x = np.linspace(0, 1, 400)
    order = ["prisoners_dilemma", "chicken", "stag_hunt", "harmony"]
    for ax, key in zip(axes, order):
        g = EXAMPLES[key]
        dg, dr = g.scaled_dilemmas()
        ax.axhline(0, color="black", lw=0.8)
        ax.plot(x, g.replicator(x), color=BLUE)
        rest = [0.0, 1.0] + ([g.interior_equilibrium()] if g.interior_equilibrium() else [])
        stable = g.stable_states()
        for p in rest:
            filled = any(np.isclose(p, s) for s in stable)
            ax.plot(p, 0, "o", ms=7, mec=VERMILION, mfc=VERMILION if filled else "white", mew=1.5,
                    zorder=5, clip_on=False)
        # arrows on the axis show the direction of motion
        for xa in np.linspace(0.08, 0.92, 5):
            if any(abs(xa - p) < 0.06 for p in rest):
                continue
            d = np.sign(g.replicator(xa))
            if d != 0:
                ax.annotate("", xy=(xa + 0.05 * d, 0), xytext=(xa - 0.05 * d, 0),
                            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5))
        ax.set_title(f"{g.classify().split(' (')[0]}\n$D_g'={dg:.1f},\\ D_r'={dr:.1f}$", fontsize=9)
        ax.set_xlabel("cooperators $x$")
        ax.set_xticks([0, 0.5, 1])
    axes[0].set_ylabel(r"$\dot{x}$")
    fig.text(0.5, -0.06, "filled circle: stable rest point   open circle: unstable   arrows: direction of motion",
             ha="center", fontsize=8, color=GREY)
    fig.tight_layout()
    save(fig, "fig02_phase_lines_2x2")


# ----------------------------------------------------------------------
def fig03_linear_phase_portraits():
    cases = [
        ("Saddle", np.array([[1.0, 1.0], [4.0, 1.0]])),
        ("Stable node", np.array([[-2.0, 1.0], [0.0, -1.0]])),
        ("Stable spiral", np.array([[-1.0, 2.0], [-2.0, -1.0]])),
        ("Center", np.array([[0.0, 1.0], [-1.0, 0.0]])),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(7.6, 2.3))
    g = np.linspace(-2, 2, 25)
    X, Y = np.meshgrid(g, g)
    for ax, (name, A) in zip(axes, cases):
        U = A[0, 0] * X + A[0, 1] * Y
        V = A[1, 0] * X + A[1, 1] * Y
        ax.streamplot(X, Y, U, V, density=0.8, color=BLUE, linewidth=0.8, arrowsize=0.8)
        vals, vecs = np.linalg.eig(A)
        if np.all(np.isreal(vals)):
            for v in vecs.T:
                v = np.real(v) / np.linalg.norm(np.real(v))
                ax.plot([-2.2 * v[0], 2.2 * v[0]], [-2.2 * v[1], 2.2 * v[1]], color=VERMILION, lw=1.2)
        ax.plot(0, 0, "o", color="black", ms=4)
        tr, det = np.trace(A), np.linalg.det(A)
        ax.set_title(f"{name}\n$\\tau={tr:g},\\ \\Delta={det:g}$", fontsize=9)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), xticks=[], yticks=[], aspect="equal")
        for s in ("top", "right"):
            ax.spines[s].set_visible(True)
    fig.text(0.5, -0.04, "straight lines: eigenvector directions (shown when the eigenvalues are real)",
             ha="center", fontsize=8, color=GREY)
    fig.tight_layout()
    save(fig, "fig03_linear_phase_portraits")


# ----------------------------------------------------------------------
def rps_rhs(a, b):
    A = np.array([[0.0, -b, a], [a, 0.0, -b], [-b, a, 0.0]])

    def rhs(_t, x):
        f = A @ x
        return x * (f - x @ f)

    return rhs


def ternary(X):
    X = np.atleast_2d(X)
    return X[:, 1] + 0.5 * X[:, 2], np.sqrt(3) / 2 * X[:, 2]


def draw_simplex(ax):
    ax.plot([0, 1, 0.5, 0], [0, 0, np.sqrt(3) / 2, 0], color="black", lw=0.8)
    ax.text(-0.04, -0.06, "Rock", ha="center", va="top", fontsize=8)
    ax.text(1.04, -0.06, "Paper", ha="center", va="top", fontsize=8)
    ax.text(0.5, np.sqrt(3) / 2 + 0.04, "Scissors", ha="center", va="bottom", fontsize=8)
    ax.set(xlim=(-0.12, 1.12), ylim=(-0.14, 1.0), aspect="equal")
    ax.axis("off")


def fig04_rps_simplex():
    cases = [(1.2, 1.0, "win > loss: spiral in"), (1.0, 1.0, "win = loss: closed orbits"),
             (0.8, 1.0, "win < loss: spiral out")]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.6))
    for ax, (a, b, label) in zip(axes, cases):
        draw_simplex(ax)
        T = 120 if a != b else 30
        for x0, col in [([0.6, 0.25, 0.15], BLUE), ([0.4, 0.33, 0.27], ORANGE)]:
            _, X = integrate(rps_rhs(a, b), x0, (0, T), h=0.01)
            u, v = ternary(X)
            ax.plot(u, v, color=col, lw=0.9)
            ax.plot(*ternary(np.array(x0)), "o", color=col, ms=3)
        ax.plot(*ternary(np.full(3, 1 / 3)), "o", color=VERMILION, ms=4)
        ax.set_title(f"$a={a:g},\\ b={b:g}$\n{label}", fontsize=9)
    fig.tight_layout()
    save(fig, "fig04_rps_simplex")


# ----------------------------------------------------------------------
def fig05_delay_hopf():
    g = EXAMPLES["chicken"]
    x_star, tau_c = g.interior_equilibrium(), g.critical_delay()

    def rhs(_t, x, xd):
        return x * (1 - x) * g.payoff_difference(xd)

    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9))
    ax = axes[0]
    for factor, col in [(0.8, BLUE), (1.2, VERMILION)]:
        tau = round(factor * tau_c, 1)
        t, X = solve_dde(rhs, x_star + 0.02, tau=tau, t_end=400.0, h=0.05)
        ax.plot(t, X[:, 0], color=col, lw=1.0, label=f"$\\tau = {factor:g}\\,\\tau_c$")
    ax.axhline(x_star, color=GREY, ls=":", lw=0.8)
    ax.text(400, x_star + 0.005, "$x^*$", color=GREY, fontsize=8, ha="right", va="bottom")
    ax.set(xlabel="time $t$", ylabel="cooperators $x(t)$", ylim=(0, 1.0))
    ax.set_title(f"Delayed Snowdrift game, $\\tau_c = {tau_c:.2f}$")
    ax.legend(loc="upper left", ncol=2)
    panel_letter(ax, "a")

    ax = axes[1]
    factors = np.round(np.arange(0.70, 1.62, 0.06), 2)
    amps = []
    for factor in factors:
        tau = round(factor * tau_c, 1)
        t, X = solve_dde(rhs, x_star + 0.02, tau=tau, t_end=2000.0, h=0.1)
        amps.append(late_amplitude(X[:, 0], 0.15) / 2)
    ax.plot(factors, amps, "o-", color=BLUE, ms=4)
    ax.axvline(1.0, color=VERMILION, ls="--", lw=1)
    ax.text(0.98, 0.25, "predicted Hopf point\n$\\tau = \\tau_c$", color=VERMILION,
            fontsize=8, va="center", ha="right")
    ax.set(xlabel=r"delay relative to prediction, $\tau/\tau_c$", ylabel="oscillation amplitude")
    ax.set_title("Limit cycle appears at the predicted delay")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig05_delay_hopf")


# ----------------------------------------------------------------------
def fig06_mwu_vs_replicator():
    A = np.array([[1.0, -1.0], [-1.0, 1.0]])  # matching pennies, player 1 wants to match
    B = -A
    x0, y0 = np.array([0.7, 0.3]), np.array([0.5, 0.5])
    eta, steps = 0.1, 600
    xs, ys = mwu_two_player(A, B, x0, y0, eta, steps)
    _, Z = integrate(replicator_two_player(A, B), np.concatenate([x0, y0]), (0, eta * steps), h=0.01)
    avg_x = np.cumsum(xs[:, 0]) / np.arange(1, steps + 2)
    avg_y = np.cumsum(ys[:, 0]) / np.arange(1, steps + 2)

    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.0))
    ax = axes[0]
    ax.plot(xs[:, 0], ys[:, 0], color=VERMILION, lw=0.8, label=f"Hedge, $\\eta={eta:g}$")
    ax.plot(Z[:, 0], Z[:, 2], color=BLUE, lw=1.6, label="replicator (continuous)")
    ax.plot(avg_x, avg_y, color=GREEN, lw=1.2, label="Hedge time average")
    ax.plot(0.5, 0.5, "*", color="black", ms=9, label="Nash equilibrium")
    ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal",
           xlabel="player 1: P(heads)", ylabel="player 2: P(heads)")
    ax.set_title("Matching Pennies")
    ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=8)
    panel_letter(ax, "a")

    ax = axes[1]
    p = np.array([0.5, 0.5])
    kl_mwu = [kl_divergence(p, x) + kl_divergence(p, y) for x, y in zip(xs, ys)]
    t_cont = np.linspace(0, eta * steps, Z.shape[0])
    kl_cont = [kl_divergence(p, z[:2]) + kl_divergence(p, z[2:]) for z in Z]
    ax.plot(eta * np.arange(steps + 1), kl_mwu, color=VERMILION, label="Hedge")
    ax.plot(t_cont, kl_cont, color=BLUE, label="replicator")
    ax.set(xlabel=r"time ($\eta \times$ iterations)", ylabel="KL divergence to equilibrium")
    ax.set_title("Continuous time conserves it; Hedge increases it")
    ax.legend(loc="upper left")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig06_mwu_vs_replicator")


# ----------------------------------------------------------------------
def fig07_fermi_aspiration():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9))
    ax = axes[0]
    d = np.linspace(-3, 3, 300)
    for K, col in [(0.1, VERMILION), (0.5, BLUE), (2.0, GREEN)]:
        ax.plot(d, fermi(d, K), color=col, label=f"$K = {K:g}$")
    ax.axhline(0.5, color=GREY, ls=":", lw=0.8)
    ax.set(xlabel=r"payoff advantage of the model, $\pi_y - \pi_x$", ylabel="probability to imitate")
    ax.set_title("Fermi rule: noise $K$ softens imitation")
    ax.legend(loc="upper left")
    panel_letter(ax, "a")

    ax = axes[1]
    game = Game2x2(R=1.0, S=-0.3, T=0.6, P=0.0)  # Stag Hunt with R + S > T + P
    N = 50
    for omega, col in [(0.1, GREEN), (2.0, BLUE), (8.0, VERMILION)]:
        tp, tm = aspiration_rates(game, N, omega, aspiration=0.5)
        psi = birth_death_stationary(tp, tm)
        ax.plot(np.arange(N + 1) / N, psi, color=col, label=f"$\\omega = {omega:g}$")
    ax.set(xlabel="fraction of cooperators $i/N$", ylabel="stationary probability")
    ax.set_title("Aspiration dynamics, Stag Hunt ($N = 50$)")
    ax.legend(loc="upper left")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig07_fermi_aspiration")


# ----------------------------------------------------------------------
def fig08_numerical_methods():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9))
    ax = axes[0]
    r, x0, T = 1.0, 0.1, 5.0
    hs = np.array([0.4, 0.2, 0.1, 0.05, 0.025, 0.0125])
    for method, col in [("euler", VERMILION), ("heun", ORANGE), ("rk4", BLUE)]:
        errs = []
        for h in hs:
            _, X = integrate(lambda _t, x: r * x * (1 - x), x0, (0, T), h, method)
            errs.append(abs(X[-1, 0] - logistic_exact(T, x0, r)))
        ax.loglog(hs, errs, "o-", color=col, ms=4, label={"euler": "Euler", "heun": "Heun", "rk4": "RK4"}[method])
    for order, y0 in [(1, 3e-2), (4, 2e-6)]:
        ax.loglog(hs, y0 * (hs / hs[0]) ** order, color=GREY, ls=":", lw=0.8)
    ax.text(0.42, 3e-2, "slope 1", color=GREY, fontsize=8, va="center")
    ax.text(0.42, 2e-6, "slope 4", color=GREY, fontsize=8, va="center")
    ax.set_xticks(hs[::-1], [f"{h:g}" for h in hs[::-1]])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlim(0.009, 0.9)
    ax.set(xlabel="step size $h$", ylabel="error at $t = 5$")
    ax.set_title("Global error of fixed-step methods")
    ax.legend(loc="lower right")
    panel_letter(ax, "a")

    ax = axes[1]
    x0 = [0.5, 0.3, 0.2]
    H0 = np.prod(x0)
    for method, h, col in [("euler", 0.05, VERMILION), ("rk4", 0.05, BLUE)]:
        t, X = integrate(rps_rhs(1.0, 1.0), x0, (0, 100), h, method)
        ax.plot(t, np.prod(X, axis=1) / H0, color=col, label=f"{ {'euler': 'Euler', 'rk4': 'RK4'}[method]}, $h = {h:g}$")
    ax.set(xlabel="time $t$", ylabel=r"$x_1 x_2 x_3$ relative to start")
    ax.set_title("A conserved quantity exposes integrator drift")
    ax.legend(loc="lower left")
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig08_numerical_methods")


# ----------------------------------------------------------------------
def fig09_feedback_games():
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.9))
    theta, eps = 2.0, 0.1

    ax = axes[0, 0]
    game = EnvironmentalGame.weitz_symmetric(R=3, S=0, T=5, P=1)
    for z0, col in [((0.4, 0.45), BLUE), ((0.5, 0.4), SKY), ((0.7, 0.3), GREEN), ((0.8, 0.15), ORANGE)]:
        _, X = integrate(weitz_rhs(game, theta, eps), z0, (0, 25), 0.002, "rk4")
        ax.plot(X[:, 0], X[:, 1], color=col, lw=1.1)
    xs, ns = weitz_interior(theta)
    ax.plot(xs, ns, "*", color="black", ms=8)
    ax.annotate("", xy=(0.95, 0.62), xytext=(0.97, 0.38),
                arrowprops=dict(arrowstyle="->", color=GREY, lw=1))
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="cooperators $x$", ylabel="environment $n$")
    ax.set_title("Symmetric feedback: neutral cycles")
    panel_letter(ax, "a")

    ax = axes[0, 1]
    cycling = EnvironmentalGame(R0=3.5, S0=1, T0=2, P0=0.05, R1=4, S1=1, T1=4.5, P1=2)
    logit0 = np.log(np.array([0.4, 0.45]) / np.array([0.6, 0.55]))
    t, W = integrate(weitz_logit_rhs(cycling, theta, eps), logit0, (0, 300), 0.01, "rk4")
    X = 1 / (1 + np.exp(-np.clip(W, -700, 700)))
    ax.plot(t, X[:, 0], color=BLUE, lw=1.1, label="cooperators $x$")
    ax.plot(t, X[:, 1], color=GREEN, lw=1.1, label="environment $n$")
    ax.set(xlim=(0, 300), ylim=(-0.03, 1.32), xlabel="time $t$", ylabel="fraction")
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_title("Asymmetric feedback: heteroclinic cycle")
    ax.legend(loc="upper center", ncol=2, fontsize=8)
    panel_letter(ax, "b")

    tilman = EnvironmentalGame(R0=2, S0=1, T0=0, P0=0, R1=3, S1=0, T1=4, P1=2)
    ax = axes[1, 0]
    for e, col, lab in [(0.1, BLUE, r"$\varepsilon = 0.1$: limit cycle"), (0.4, ORANGE, r"$\varepsilon = 0.4$: stable focus")]:
        t, X = integrate(tilman_rhs(tilman, e), (0.3, 0.75), (0, 300), 0.02, "rk4")
        ax.plot(X[:, 0], X[:, 1], color=col, lw=1.0, label=lab)
    ax.plot(0.5, 0.5, "o", color="black", ms=4)
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="low-impact players $x$", ylabel="environment $n$")
    ax.set_title("Decaying resource (Tilman et al.)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=8)
    panel_letter(ax, "c")

    ax = axes[1, 1]
    eps_values = np.array([0.05, 0.1, 0.15, 0.2, 0.22, 0.235, 0.245, 0.249, 0.252, 0.26, 0.28, 0.32])
    amp = []
    for e in eps_values:
        t, X = integrate(tilman_rhs(tilman, e), (0.45, 0.5), (0, 4000), 0.02, "rk4")
        amp.append(np.ptp(X[t > 3000, 0]))
    ax.plot(eps_values, amp, "o-", color=BLUE, ms=4)
    ax.axvline(0.25, color=GREY, ls="--", lw=0.9)
    ax.text(0.255, 0.85, r"$\varepsilon_{crit} = 1/4$", color=GREY, fontsize=8)
    ax.set(xlim=(0.03, 0.33), ylim=(-0.03, 1.05), xlabel=r"feedback speed $\varepsilon$",
           ylabel="late range of $x(t)$")
    ax.set_title("A supercritical Hopf bifurcation")
    panel_letter(ax, "d")
    fig.tight_layout()
    save(fig, "fig09_feedback_games")


def fig10_zd_and_multiplayer():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.1))
    game = Game2x2(R=3, S=0, T=5, P=1)
    ax = axes[0]
    corners = np.array([[3, 3], [5, 0], [1, 1], [0, 5], [3, 3]])  # (s_Y, s_X): CC, CD, DD, DC
    ax.fill(corners[:, 0], corners[:, 1], color=GREY, alpha=0.12, lw=0)
    ax.plot([0, 5], [0, 5], color=GREY, ls=":", lw=0.8)
    rng = np.random.default_rng(0)
    opponents = rng.uniform(0, 1, size=(300, 4))
    extortioner = zd_strategy(game, chi=3, kappa=game.P)
    equalizer = equalizer_strategy(game, 0.9, 0.1)
    for strat, col, lab in [(extortioner, BLUE, r"extortioner, $\chi = 3$"), (equalizer, ORANGE, "equalizer, $s_Y = 2$")]:
        pts = np.array([memory_one_payoffs(strat, q, game, error=0.0)[:2] for q in opponents])
        ax.plot(pts[:, 1], pts[:, 0], "o", color=col, ms=2.5, alpha=0.7, label=lab)
    ax.set(xlim=(-0.2, 5.2), ylim=(-0.2, 5.2), xlabel="co-player's payoff $s_Y$", ylabel="ZD player's payoff $s_X$")
    ax.set_aspect("equal")
    ax.set_title("ZD strategies vs random co-players")
    ax.legend(loc="upper right", fontsize=8, handletextpad=0.2)
    panel_letter(ax, "a")

    ax = axes[1]
    x = np.linspace(0, 1, 400)
    cases = [
        (gain_coefficients(*volunteers_dilemma(5, 2.0, 1.0)), BLUE, "volunteer's dilemma, $d = 5$"),
        (np.array([1, -3, 3, -1.2]), ORANGE, r"$\beta = (1, -3, 3, -1.2)$, $d = 4$"),
        (gain_coefficients(*public_goods_game(5, 3.0)), GREEN, "public goods, $d = 5$, $r = 3$"),
    ]
    ax.axhline(0, color=GREY, lw=0.8)
    for beta, col, lab in cases:
        ax.plot(x, gain_function(beta, x), color=col, lw=1.2, label=lab)
        for xs, kind in interior_equilibria(beta):
            ax.plot(xs, 0, "o", ms=5, color=col, mfc=col if kind == "stable" else "white", zorder=3)
    ax.set(xlim=(0, 1), ylim=(-1.3, 1.1), xlabel="frequency of A, $x$", ylabel="gain function $g(x)$")
    ax.set_title("Multiplayer gain functions")
    ax.legend(loc="lower left", fontsize=7.5)
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig10_zd_and_multiplayer")


def fig11_graphs():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9))
    ax = axes[0]
    leaves = np.array([3, 5, 10, 20, 40, 80])
    two = [critical_benefit_cost(double_star(L)) for L in leaves]
    three = [critical_benefit_cost(stars_on_complete_hubs(3, L)) for L in leaves]
    ax.plot(leaves, two, "o-", color=BLUE, ms=4, label="two stars, hubs joined")
    ax.plot(leaves, three, "s-", color=ORANGE, ms=4, label="three stars, hubs complete")
    ax.axhline(2.5, color=BLUE, ls="--", lw=0.8)
    ax.axhline(2.0, color=ORANGE, ls="--", lw=0.8)
    ax.text(115, 2.5, "5/2", color=BLUE, va="center", fontsize=8)
    ax.text(115, 2.0, "2", color=ORANGE, va="center", fontsize=8)
    ax.set_xscale("log")
    ax.set_xlim(2.6, 105)
    ax.set_xticks(leaves, [str(L) for L in leaves])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set(xlabel="leaves per star", ylabel=r"critical ratio $(b/c)^\ast$", ylim=(1.8, 3.6))
    ax.set_title("Joining stars rescues cooperation")
    ax.legend(loc="upper right", fontsize=8)
    panel_letter(ax, "a")

    ax = axes[1]
    Ns = np.arange(5, 31)
    computed = [critical_benefit_cost(cycle_graph(N)) for N in Ns]
    ax.plot(Ns, [transitive_benefit_cost(N, 2) for N in Ns], color=GREY, lw=1, label="$(N-2)/(N/2-2)$")
    ax.plot(Ns, computed, "o", color=BLUE, ms=3.5, label="cycle, coalescence times")
    ax.axhline(2, color=GREY, ls=":", lw=0.8)
    ax.set(xlabel="population size $N$", ylabel=r"critical ratio $(b/c)^\ast$", ylim=(0, 13))
    ax.set_title("Cycle graph: exact threshold tends to $k = 2$")
    ax.legend(loc="upper right", fontsize=8)
    panel_letter(ax, "b")
    fig.tight_layout()
    save(fig, "fig11_graphs")


FIGURES = [fig01_growth_models, fig02_phase_lines, fig03_linear_phase_portraits, fig04_rps_simplex,
           fig05_delay_hopf, fig06_mwu_vs_replicator, fig07_fermi_aspiration, fig08_numerical_methods,
           fig09_feedback_games, fig10_zd_and_multiplayer, fig11_graphs]

if __name__ == "__main__":
    wanted = sys.argv[1:]
    for make in FIGURES:
        if not wanted or any(w in make.__name__ for w in wanted):
            make()
