"""Two strategies in closed form. Games are ``foundations.games.Game2x2`` objects."""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


def eigenvalues(game: Game2x2) -> dict:
    """Eigenvalues at all-D, all-C and the mixed rest point.

    lambda(0) = -Dr, lambda(1) = Dg, lambda(x*) = Dg Dr / (Dg - Dr).
    """
    out = {"all-D": -game.dr, "all-C": game.dg}
    if game.interior_equilibrium() is not None:
        out["mixed"] = game.dg * game.dr / (game.dg - game.dr)
    return out


def clock(game: Game2x2, x):
    """Time function T(x) with dT/dt = 1 along solutions.

    T(x) = -ln(x)/Dr + ln(1 - x)/Dg - (1/Dg - 1/Dr) ln|h(x)|, where
    h(x) = -Dg x - Dr (1 - x) is the payoff advantage of cooperators.
    Needs Dg and Dr different from zero.
    """
    x = np.asarray(x, dtype=float)
    dg, dr = game.dg, game.dr
    if dg == 0 or dr == 0:
        raise ValueError("needs Dg != 0 and Dr != 0")
    h = -dg * x - dr * (1 - x)
    return -np.log(x) / dr + np.log(1 - x) / dg - (1 / dg - 1 / dr) * np.log(np.abs(h))


def travel_time(game: Game2x2, start: float, end: float) -> float:
    """Exact time from ``start`` to ``end`` along the replicator equation.

    Both points must lie on the same side of the mixed rest point, with ``end``
    ahead of ``start`` in the direction of motion.
    """
    x_star = game.interior_equilibrium()
    if x_star is not None and (start - x_star) * (end - x_star) <= 0:
        raise ValueError("the mixed rest point separates the two states")
    t = float(clock(game, end) - clock(game, start))
    if t < 0:
        raise ValueError("the dynamics moves the other way")
    return t


def final_cooperation(game: Game2x2, x0: float = 0.5) -> float:
    """Long-run share of cooperators from the initial share x0."""
    h0 = float(game.payoff_difference(x0))
    x_star = game.interior_equilibrium()
    if h0 == 0:
        return x0
    up = h0 > 0
    if x_star is None:
        return 1.0 if up else 0.0
    if game.dg > game.dr:          # stable mixture
        return x_star
    return 1.0 if x0 > x_star else 0.0


def average_final_cooperation(game: Game2x2) -> float:
    """Long-run cooperation averaged over a uniformly distributed initial state."""
    stable = game.stable_states()
    if len(stable) == 1:
        return stable[0]
    return 1.0 - game.interior_equilibrium()     # Stag Hunt: size of the basin of all-C
