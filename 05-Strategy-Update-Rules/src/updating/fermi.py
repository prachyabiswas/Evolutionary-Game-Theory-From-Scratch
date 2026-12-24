"""The Fermi rule with two strategies: closed-form consequences."""

from __future__ import annotations

import numpy as np


def fermi_field(game, beta: float):
    """dx/dt = x (1 - x) tanh(beta h(x) / 2), with h the payoff advantage of cooperators."""
    return lambda x: x * (1 - x) * np.tanh(0.5 * beta * game.payoff_difference(x))


def speed_ratio(game, beta: float, x):
    """Speed of the Fermi dynamics relative to the replicator equation run at speed beta/2.

    Equals tanh(z)/z with z = beta h(x)/2: close to 1 for weak selection, about 1/|z| for strong selection.
    """
    z = 0.5 * beta * np.asarray(game.payoff_difference(x), dtype=float)
    return np.where(np.abs(z) < 1e-12, 1.0, np.tanh(z) / np.where(z == 0, 1, z))


def travel_time_strong_selection(x0: float, x1: float) -> float:
    """Time from x0 to x1 for beta -> infinity: dx/dt = +- x (1 - x)."""
    logit = lambda x: np.log(x / (1 - x))  # noqa: E731
    return float(abs(logit(x1) - logit(x0)))
