"""Voluntary participation and institutional incentives in large populations.

States are x = (cooperators, defectors, loners). Payoffs follow from random groups of n players.
"""

from __future__ import annotations

from math import factorial

import numpy as np
from scipy.integrate import solve_ivp


def compositions(total: int, parts: int):
    """All tuples of ``parts`` non-negative integers that sum to ``total``."""
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first, *rest)


def expected_payoffs(group_payoff, n: int, x) -> np.ndarray:
    """Exact expected payoffs by enumeration: group_payoff(s, others) with the co-players' counts."""
    x = np.asarray(x, dtype=float)
    out = np.zeros(len(x))
    for others in compositions(n - 1, len(x)):
        weight = factorial(n - 1)
        for count, share in zip(others, x):
            weight *= share**count / factorial(count)
        if weight:
            out += weight * np.array([group_payoff(s, others) for s in range(len(x))])
    return out


# ----------------------------------------------------------------------
# Public goods game with loners (Hauert et al. 2002)
# ----------------------------------------------------------------------
def loner_group(r: float, sigma: float, c: float = 1.0):
    """Payoff in one group. A single participant acts like a loner."""
    def payoff(s, others):
        nc, nd, _ = others
        if s == 2:
            return sigma
        nc, nd = nc + (s == 0), nd + (s == 1)
        if nc + nd == 1:
            return sigma
        return r * c * nc / (nc + nd) - c * (s == 0)
    return payoff


def loner_payoffs(x, n: int, r: float, sigma: float) -> np.ndarray:
    """Closed form of the same game with c = 1."""
    x = np.asarray(x, dtype=float)
    xc, xd, z = x
    if z >= 1 - 1e-12:
        return np.array([sigma, sigma, sigma])
    series = (1 - z**n) / (1 - z)
    pd = sigma * z ** (n - 1) + r * xc / (1 - z) * (1 - series / n)
    pc = pd - (1 + (r - 1) * z ** (n - 1) - r / n * series)
    return np.array([pc, pd, sigma])


def loner_balance(n: int, r: float) -> float | None:
    """Share of loners at which cooperators and defectors do equally well (exists for r > 2)."""
    def f(z):
        return 1 + (r - 1) * z ** (n - 1) - r / n * (1 - z**n) / (1 - z)
    z = np.linspace(1e-6, 1 - 1e-6, 100001)
    v = f(z)
    k = np.nonzero(np.sign(v[1:]) != np.sign(v[:-1]))[0]
    if len(k) == 0:
        return None
    lo, hi = z[k[0]], z[k[0] + 1]
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if np.sign(f(mid)) == np.sign(f(lo)) else (lo, mid)
    return float(lo)


# ----------------------------------------------------------------------
# Institutions (Sasaki, Brannstrom, Dieckmann & Sigmund 2012)
# ----------------------------------------------------------------------
def institution_group(r: float, c: float, fee: float, incentive: float, kind: str):
    """Contributions are multiplied by r and shared by the other participants; loners get 0.

    The institution spends m * incentive in a group of m participants: shared by the cooperators
    ("reward") or taken from the defectors ("penalty"). A single willing player finds no game.
    """
    def payoff(s, others):
        nc, nd, _ = others
        if s == 2 or nc + nd == 0:
            return 0.0
        m = nc + nd + 1
        value = r * c * nc / (m - 1) - fee
        if s == 0:
            return value - c + (m * incentive / (nc + 1) if kind == "reward" else 0.0)
        return value - (m * incentive / (nd + 1) if kind == "penalty" else 0.0)
    return payoff


def compulsory_gain(x, n: int, c: float, incentive: float, kind: str):
    """P_C - P_D when all n players must take part: -c + I (1 + x + ... + x^(n-1)) for penalties."""
    x = np.asarray(x, dtype=float)
    y = x if kind == "penalty" else 1 - x
    return -c + incentive * (y[..., None] ** np.arange(n)).sum(axis=-1)


# ----------------------------------------------------------------------
def replicator(payoffs, x0, t_end: float, points: int = 1000) -> np.ndarray:
    """Trajectory of the replicator equation for any payoff function of the state."""
    def field(t, x):
        x = np.clip(x, 0, None)
        x = x / x.sum()
        p = payoffs(x)
        return x * (p - x @ p)
    sol = solve_ivp(field, (0, t_end), np.asarray(x0, dtype=float), t_eval=np.linspace(0, t_end, points), rtol=1e-9,
                    atol=1e-12)
    return sol.y.T
