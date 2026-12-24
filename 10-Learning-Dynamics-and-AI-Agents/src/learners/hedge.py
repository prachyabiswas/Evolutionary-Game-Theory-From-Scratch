"""Learning with full information: Hedge (multiplicative weights), regret, cycles and chaos."""

from __future__ import annotations

import numpy as np

from foundations.learning import softmax


def play(payoffs, eta) -> np.ndarray:
    """Mixed strategies used by Hedge against a T x n table of payoffs (one row per round)."""
    U = np.asarray(payoffs, dtype=float)
    past = np.vstack([np.zeros(U.shape[1]), np.cumsum(U, axis=0)[:-1]])
    rates = np.broadcast_to(np.asarray(eta, dtype=float), (len(U),))
    return np.array([softmax(s, r) for s, r in zip(past, rates)])


def regret(payoffs, x) -> np.ndarray:
    """Regret after every round: best fixed action so far minus what the learner earned."""
    U, x = np.asarray(payoffs, dtype=float), np.asarray(x, dtype=float)
    return np.cumsum(U, axis=0).max(axis=1) - np.cumsum((U * x).sum(axis=1))


def regret_bound(rounds, n: int, eta: float):
    """ln(n)/eta + eta T / 8 for payoffs in [0, 1]."""
    return np.log(n) / eta + eta * np.asarray(rounds, dtype=float) / 8.0


def best_rate(rounds: int, n: int) -> float:
    """Learning rate that minimises the bound: sqrt(8 ln(n) / T)."""
    return float(np.sqrt(8.0 * np.log(n) / rounds))


def self_play(A, B, x0, y0, eta: float, rounds: int):
    """Two Hedge learners in the bimatrix game (A, B); returns the mixed strategies of all rounds."""
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    s, r = np.log(np.asarray(x0, dtype=float)), np.log(np.asarray(y0, dtype=float))
    X, Y = np.empty((rounds, len(s))), np.empty((rounds, len(r)))
    for t in range(rounds):
        X[t], Y[t] = softmax(s), softmax(r)
        s, r = s + eta * A @ Y[t], r + eta * B.T @ X[t]
        s, r = s - s.max(), r - r.max()
    return X, Y


def duality_gap(A, x, y) -> float:
    """How much both players of the zero-sum game (A, -A) could gain together by deviating."""
    A = np.asarray(A, dtype=float)
    return float((A @ np.asarray(y)).max() - (np.asarray(x) @ A).min())


def kl(p, x) -> float:
    """Kullback-Leibler divergence D(p || x)."""
    p, x = np.asarray(p, dtype=float), np.asarray(x, dtype=float)
    keep = p > 0
    return float(np.sum(p[keep] * np.log(p[keep] / x[keep])))


def spread(x, u, eta: float) -> float:
    """ln sum_i x_i exp(eta u_i) - eta x.u, which is never negative (Jensen)."""
    x, u = np.asarray(x, dtype=float), np.asarray(u, dtype=float)
    top = u.max()
    return float(eta * top + np.log(x @ np.exp(eta * (u - top))) - eta * x @ u)


def population_map(A, x: float, eta: float) -> float:
    """One round of Hedge in a population that plays the 2x2 game A against itself."""
    (a, b), (c, d) = np.asarray(A, dtype=float)
    gap = a * x + b * (1 - x) - c * x - d * (1 - x)
    z = np.log(x) - np.log1p(-x) + eta * gap
    return float(1.0 / (1.0 + np.exp(-z)))


def largest_stable_rate(A) -> float:
    """Learning rate at which the mixed equilibrium of an anti-coordination game loses stability."""
    (a, b), (c, d) = np.asarray(A, dtype=float)
    slope = a - b - c + d
    if not (b > d and c > a):
        raise ValueError("needs an anti-coordination game (b > d and c > a)")
    x = (d - b) / slope
    return float(2.0 / (x * (1 - x) * -slope))


def attractor(A, eta: float, x0: float = 0.3, transient: int = 2000, keep: int = 200) -> np.ndarray:
    """Shares visited by the population map after a transient."""
    x = x0
    for _ in range(transient):
        x = population_map(A, x, eta)
    out = np.empty(keep)
    for i in range(keep):
        x = population_map(A, x, eta)
        out[i] = x
    return out


def project(y) -> np.ndarray:
    """Closest point of the simplex: the choice map of the quadratic (non-steep) penalty."""
    y = np.asarray(y, dtype=float)
    u = np.sort(y)[::-1]
    shift = (np.cumsum(u) - 1.0) / np.arange(1, len(y) + 1)
    k = np.nonzero(u > shift)[0][-1]
    return np.maximum(y - shift[k], 0.0)


def coarse_gap(A, B, X, Y) -> tuple[float, float]:
    """Gain of each player from the best fixed action against the average joint play of a history.

    Both numbers at or below zero make the average joint play a coarse correlated equilibrium.
    """
    A, B, X, Y = (np.asarray(m, dtype=float) for m in (A, B, X, Y))
    first = np.einsum("ti,ij,tj->t", X, A, Y).mean()
    second = np.einsum("ti,ij,tj->t", X, B, Y).mean()
    return float((A @ Y.mean(axis=0)).max() - first), float((X.mean(axis=0) @ B).max() - second)
