"""Social dilemmas with n players: linear public goods games, equal or unequal."""

from __future__ import annotations

import numpy as np


def payoffs(contributions, endowments, productivities):
    """Payoffs of one round of the linear public goods game of Hauser et al. (2019), Eq. 1.

    Player j contributes the fraction x_j of the endowment e_j; contributions are
    multiplied by r_j and shared equally: u_i = (1/n) sum_j r_j e_j x_j + (1 - x_i) e_i.
    """
    x, e, r = (np.asarray(v, dtype=float) for v in (contributions, endowments, productivities))
    return np.sum(r * e * x) / len(e) + (1 - x) * e


def is_social_dilemma(endowments, productivities) -> bool:
    """True if free-riding is dominant for everyone and full contribution maximises welfare."""
    r, e = np.asarray(productivities, dtype=float), np.asarray(endowments, dtype=float)
    n = len(e)
    return bool(np.all(r[e > 0] < n) and np.all(r[e > 0] > 1))


def feasibility_threshold(endowments, productivities) -> float:
    """Smallest continuation probability for which full cooperation is an equilibrium.

    Grim is an equilibrium iff (delta / n) sum_{j != i} r_j e_j >= (1 - r_i / n) e_i
    for every player with a positive endowment (Hauser et al. 2019, Eq. 2). Values
    above 1 mean that full cooperation is never feasible.
    """
    e, r = np.asarray(endowments, dtype=float), np.asarray(productivities, dtype=float)
    n = len(e)
    total = np.sum(r * e)
    need = [(1 - r[i] / n) * e[i] * n / (total - r[i] * e[i]) if total > r[i] * e[i] else np.inf
            for i in range(n) if e[i] > 0]
    return float(max(need))


def most_cooperative_split(r1: float, r2: float) -> tuple[float, float]:
    """Endowment ratio e1/e2 that minimises the threshold for two players, and that threshold.

    e1/e2 = sqrt(r2 (2 - r2) / (r1 (2 - r1))) (Hauser et al. 2019, Eq. 4). At this split
    both players are equally tempted, and the threshold is sqrt((2-r1)(2-r2)/(r1 r2)).
    """
    ratio = np.sqrt(r2 * (2 - r2) / (r1 * (2 - r1)))
    return float(ratio), float(np.sqrt((2 - r1) * (2 - r2) / (r1 * r2)))
