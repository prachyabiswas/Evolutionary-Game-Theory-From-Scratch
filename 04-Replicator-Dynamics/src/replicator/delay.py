"""Replicator dynamics with delayed information.

dx_i/dt = x_i(t) [f_i(x(t - tau)) - sum_j x_j(t) f_j(x(t - tau))]
"""

from __future__ import annotations

import numpy as np

from foundations.dde import solve_dde

from .core import tangent_eigenvalues


def critical_delay(eigenvalues) -> float | None:
    """Smallest delay at which u' = J u(t - tau) loses stability, from the eigenvalues of J.

    A root i w of w = |lambda|, arg(lambda) - w tau = pi/2 appears at
    tau = (arg(lambda) - pi/2) / |lambda|, with arg in (pi/2, pi] for eigenvalues with
    negative real part. Returns None if the rest point is unstable without delay.
    """
    ev = np.atleast_1d(np.asarray(eigenvalues, dtype=complex))
    if np.any(ev.real >= 0):
        return None
    return float(np.min((np.abs(np.angle(ev)) - np.pi / 2) / np.abs(ev)))


def critical_delay_of_mixture(A, x) -> float | None:
    """Critical delay of an interior rest point x of the matrix game A."""
    return critical_delay(tangent_eigenvalues(A, x))


def rps_critical_delay(win: float, loss: float) -> float | None:
    """Closed form for symmetric Rock-Paper-Scissors with win > loss.

    tau_c = 3 arctan((a - b) / (sqrt(3)(a + b))) / sqrt(a^2 + a b + b^2).
    """
    a, b = win, loss
    if a <= b:
        return None
    return float(3 * np.arctan((a - b) / (np.sqrt(3) * (a + b))) / np.sqrt(a * a + a * b + b * b))


def delayed_trajectory(A, x0, tau: float, t_end: float, h: float):
    """Solve the delayed replicator equation with constant history x0 (tau / h must be an integer)."""
    A = np.asarray(A, dtype=float)

    def rhs(t, x, x_old):
        f = A @ x_old
        return x * (f - x @ f)

    x0 = np.asarray(x0, dtype=float)
    return solve_dde(rhs, lambda s: x0, tau, t_end, h)
