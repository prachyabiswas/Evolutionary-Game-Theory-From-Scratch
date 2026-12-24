"""Contests over a resource of value V with fighting cost C."""

from __future__ import annotations

import numpy as np


def hawk_dove(V: float, C: float) -> np.ndarray:
    """Payoffs of Hawk (0) and Dove (1)."""
    return np.array([[(V - C) / 2, V], [0.0, V / 2]])


def hawk_dove_bourgeois(V: float, C: float) -> np.ndarray:
    """Payoffs of Hawk, Dove and Bourgeois (Hawk when owner, Dove when intruder).

    Each contestant is the owner with probability 1/2, and both see who it is.
    """
    return np.array([
        [(V - C) / 2, V, (3 * V - C) / 4],
        [0.0, V / 2, V / 4],
        [(V - C) / 4, 3 * V / 4, V / 2],
    ])


def hawk_share(V: float, C: float) -> float:
    """Hawk probability at the evolutionarily stable strategy: V / C, or 1 if V >= C."""
    return min(V / C, 1.0)


def attrition_payoff(t, density_rate: float, V: float):
    """Expected payoff of waiting time t against exponential waiting times (rate 1/mean).

    The winner is whoever waits longer; both pay the shorter time. For rate 1/V
    the result is zero for every t, which is the equilibrium condition.
    """
    t = np.asarray(t, dtype=float)
    lam = density_rate
    # integral_0^t (V - s) lam e^{-lam s} ds - t e^{-lam t}
    survive = np.exp(-lam * t)
    return V * (1 - survive) - (1 - survive * (1 + lam * t)) / lam - t * survive
