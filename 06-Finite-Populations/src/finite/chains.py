"""Transition probabilities for two strategies A and B in a population of N players.

A game is a 2x2 payoff matrix ((a, b), (c, d)): A earns a against A and b against B,
B earns c against A and d against B. State i = number of A players.
"""

from __future__ import annotations

import numpy as np


def payoffs(M, N: int):
    """Mean payoffs (pi_A, pi_B) in the states i = 0..N, without self-interaction."""
    (a, b), (c, d) = np.asarray(M, dtype=float)
    i = np.arange(N + 1, dtype=float)
    return (a * (i - 1) + b * (N - i)) / (N - 1), (c * i + d * (N - i - 1)) / (N - 1)


def advantage(M, N: int) -> np.ndarray:
    """Payoff advantage of A over B for i = 1..N-1."""
    pa, pb = payoffs(M, N)
    return (pa - pb)[1:N]


def moran(M, N: int, beta: float, u: float = 0.0, fitness: str = "exponential"):
    """Moran process: T+ and T- for i = 0..N.

    One player reproduces with probability proportional to fitness, the offspring
    mutates to the other strategy with probability u and replaces a random player.
    fitness = exp(beta * payoff) or 1 - beta + beta * payoff ("linear").
    """
    pa, pb = payoffs(M, N)
    i = np.arange(N + 1, dtype=float)
    if fitness == "exponential":
        shift = np.maximum(pa, pb)
        fa, fb = np.exp(beta * (pa - shift)), np.exp(beta * (pb - shift))
    else:
        fa, fb = 1 - beta + beta * pa, 1 - beta + beta * pb
        if min(fa[1:].min(), fb[:N].min()) <= 0:
            raise ValueError("linear fitness must stay positive; reduce beta")
    fa, fb = np.where(i > 0, fa, 0), np.where(i < N, fb, 0)
    total = i * fa + (N - i) * fb
    pick_a = i * fa / total
    born_a = pick_a * (1 - u) + (1 - pick_a) * u
    return born_a * (N - i) / N, (1 - born_a) * i / N


def fermi_process(M, N: int, beta: float, u: float = 0.0):
    """Pairwise comparison: a random player explores (probability u) or imitates.

    Imitation: compare with a random other player and copy with the Fermi probability.
    Exploration: adopt the other strategy.
    """
    pa, pb = payoffs(M, N)
    i = np.arange(N + 1, dtype=float)
    z = np.zeros(N + 1)
    z[1:N] = np.clip(beta * (pa - pb)[1:N], -700, 700)
    meet = i * (N - i) / (N * (N - 1))
    plus = (1 - u) * meet / (1 + np.exp(-z)) + u * (N - i) / N
    minus = (1 - u) * meet / (1 + np.exp(z)) + u * i / N
    return plus, minus
