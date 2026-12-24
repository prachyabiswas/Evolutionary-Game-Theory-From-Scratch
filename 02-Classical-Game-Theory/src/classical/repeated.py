"""Infinitely repeated 2x2 games with discount factor (continuation probability) delta."""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


def grim_threshold(game: Game2x2) -> float:
    """Smallest delta for which Grim against Grim is an equilibrium of a Prisoner's Dilemma.

    (T - R)/(T - P) = Dg' / (1 + Dg'): only greed matters.
    """
    dg, _ = game.scaled_dilemmas()
    return dg / (1 + dg)


def tft_threshold(game: Game2x2) -> float:
    """Smallest delta for which nobody gains by leaving Tit-for-Tat against Tit-for-Tat.

    max{(T - R)/(T - P), (T - R)/(R - S)} = max{Dg'/(1 + Dg'), Dg'/(1 + Dr')}.
    The first bound stops permanent defection, the second alternation.
    """
    dg, dr = game.scaled_dilemmas()
    return max(dg / (1 + dg), dg / (1 + dr))


def wsls_threshold(game: Game2x2) -> float:
    """Smallest delta for which Win-Stay Lose-Shift is an equilibrium: (T - R)/(R - P) = Dg'.

    Values above 1 mean that no discount factor is large enough.
    """
    dg, _ = game.scaled_dilemmas()
    return dg


def discounted_payoffs(p, q, game: Game2x2, delta: float, start=(1.0, 1.0)):
    """Normalised discounted payoffs of two memory-one strategies.

    ``p`` and ``q`` are (p_CC, p_CD, p_DC, p_DD), each seen from the player's own
    side, and ``start`` holds the two first-round cooperation probabilities.
    Returns (1 - delta) sum_t delta^t u_t for both players, computed exactly as
    (1 - delta) v0 (I - delta M)^(-1) u.
    """
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)[[0, 2, 1, 3]]
    M = np.stack([p * q, p * (1 - q), (1 - p) * q, (1 - p) * (1 - q)], axis=1)
    a, b = start
    v0 = np.array([a * b, a * (1 - b), (1 - a) * b, (1 - a) * (1 - b)])
    weights = (1 - delta) * np.linalg.solve((np.eye(4) - delta * M).T, v0)
    u1 = np.array([game.R, game.S, game.T, game.P])
    u2 = np.array([game.R, game.T, game.S, game.P])
    return float(weights @ u1), float(weights @ u2)


def best_memory_one_deviation(q, game: Game2x2, delta: float, start_q: float = 1.0) -> float:
    """Best payoff any strategy can earn against the memory-one strategy ``q``.

    Against a fixed memory-one co-player the problem is a Markov decision
    process on the four outcomes, so some deterministic memory-one strategy
    (plus a first move) is optimal; all 2^5 of them are tried.
    """
    best = -np.inf
    for code in range(32):
        bits = [(code >> k) & 1 for k in range(5)]
        value, _ = discounted_payoffs(bits[:4], q, game, delta, start=(bits[4], start_q))
        best = max(best, value)
    return best
