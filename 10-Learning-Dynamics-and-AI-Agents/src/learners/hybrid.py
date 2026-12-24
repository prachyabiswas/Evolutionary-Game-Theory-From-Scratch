"""People and machines together: committed agents, bots that are copied or only met, learners among imitators.

Shares: ``x`` is the share of cooperators among the ordinary players, ``bots`` the share of programmed
agents in the whole population and ``phi`` the probability that a programmed agent cooperates.
"""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


def gain(game: Game2x2, x, bots: float, phi: float):
    """Payoff of cooperation minus defection when bots are met like everybody else."""
    return game.payoff_difference(bots * phi + (1 - bots) * np.asarray(x, dtype=float))


def speed(game: Game2x2, x, bots: float, phi: float = 1.0, beta: float = 1.0, copied: bool = True):
    """dx/dt among ordinary players that imitate by the Fermi rule with intensity beta.

    With ``copied`` the role model is drawn from everybody, bots included; otherwise only from ordinary players.
    """
    x = np.asarray(x, dtype=float)
    up = 1 / (1 + np.exp(-beta * gain(game, x, bots, phi)))
    c = (1 - bots) * x + (bots * phi if copied else 0.0)
    d = (1 - bots) * (1 - x) + (bots * (1 - phi) if copied else 0.0)
    return (1 - x) * c * up - x * d * (1 - up)


def rest_points(game: Game2x2, bots: float, phi: float = 1.0, beta: float = 1.0, copied: bool = True,
                grid: int = 20001) -> list[tuple[float, bool]]:
    """Rest points of the ordinary players in [0, 1] as pairs (x, stable)."""
    x = (np.arange(grid) + 0.382) / grid                 # shifted, so that rest points do not hit the grid
    v = speed(game, x, bots, phi, beta, copied)
    ends = speed(game, np.array([0.0, 1.0]), bots, phi, beta, copied)
    out = [(0.0, bool(v[0] < 0))] if abs(ends[0]) < 1e-14 else []
    for i in np.nonzero(np.sign(v[:-1]) != np.sign(v[1:]))[0]:
        out.append((float(x[i] + (x[i + 1] - x[i]) * v[i] / (v[i] - v[i + 1])), bool(v[i] > 0)))
    if abs(ends[1]) < 1e-14:
        out.append((1.0, bool(v[-1] > 0)))
    return out


def zealot_level(z: float, beta: float, gap: float) -> float:
    """Cooperators among ordinary players when a share z always cooperates and defection pays ``gap`` more."""
    return float(min(1.0, z / ((1 - z) * np.expm1(beta * gap))))


def critical_zealots(beta: float, gap: float) -> float:
    """Share of committed cooperators that brings everybody to cooperation: 1 - exp(-beta gap)."""
    return float(-np.expm1(-beta * gap))


def bots_for_full_cooperation(game: Game2x2) -> tuple[float, float]:
    """(phi, smallest bot share) that makes ordinary players cooperate when bots are met but not copied.

    Snowdrift: defecting bots, share (T-R)/(T-R+S-P). Stag Hunt: cooperating bots, share (P-S)/(P-S+R-T).
    """
    g1, g0 = game.R - game.T, game.S - game.P           # gain when nobody defects / everybody defects
    if g1 >= 0 and g0 >= 0:
        return 1.0, 0.0
    if g1 < 0 and g0 <= 0:
        return 1.0, float("inf")
    tipping = g0 / (g0 - g1)
    return (0.0, 1 - tipping) if g1 < 0 else (1.0, tipping)


def absorption_time(N: int, Z: int, beta: float, gap: float) -> float:
    """Expected rounds (N updates each) until all N - Z ordinary players cooperate, starting from none.

    Z players always cooperate; a random ordinary player compares himself with a random other player.
    """
    M = N - Z
    i = np.arange(M)
    up = (M - i) / M * (i + Z) / (N - 1) / (1 + np.exp(beta * gap))
    down = i / M * (M - i) / (N - 1) / (1 + np.exp(-beta * gap))
    total, step = 0.0, 0.0
    for k in range(M):
        step = (1 + down[k] * step) / up[k]
        total += step
        if not np.isfinite(total):
            return float("inf")
    return float(total / N)


def learners_among_imitators(share: float, p: float, beta: float, gap: float) -> float:
    """Cooperators among imitators when a share of the population learns alone and cooperates with probability p."""
    up, down = 1 / (1 + np.exp(beta * gap)), 1 / (1 + np.exp(-beta * gap))
    m = 1 - share
    # (1 - x) (m x + share p) up = x (m (1 - x) + share (1 - p)) down
    a = m * (down - up)
    b = m * (up - down) - share * p * up - share * (1 - p) * down
    c = share * p * up
    roots = np.roots([a, b, c]) if abs(a) > 1e-14 else np.array([-c / b])
    ok = [r.real for r in roots if abs(r.imag) < 1e-9 and -1e-9 <= r.real <= 1 + 1e-9]
    return float(np.clip(min(ok), 0, 1))
