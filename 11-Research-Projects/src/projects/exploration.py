"""Project C: voluntary participation with exploration, on a lattice and in a mixed population.

Cooperators, defectors and loners play an optional Prisoner's Dilemma. If one player of a pair is a
loner, both receive sigma. With probability mu an update is a random choice instead of imitation.

The third strategy decides which question is asked:

- "loner"     voluntary game
- "defector"  compulsory game with a second name for defection, so that exploration brings in as many
              cooperators (one third) as in the voluntary game: the fair control
- None        compulsory game with two strategies
"""

from __future__ import annotations

from math import factorial

import numpy as np
from scipy.integrate import solve_ivp

from spatial import networks, simulate


def dilemma(b: float, sigma: float = 0.3, third: str | None = "loner") -> np.ndarray:
    """Payoffs of cooperator, defector and the third strategy with R = 1, T = b, S = P = 0."""
    A = np.array([[1.0, 0.0, sigma], [b, 0.0, sigma], [sigma, sigma, sigma]])
    if third == "loner":
        return A
    return A[:2, :2] if third is None else A[:2, :2][np.ix_([0, 1, 1], [0, 1, 1])]


def mean_dynamics(A, mu: float, K: float = 0.1, co_players: int = 4):
    """Velocity of the shares in an infinite mixed population with the rule used on the lattice.

    Both players of a comparison collect payoffs from ``co_players`` partners who are drawn at random
    for this comparison. The function returned sums over all compositions of these partners.
    """
    A = np.asarray(A, dtype=float)
    n = len(A)
    groups = np.array([g for g in np.ndindex(*(co_players + 1,) * n) if sum(g) == co_players])
    ways = np.array([factorial(co_players) / np.prod([factorial(int(k)) for k in g]) for g in groups])
    pay = groups @ A.T                                                      # payoff of strategy s in group g: pay[g, s]
    gap = pay[None, :, None, :] - pay[:, None, :, None]                     # role model (h, t) minus player (g, s)
    copy = 1 / (1 + np.exp(-np.clip(gap / K, -700, 700)))
    net = copy.transpose(0, 1, 3, 2) - copy.transpose(1, 0, 2, 3)           # [g, h, t, s]: s -> t minus t -> s

    def velocity(x):
        x = np.clip(np.asarray(x, dtype=float), 0, 1)
        w = ways * np.prod(x[None] ** groups, axis=1)
        pull = np.einsum("g,h,ghts->ts", w, w, net)                         # advantage of t over s
        return (1 - mu) * x * (pull @ x) + mu * (1 / n - x)
    return velocity


def expected_payoffs(b: float, x, sigma: float = 0.3) -> np.ndarray:
    """Average payoffs per meeting of cooperators, defectors and loners in a mixed population."""
    return dilemma(b, sigma) @ np.asarray(x, dtype=float)


def mixed_population(b: float, mu: float, sigma: float = 0.3, K: float = 0.1, third: str | None = "loner",
                     t_end: float = 4000.0, points: int = 4001) -> np.ndarray:
    """Shares over time in an infinite mixed population, started from nearly equal shares."""
    A = dilemma(b, sigma, third)
    f = mean_dynamics(A, mu, K)
    x0 = np.linspace(1.3, 0.7, len(A)) / len(A)               # not exactly equal, to avoid resting on a saddle
    sol = solve_ivp(lambda _t, x: f(x), (0, t_end), x0, rtol=1e-8, atol=1e-10,
                    t_eval=np.linspace(0, t_end, points), method="LSODA")
    return sol.y.T


def lattice(b: float, mu: float, sigma: float = 0.3, K: float = 0.1, third: str | None = "loner", L: int = 100,
            sweeps: int = 3000, seed: int = 0, graph=None) -> np.ndarray:
    """Shares after every sweep from a random initial state, on an L x L lattice or on any ``graph`` (neighbour lists)."""
    A = dilemma(b, sigma, third)
    graph = networks.square_lattice(L) if graph is None else graph
    start = np.random.default_rng(seed).integers(0, len(A), len(graph[0]) - 1)
    return simulate.imitation(graph, A, start, K=K, sweeps=sweeps, mutation=mu, seed=seed)[0]


def welfare(b: float, mu: float, sigma: float = 0.3, K: float = 0.1, third: str | None = "loner", L: int = 100,
            sweeps: int = 1000, snapshots: int = 30, gap: int = 40, seed: int = 0) -> float:
    """Mean payoff per interaction on the lattice, averaged over snapshots after a warm-up."""
    A, graph = dilemma(b, sigma, third), networks.square_lattice(L)
    state = np.random.default_rng(seed).integers(0, len(A), L * L)
    total = 0.0
    for k in range(-1, snapshots):
        _, state = simulate.imitation(graph, A, state, K=K, sweeps=sweeps if k < 0 else gap, mutation=mu, seed=seed + 7919 * (k + 2))
        if k >= 0:
            s = state.reshape(L, L)
            total += np.mean([A[s, np.roll(s, shift, axis)].mean() for axis in (0, 1) for shift in (1, -1)])
    return float(total / snapshots)


def late_mean(path, fraction: float = 0.3) -> np.ndarray:
    """Mean shares over the last part of a run."""
    path = np.asarray(path)
    return path[int((1 - fraction) * len(path)):].mean(axis=0)
