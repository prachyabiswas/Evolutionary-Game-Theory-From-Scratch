"""Social efficiency deficit: payoff at the social optimum minus payoff at the evolutionary outcome.

Payoffs are measured in the scale (payoff - P) / (R - P), so mutual defection has 0
and mutual cooperation 1. With G = Dg' - Dr' the mean payoff is (1 + G) x - G x^2.
"""

from __future__ import annotations

import numpy as np


def mean_payoff(dg, dr, x):
    g = np.asarray(dg, dtype=float) - np.asarray(dr, dtype=float)
    return (1 + g) * x - g * x**2


def social_optimum(dg, dr):
    """(share of cooperators, payoff) that maximises the mean payoff."""
    g = np.asarray(dg, dtype=float) - np.asarray(dr, dtype=float)
    safe = np.where(g > 1, g, 1.0)
    x = np.where(g > 1, (1 + safe) / (2 * safe), 1.0)
    return x, mean_payoff(dg, dr, x)


def evolutionary_payoff(dg, dr, bistable: str = "defection"):
    """Mean payoff at the outcome of the replicator equation.

    In the Stag Hunt both ends are stable; ``bistable`` chooses "defection",
    "cooperation" or "average" (weighted with the basins of attraction).
    """
    dg, dr = np.asarray(dg, dtype=float), np.asarray(dr, dtype=float)
    chicken = (dg > 0) & (dr < 0)
    x = np.where(chicken, -dr / np.where(chicken, dg - dr, 1.0), 0.0)
    out = np.where(chicken, x * (1 + dg), 0.0)
    out = np.where((dg <= 0) & (dr <= 0), 1.0, out)
    hunt = (dg < 0) & (dr > 0)
    value = {"defection": 0.0, "cooperation": 1.0}.get(bistable)
    if value is None:
        value = np.where(hunt, dg / np.where(hunt, dg - dr, 1.0), 0.0)      # size of the basin of cooperation
    return np.where(hunt, value, out)


def deficit(dg, dr, bistable: str = "defection"):
    """Social efficiency deficit divided by R - P."""
    return social_optimum(dg, dr)[1] - evolutionary_payoff(dg, dr, bistable)


def public_goods_deficit(r: float, cost: float, n: int) -> float:
    """Deficit of the linear public goods game: (r - 1) cost while 1 < r < n, else 0."""
    return (r - 1) * cost if 1 < r < n else 0.0
