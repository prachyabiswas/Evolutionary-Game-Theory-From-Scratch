"""Pair approximation on k-regular graphs, structure coefficients and fast-changing networks."""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


def structure_coefficient(k: int, update: str = "db", N: float = np.inf) -> float:
    """sigma of k-regular graphs in sigma R + S > T + sigma P (weak selection, large N unless given)."""
    if update == "db":
        return (k + 1 - 4 * k / N) / (k - 1)   # exact for vertex-transitive graphs
    if update == "bd":
        return 1 - 2 / N
    if update == "im":                         # imitation: the own strategy competes too
        if np.isfinite(N):
            raise NotImplementedError("only the limit of large N is implemented for imitation")
        return (k + 3) / (k + 1)
    raise ValueError(update)


def critical_ratio_from_sigma(sigma: float) -> float:
    """b/c > (sigma + 1)/(sigma - 1) for the donation game."""
    return np.inf if sigma <= 1 else (sigma + 1) / (sigma - 1)


def graph_payoff_shift(A, k: int, update: str = "db") -> np.ndarray:
    """Matrix M such that A + M in a well-mixed population mimics A on a k-regular graph.

    Ohtsuki & Nowak (2006). M is antisymmetric; it describes local competition.
    """
    A = np.asarray(A, dtype=float)
    d = np.diag(A)
    if update == "db":
        return ((k + 1) * d[:, None] + A - A.T - (k + 1) * d[None, :]) / ((k + 1) * (k - 2))
    if update == "bd":
        return (d[:, None] + A - A.T - d[None, :]) / (k - 2)
    if update == "im":
        return ((k + 3) * d[:, None] + 3 * A - 3 * A.T - (k + 3) * d[None, :]) / ((k + 3) * (k - 2))
    raise ValueError(update)


def with_game_transitions(b1: float, b2: float, c: float) -> Game2x2:
    """Effective game when mutual cooperation leads to benefit b1 and everything else to b2.

    Edges change their game faster than strategies change (Su et al. 2019): pairs of
    cooperators play game 1, mixed pairs play game 2.
    """
    return Game2x2(b1 - c, -c, b2, 0.0)


def critical_benefit_with_transitions(k: int, gap: float, c: float = 1.0) -> float:
    """Critical b1 for given gap b1 - b2: k c - (k - 1)/2 * gap."""
    return k * c - 0.5 * (k - 1) * gap


def active_linking_game(g: Game2x2, form: float, cut) -> Game2x2:
    """Effective game when links form and break much faster than strategies change.

    A pair of types i and j is linked during a share form / (form + cut[i][j]) of the time, so every payoff
    is multiplied by that share (Pacheco, Traulsen & Nowak 2006). Missing links pay zero.
    """
    f = form / (form + np.asarray(cut, dtype=float))
    return Game2x2(g.R * f[0, 0], g.S * f[0, 1], g.T * f[1, 0], g.P * f[1, 1])
