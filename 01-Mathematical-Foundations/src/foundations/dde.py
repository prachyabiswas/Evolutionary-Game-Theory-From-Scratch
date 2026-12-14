"""Delay differential equations with one constant delay.

Solves ``dx/dt = f(t, x(t), x(t - tau))`` for ``t > 0`` from a history
function ``phi(t)`` given on ``[-tau, 0]``, by the method of steps with a
classical Runge-Kutta step. Delayed values that fall between grid points are
interpolated linearly, so choose ``h`` with ``tau / h`` an integer.
"""

from __future__ import annotations

from typing import Callable

import numpy as np

DelayRHS = Callable[[float, np.ndarray, np.ndarray], np.ndarray]


def solve_dde(
    f: DelayRHS,
    history: Callable[[float], np.ndarray] | float,
    tau: float,
    t_end: float,
    h: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Integrate a constant-delay DDE on ``[0, t_end]``.

    Returns ``(t, X)`` on the grid ``0, h, 2h, ...``.
    """
    if tau <= 0:
        raise ValueError("tau must be positive; use an ODE solver for tau = 0")
    lag = int(round(tau / h))
    if not np.isclose(lag * h, tau):
        raise ValueError("choose h so that tau / h is an integer")

    hist = history if callable(history) else (lambda _t, c=history: c)
    n_steps = int(round(t_end / h))
    x0 = np.atleast_1d(np.asarray(hist(0.0), dtype=float))

    # Grid covering the history and the solution: index i <-> time (i - lag) h.
    total = lag + n_steps + 1
    X = np.empty((total,) + x0.shape)
    for i in range(lag + 1):
        X[i] = np.atleast_1d(np.asarray(hist((i - lag) * h), dtype=float))

    def delayed(s: float) -> np.ndarray:
        """x(s - tau) by linear interpolation on the stored grid."""
        pos = (s - tau) / h + lag
        i = int(np.floor(pos + 1e-12))
        w = pos - i
        if w < 1e-12:
            return X[i]
        return (1.0 - w) * X[i] + w * X[i + 1]

    for k in range(n_steps):
        i = lag + k
        t = k * h
        x = X[i]
        k1 = f(t, x, delayed(t))
        k2 = f(t + 0.5 * h, x + 0.5 * h * k1, delayed(t + 0.5 * h))
        k3 = f(t + 0.5 * h, x + 0.5 * h * k2, delayed(t + 0.5 * h))
        k4 = f(t + h, x + h * k3, delayed(t + h))
        X[i + 1] = x + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)

    t = np.arange(n_steps + 1) * h
    return t, X[lag:]


def late_amplitude(x: np.ndarray, fraction: float = 0.25) -> float:
    """Peak-to-peak size of the last ``fraction`` of a scalar time series."""
    x = np.asarray(x, dtype=float).ravel()
    tail = x[int((1.0 - fraction) * x.size):]
    return float(tail.max() - tail.min())
