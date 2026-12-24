"""The five rules (and inequity aversion) as transformations of a 2x2 game.

A game is a Game2x2(R, S, T, P). Its scaled dilemma strengths are
Dg' = (T - R)/(R - P) (greed) and Dr' = (P - S)/(R - P) (fear).
"""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


# ----------------------------------------------------------------------
# Equivalent payoff matrices (Nowak 2006; Taylor & Nowak 2007; Ito & Tanimoto 2018)
# ----------------------------------------------------------------------
def direct_reciprocity(g: Game2x2, w: float) -> Game2x2:
    """Reciprocators against defectors when another round follows with probability w."""
    s = w * g.P / (1 - w)
    return Game2x2(g.R / (1 - w), g.S + s, g.T + s, g.P / (1 - w))


def indirect_reciprocity(g: Game2x2, q: float) -> Game2x2:
    """Discriminators who know the co-player's reputation with probability q."""
    return Game2x2(g.R, (1 - q) * g.S + q * g.P, (1 - q) * g.T + q * g.P, g.P)


def kin_selection(g: Game2x2, r: float) -> Game2x2:
    """Players value the payoff of a relative with weight r."""
    return Game2x2(g.R, (g.S + r * g.T) / (1 + r), (g.T + r * g.S) / (1 + r), g.P)


def group_selection(g: Game2x2, n: float, m: float) -> Game2x2:
    """m groups of maximal size n that split when they are full."""
    return Game2x2((n + m) * g.R, n * g.S + m * g.R, n * g.T + m * g.P, (n + m) * g.P)


def network_reciprocity(g: Game2x2, k: float) -> Game2x2:
    """Regular network with k > 2 neighbours, death-birth updating, weak selection."""
    H = ((k + 1) * (g.R - g.P) - g.T + g.S) / ((k + 1) * (k - 2))
    return Game2x2(g.R, g.S + H, g.T - H, g.P)


def inequity_aversion(g: Game2x2, envy: float, guilt: float) -> Game2x2:
    """Fehr-Schmidt utilities: envy = weight of earning less, guilt = weight of earning more."""
    gap = g.T - g.S
    return Game2x2(g.R, g.S - envy * gap, g.T - guilt * gap, g.P)


# ----------------------------------------------------------------------
# The same rules as affine maps of (Dg', Dr')
# ----------------------------------------------------------------------
def affine_map(rule: str, dg, dr, *p):
    """New (Dg', Dr') after a mechanism; see Chapter 02 for the derivations."""
    dg, dr = np.asarray(dg, dtype=float), np.asarray(dr, dtype=float)
    if rule in ("direct", "indirect"):
        w, = p
        return (1 - w) * dg - w, (1 - w) * dr
    if rule == "kin":
        r, = p
        return (dg - r * dr - r) / (1 + r), (dr - r * dg - r) / (1 + r)
    if rule == "group":
        n, m = p
        return (n * dg - m) / (n + m), (n * dr - m) / (n + m)
    if rule == "network":
        k, = p
        h = (k - dg - dr) / ((k + 1) * (k - 2))
        return dg - h, dr - h
    if rule == "inequity":
        envy, guilt = p
        gap = 1 + dg + dr
        return dg - guilt * gap, dr + envy * gap
    raise ValueError(rule)


def classify(dg, dr) -> np.ndarray:
    """0 Prisoner's Dilemma, 1 Chicken, 2 Stag Hunt, 3 Harmony."""
    return (np.asarray(dg) <= 0) * 2 + (np.asarray(dr) <= 0) * 1


def game_from_strengths(dg: float, dr: float, R: float = 1.0, P: float = 0.0) -> Game2x2:
    return Game2x2(R, P - dr * (R - P), R + dg * (R - P), P)


#: critical benefit-to-cost ratio of the donation game under each rule
CRITICAL_RATIO = {
    "direct": lambda w: 1 / w,
    "indirect": lambda q: 1 / q,
    "kin": lambda r: 1 / r,
    "group": lambda n, m: 1 + n / m,
    "network": lambda k: float(k),
}


def critical_continuation(g: Game2x2) -> float:
    """Smallest w for which mutual reciprocity is an equilibrium against defection: Dg'/(1 + Dg')."""
    d = (g.T - g.R) / (g.R - g.P)
    return max(0.0, d / (1 + d))


def group_selection_fixation(b: float, c: float, n: int, m: int, beta: float) -> tuple[float, float]:
    """Fixation probabilities (one cooperator, one defector) with rare group splitting.

    Within a group of n: Moran process of the donation game. Between m uniform groups:
    Moran process in which cooperative groups have the payoff b - c and others 0.
    """
    kappa = c + b / (n - 1)
    x = np.exp(beta * kappa)
    y = np.exp(-beta * (b - c))
    within_c, within_d = (x - 1) / (x**n - 1), (1 - 1 / x) / (1 - x ** (-n))
    between_c, between_d = (1 - y) / (1 - y**m), (1 / y - 1) / (y ** (-m) - 1)
    return within_c * between_c, within_d * between_d
