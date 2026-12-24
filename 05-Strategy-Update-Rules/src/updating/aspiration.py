"""Aspiration dynamics: players judge their own payoff against a level and look at nobody else."""

from __future__ import annotations

from math import comb

import numpy as np
from scipy.optimize import brentq

from foundations.markov import birth_death_stationary


def leave_probability(payoff, level: float, omega: float):
    """Probability of giving up the current strategy (Du et al. 2014)."""
    return 1 / (1 + np.exp(-omega * (level - np.asarray(payoff, dtype=float))))


# ----------------------------------------------------------------------
# d-player games with two strategies, payoffs a_k (A) and b_k (B) against k A players
# ----------------------------------------------------------------------
def expected_payoffs(a, b, x):
    """Expected payoffs of A and B in an infinite population with share x of A."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = len(a)
    k = np.arange(d)
    w = np.array([comb(d - 1, i) for i in k])
    x = np.asarray(x, dtype=float)[..., None]
    p = w * x**k * (1 - x) ** (d - 1 - k)
    return p @ a, p @ b


def drift(a, b, level: float, omega: float):
    """Mean-field change of the share of A under aspiration dynamics."""
    def f(x):
        pa, pb = expected_payoffs(a, b, x)
        return (1 - x) * leave_probability(pb, level, omega) - x * leave_probability(pa, level, omega)
    return f


def stationary_share(a, b, level: float, omega: float) -> list[float]:
    """All rest points of the mean-field aspiration dynamics in (0, 1)."""
    f = drift(a, b, level, omega)
    grid = np.linspace(1e-9, 1 - 1e-9, 2001)
    v = np.array([f(x) for x in grid])
    return [brentq(f, grid[i], grid[i + 1]) for i in np.nonzero(v[:-1] * v[1:] < 0)[0]]


def aspiration_score(a, b) -> float:
    """sum_k C(d-1, k) (a_k - b_k): positive if A is favoured by aspiration (weak selection)."""
    d = len(a)
    return float(sum(comb(d - 1, k) * (a[k] - b[k]) for k in range(d)))


def imitation_score(a, b) -> float:
    """sum_k (a_k - b_k): positive if A is favoured by imitation (weak selection, large population)."""
    return float(np.sum(np.asarray(a, dtype=float) - np.asarray(b, dtype=float)))


def finite_stationary(a, b, N: int, level: float, omega: float) -> np.ndarray:
    """Exact stationary distribution of the number of A players in a population of size N."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = len(a)
    total = comb(N - 1, d - 1)
    pa, pb = np.zeros(N + 1), np.zeros(N + 1)
    for i in range(N + 1):
        if i >= 1:
            pa[i] = sum(comb(i - 1, k) * comb(N - i, d - 1 - k) * a[k] for k in range(d)) / total
        if i <= N - 1:
            pb[i] = sum(comb(i, k) * comb(N - i - 1, d - 1 - k) * b[k] for k in range(d)) / total
    i = np.arange(N + 1)
    up = (N - i) / N * leave_probability(pb, level, omega)
    down = i / N * leave_probability(pa, level, omega)
    return birth_death_stationary(up, down)


# ----------------------------------------------------------------------
# Threshold public goods game of Du et al. (2014), Eq. (3.8)
# ----------------------------------------------------------------------
def threshold_public_goods(d: int, m: int, r: float, c: float = 1.0):
    """Payoffs when nothing is paid out below m contributors; defectors keep c above the threshold."""
    k = np.arange(d)
    a = np.where(k + 1 >= m, (k + 1) * r * c / d, 0.0)
    b = np.where(k >= m, k * r * c / d + c, 0.0)
    return a, b


def critical_multiplier_imitation(d: int, m: int) -> float:
    """Smallest r that favours cooperation under imitation: d - m."""
    return float(d - m)


def critical_multiplier_aspiration(d: int, m: int) -> float:
    """Smallest r that favours cooperation under aspiration dynamics."""
    s = sum(comb(d - 1, k) for k in range(m, d))
    return d * s / (s + m * comb(d - 1, m - 1))


# ----------------------------------------------------------------------
# Two aspiring learners in a repeated game (Bush-Mosteller, as in Macy & Flache 2002)
# ----------------------------------------------------------------------
def bush_mosteller(payoffs, level: float, rate: float, rounds: int, runs: int, p0: float = 0.5, seed: int = 0):
    """Probability of cooperation of two learners in many independent repeated games.

    payoffs = (R, S, T, P). The stimulus is (payoff - level) divided by its largest
    possible size; a satisfying move becomes more likely, a disappointing one less.
    Returns the array of cooperation probabilities, shape (runs, 2), after ``rounds``.
    """
    R, S, T, P = payoffs
    scale = max(abs(v - level) for v in payoffs)
    rng = np.random.default_rng(seed)
    p = np.full((runs, 2), float(p0))
    for _ in range(rounds):
        coop = rng.random((runs, 2)) < p
        other = coop[:, ::-1]
        pay = np.where(coop, np.where(other, R, S), np.where(other, T, P))
        s = rate * (pay - level) / scale
        chosen = np.where(coop, p, 1 - p)                         # probability of the move just made
        chosen = np.where(s >= 0, chosen + (1 - chosen) * s, chosen + chosen * s)
        p = np.where(coop, chosen, 1 - chosen)
    return p
