"""Fixed-step integrators for ordinary differential equations.

All functions take a right-hand side ``f(t, x)`` that returns ``dx/dt`` as an
array of the same shape as ``x``. Fixed steps keep the code transparent; for
production work, compare against ``scipy.integrate.solve_ivp``.
"""

from __future__ import annotations

from typing import Callable

import numpy as np

RHS = Callable[[float, np.ndarray], np.ndarray]


def euler_step(f: RHS, t: float, x: np.ndarray, h: float) -> np.ndarray:
    """One explicit Euler step (first order)."""
    return x + h * f(t, x)


def heun_step(f: RHS, t: float, x: np.ndarray, h: float) -> np.ndarray:
    """One Heun (improved Euler) step (second order)."""
    k1 = f(t, x)
    k2 = f(t + h, x + h * k1)
    return x + 0.5 * h * (k1 + k2)


def rk4_step(f: RHS, t: float, x: np.ndarray, h: float) -> np.ndarray:
    """One classical fourth-order Runge-Kutta step."""
    k1 = f(t, x)
    k2 = f(t + 0.5 * h, x + 0.5 * h * k1)
    k3 = f(t + 0.5 * h, x + 0.5 * h * k2)
    k4 = f(t + h, x + h * k3)
    return x + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


_STEPPERS = {"euler": euler_step, "heun": heun_step, "rk4": rk4_step}


def integrate(
    f: RHS,
    x0,
    t_span: tuple[float, float],
    h: float,
    method: str = "rk4",
) -> tuple[np.ndarray, np.ndarray]:
    """Integrate ``dx/dt = f(t, x)`` with a fixed step.

    Returns ``(t, X)`` where ``X[k]`` is the state at ``t[k]``. The last step
    is shortened so that the grid ends exactly at ``t_span[1]``.
    """
    if method not in _STEPPERS:
        raise ValueError(f"unknown method {method!r}; choose from {sorted(_STEPPERS)}")
    if h <= 0:
        raise ValueError("step size h must be positive")
    step = _STEPPERS[method]
    t0, t1 = map(float, t_span)
    n_steps = int(np.ceil((t1 - t0) / h - 1e-12))
    t = np.empty(n_steps + 1)
    x = np.atleast_1d(np.asarray(x0, dtype=float))
    X = np.empty((n_steps + 1,) + x.shape)
    t[0], X[0] = t0, x
    for k in range(n_steps):
        hk = min(h, t1 - t[k])
        X[k + 1] = step(f, t[k], X[k], hk)
        t[k + 1] = t[k] + hk
    return t, X


def logistic_exact(t, x0: float, r: float, K: float = 1.0):
    """Closed-form solution of dx/dt = r x (1 - x / K)."""
    t = np.asarray(t, dtype=float)
    return K / (1.0 + (K - x0) / x0 * np.exp(-r * t))
