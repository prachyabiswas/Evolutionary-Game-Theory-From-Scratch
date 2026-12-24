"""Symmetric games of n players with two strategies.

A game is a pair of arrays (a, b): a[j] and b[j] are the payoffs of a cooperator and of a
defector when j of the n - 1 co-players cooperate.
"""

from __future__ import annotations

import numpy as np
from scipy.special import comb


# ----------------------------------------------------------------------
# Games
# ----------------------------------------------------------------------
def public_goods(n: int, r: float, c: float = 1.0):
    j = np.arange(n)
    return r * c * (j + 1) / n - c, r * c * j / n


def synergy(n: int, b: float, c: float, w: float):
    """Each further contribution is worth w times the previous one (Hauert et al. 2006).

    With k contributors every member receives (b/n)(1 + w + ... + w^(k-1)).
    """
    value = np.concatenate([[0.0], np.cumsum(w ** np.arange(n))]) * b / n
    j = np.arange(n)
    return value[j + 1] - c, value[j]


def threshold(n: int, m: int, b: float, c: float):
    """Benefit b for all if at least m members contribute c (m = 1: volunteer's dilemma)."""
    j = np.arange(n)
    return b * (j + 1 >= m) - c, b * (j >= m)


def collective_risk(n: int, m: int, risk: float, c: float, endowment: float = 1.0):
    """Members keep their endowment if m contribute; otherwise they lose it with probability ``risk``."""
    def keep(k):
        return endowment * np.where(k >= m, 1.0, 1.0 - risk)
    j = np.arange(n)
    return keep(j + 1) - c * endowment, keep(j)


def snowdrift(n: int, m: int, b: float, c: float):
    """At least m must work and share the cost: c/k with k >= m workers, c/m otherwise (Souza et al. 2009)."""
    j = np.arange(n)
    k = j + 1
    return b * (k >= m) - np.where(k >= m, c / k, c / m), b * (j >= m)


def stag_hunt(n: int, m: int, F: float, c: float = 1.0):
    """Public goods game that pays only if at least m members contribute (Pacheco et al. 2009)."""
    j = np.arange(n)
    return F * c * (j + 1) / n * (j + 1 >= m) - c, F * c * j / n * (j >= m)


# ----------------------------------------------------------------------
# Large well-mixed populations
# ----------------------------------------------------------------------
def gain(game, x):
    """g(x) = expected payoff of a cooperator minus that of a defector: a Bernstein polynomial."""
    a, b = (np.asarray(v, dtype=float) for v in game)
    n, x = len(a), np.asarray(x, dtype=float)
    j = np.arange(n)
    weight = comb(n - 1, j) * x[..., None] ** j * (1 - x[..., None]) ** (n - 1 - j)
    return weight @ (a - b)


def sign_changes(game) -> int:
    """Sign changes in the sequence a[j] - b[j]: an upper bound for the number of interior rest points."""
    d = np.asarray(game[0], dtype=float) - np.asarray(game[1], dtype=float)
    s = np.sign(d[np.abs(d) > 1e-14])
    return int((s[1:] != s[:-1]).sum())


def rest_points(game, grid: int = 20001) -> list[tuple[float, bool]]:
    """Interior rest points of the replicator equation with their stability."""
    x = np.linspace(0, 1, grid)[1:-1]
    g = gain(game, x)
    found = []
    for i in np.nonzero(np.sign(g[1:]) != np.sign(g[:-1]))[0]:
        lo, hi = x[i], x[i + 1]
        falling = g[i] > 0 or (g[i] == 0 and g[i + 1] < 0)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if (gain(game, mid) > 0) == falling:
                lo = mid
            else:
                hi = mid
        if not found or abs(found[-1][0] - lo) > 2 / grid:
            found.append((float(lo), bool(falling)))
    return found


def trajectory(game, x0: float, t_end: float = 50.0, dt: float = 0.01) -> np.ndarray:
    x, out = x0, [x0]
    for _ in range(int(t_end / dt)):
        x += dt * x * (1 - x) * float(gain(game, x))
        out.append(x)
    return np.array(out)


# ----------------------------------------------------------------------
# Finite populations
# ----------------------------------------------------------------------
def finite_payoffs(game, N: int) -> tuple[np.ndarray, np.ndarray]:
    """Expected payoffs with i = 0..N cooperators when groups are drawn without replacement."""
    a, b = (np.asarray(v, dtype=float) for v in game)
    n = len(a)
    j = np.arange(n)
    pc, pd = np.zeros(N + 1), np.zeros(N + 1)
    total = comb(N - 1, n - 1)
    for i in range(N + 1):
        if i > 0:
            pc[i] = (comb(i - 1, j) * comb(N - i, n - 1 - j)) @ a / total
        if i < N:
            pd[i] = (comb(i, j) * comb(N - 1 - i, n - 1 - j)) @ b / total
    return pc, pd


def fermi_steps(game, N: int, beta: float, mu: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """T+ and T- for pairwise comparison with random exploration of the other strategy."""
    pc, pd = finite_payoffs(game, N)
    i = np.arange(N + 1)
    meet = i * (N - i) / (N * (N - 1))
    up = meet / (1 + np.exp(-beta * (pc - pd)))
    down = meet / (1 + np.exp(beta * (pc - pd)))
    return (1 - mu) * up + mu * (N - i) / N, (1 - mu) * down + mu * i / N


def stationary(game, N: int, beta: float, mu: float) -> np.ndarray:
    up, down = fermi_steps(game, N, beta, mu)
    log = np.concatenate([[0.0], np.cumsum(np.log(up[:-1]) - np.log(down[1:]))])
    p = np.exp(log - log.max())
    return p / p.sum()


def fixation(game, N: int, beta: float) -> float:
    """Probability that one cooperator takes over a population of defectors."""
    pc, pd = finite_payoffs(game, N)
    log = np.cumsum(-beta * (pc - pd)[1:N])
    return float(1 / (1 + np.exp(log).sum()))


def weak_selection_sums(game) -> tuple[float, float]:
    """(S1, S2) for large populations under weak selection.

    S1 = sum_j (n - j) (a_j - b_j) > 0: one cooperator fixes with probability above 1/N.
    S2 = sum_j (a_j - b_j) > 0: cooperators are the more abundant strategy.
    """
    a, b = (np.asarray(v, dtype=float) for v in game)
    j = np.arange(len(a))
    return float(((len(a) - j) * (a - b)).sum()), float((a - b).sum())
