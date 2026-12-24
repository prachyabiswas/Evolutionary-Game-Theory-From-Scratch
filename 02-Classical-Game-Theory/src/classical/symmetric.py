"""Welfare and equilibrium selection in symmetric 2x2 games.

The games are ``foundations.games.Game2x2`` objects with payoffs R, S, T, P and
dilemma strengths Dg' = (T - R)/(R - P), Dr' = (P - S)/(R - P).
"""

from __future__ import annotations

import numpy as np

from foundations.games import Game2x2


def welfare(game: Game2x2, x):
    """Mean payoff of a population with cooperator fraction x.

    W(x) = R x^2 + (S + T) x (1 - x) + P (1 - x)^2.
    """
    x = np.asarray(x, dtype=float)
    return game.R * x**2 + (game.S + game.T) * x * (1 - x) + game.P * (1 - x) ** 2


def social_optimum(game: Game2x2) -> tuple[float, float]:
    """Cooperator fraction that maximises W, and the maximum.

    W is concave when S + T > R + P. Its peak lies inside (0, 1) exactly when
    S + T > 2 max(R, P); otherwise the optimum is a pure state.
    """
    candidates = [0.0, 1.0]
    curvature = game.S + game.T - game.R - game.P
    if curvature > 0:
        peak = (game.S + game.T - 2 * game.P) / (2 * curvature)
        if 0 < peak < 1:
            candidates.append(peak)
    values = [float(welfare(game, x)) for x in candidates]
    k = int(np.argmax(values))
    return float(candidates[k]), values[k]


def symmetric_equilibria(game: Game2x2) -> list[float]:
    """Cooperation probabilities of all symmetric Nash equilibria."""
    eq = []
    if game.dr >= 0:
        eq.append(0.0)
    x_star = game.interior_equilibrium()
    if x_star is not None:
        eq.append(x_star)
    if game.dg <= 0:
        eq.append(1.0)
    return eq


def stable_equilibria(game: Game2x2) -> list[float]:
    """Symmetric equilibria that the replicator dynamics can settle in (Module 01, Chapter 02)."""
    return game.stable_states()


def efficiency_loss(game: Game2x2) -> float:
    """Welfare lost at the worst stable equilibrium, in units of R - P."""
    _, best = social_optimum(game)
    worst = min(float(welfare(game, x)) for x in stable_equilibria(game))
    return (best - worst) / (game.R - game.P)


def risk_dominant(game: Game2x2) -> str:
    """Which pure strategy is the better reply to a uniform opponent: "C", "D" or "tie".

    C earns more against (1/2, 1/2) exactly when R + S > T + P, that is when
    Dg + Dr < 0.
    """
    total = game.dg + game.dr
    if abs(total) < 1e-12:
        return "tie"
    return "C" if total < 0 else "D"
