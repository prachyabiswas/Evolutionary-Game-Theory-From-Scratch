"""From recorded play to games and strategies: empirical payoff tables, sample sizes, estimated strategies."""

from __future__ import annotations

from itertools import combinations_with_replacement
from math import factorial

import numpy as np
from scipy.stats import beta as beta_distribution

from foundations.markov import stationary_distribution

CONTEXTS = ("CC", "CD", "DC", "DD")


# --- payoff tables ---------------------------------------------------------------------------------

def compositions(strategies: int, players: int) -> np.ndarray:
    """All ways to distribute the players over the strategies, one row of counts each."""
    rows = [np.bincount(c, minlength=strategies) for c in combinations_with_replacement(range(strategies), players)]
    return np.array(rows)


def expected_payoffs(counts, payoffs, x) -> np.ndarray:
    """Mean payoff of every strategy in a population x, from a table with one row per composition.

    Compositions are weighted by their multinomial probability and by the chance that the strategy occurs.
    """
    counts, payoffs, x = np.asarray(counts), np.asarray(payoffs, dtype=float), np.asarray(x, dtype=float)
    p = counts[0].sum()
    weight = np.array([factorial(p) / np.prod([factorial(k) for k in row]) for row in counts])
    prob = weight * np.prod(np.where(counts > 0, x, 1.0) ** counts, axis=1)
    present = counts > 0
    seen = 1 - (1 - x) ** p
    return np.divide((prob[:, None] * present * payoffs).sum(axis=0), seen, out=np.zeros(len(x)), where=seen > 0)


def focal_payoffs(counts, payoffs, x) -> np.ndarray:
    """Mean payoff of a player who uses strategy i while the other p - 1 players are drawn from x."""
    counts, payoffs, x = np.asarray(counts), np.asarray(payoffs, dtype=float), np.asarray(x, dtype=float)
    p, n = int(counts[0].sum()), counts.shape[1]
    out = np.zeros(n)
    for row, u in zip(counts, payoffs):
        for i in np.nonzero(row)[0]:
            rest = row.copy()
            rest[i] -= 1
            w = factorial(p - 1) / np.prod([factorial(k) for k in rest])
            out[i] += w * np.prod(np.where(rest > 0, x, 1.0) ** rest) * u[i]
    return out


def sampled_table(mean, spread: float, games: int, rng) -> np.ndarray:
    """Averages of ``games`` noisy observations of every entry of a payoff table."""
    mean = np.asarray(mean, dtype=float)
    return mean + rng.normal(0.0, spread / np.sqrt(games), mean.shape)


def same_picture(A, B, tolerance: float = 0.0) -> bool:
    """Do two tables have the same best replies, column by column?"""
    return bool(np.all(np.argmax(A, axis=0) == np.argmax(np.asarray(B) + tolerance, axis=0)))


def chance_of_right_replies(A, spread: float, games: int, trials: int = 2000, seed: int = 0) -> float:
    """Probability that all best replies are identified from ``games`` observations per entry."""
    rng = np.random.default_rng(seed)
    return float(np.mean([same_picture(A, sampled_table(A, spread, games, rng)) for _ in range(trials)]))


def counterparts(A, B) -> tuple[np.ndarray, np.ndarray]:
    """The two symmetric games of the bimatrix game (A, B): A is solved for y, the transpose of B for x."""
    return np.asarray(A, dtype=float), np.asarray(B, dtype=float).T


# --- strategies from transcripts --------------------------------------------------------------------

def transcript(p, q, rounds: int, error: float = 0.0, seed: int = 0, start: str = "CC") -> np.ndarray:
    """Actions (1 = cooperate) of two memory-one players; every action is flipped with probability ``error``."""
    rng = np.random.default_rng(seed)
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    s = CONTEXTS.index(start)
    out = np.empty((rounds, 2), dtype=int)
    for t in range(rounds):
        a = [rng.random() < p[s], rng.random() < q[(0, 2, 1, 3)[s]]]
        a = [bool(v) ^ (rng.random() < error) for v in a]
        out[t] = a
        s = 2 * (1 - out[t, 0]) + (1 - out[t, 1])
    return out


def count_contexts(own, other) -> tuple[np.ndarray, np.ndarray]:
    """(cooperations, visits) after each of the outcomes CC, CD, DC, DD of the previous round."""
    own, other = np.asarray(own, dtype=int), np.asarray(other, dtype=int)
    s = 2 * (1 - own[:-1]) + (1 - other[:-1])
    visits = np.bincount(s, minlength=4)
    return np.bincount(s, weights=own[1:], minlength=4).astype(int), visits


def estimate_memory_one(own, other, prior: float = 0.5, level: float = 0.95):
    """Posterior means and credible intervals of (p_CC, p_CD, p_DC, p_DD) under Beta(prior, prior)."""
    k, n = count_contexts(own, other)
    a, b = k + prior, n - k + prior
    tail = (1 - level) / 2
    return a / (a + b), beta_distribution.ppf(tail, a, b), beta_distribution.ppf(1 - tail, a, b), n


def long_run_cooperation(p, q, error: float = 0.0) -> float:
    """Cooperation rate of p against q in a long game with execution errors."""
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    p, q = (1 - error) * p + error * (1 - p), (1 - error) * q + error * (1 - q)
    q = q[[0, 2, 1, 3]]
    M = np.stack([p * q, p * (1 - q), (1 - p) * q, (1 - p) * (1 - q)], axis=1)
    w = stationary_distribution(M)
    return float(w[0] + w[1])


def posterior_cooperation(own, other, partner, error: float = 0.01, draws: int = 2000, prior: float = 0.5,
                          seed: int = 0) -> np.ndarray:
    """Draws of the long-run cooperation of the estimated strategy against a given partner."""
    rng = np.random.default_rng(seed)
    k, n = count_contexts(own, other)
    P = rng.beta(k + prior, n - k + prior, size=(draws, 4))
    return np.array([long_run_cooperation(p, partner, error) for p in P])
