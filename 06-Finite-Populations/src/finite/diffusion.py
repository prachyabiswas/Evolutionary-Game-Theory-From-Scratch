"""Diffusion approximation of the Fermi process; one unit of time is N update steps."""

from __future__ import annotations

import numpy as np
from scipy.integrate import quad


def advantage_large_n(M):
    """h(x) = payoff advantage of A in an infinite population."""
    (a, b), (c, d) = np.asarray(M, dtype=float)
    return lambda x: (a - c) * x + (b - d) * (1 - x)


def drift(M, beta: float):
    h = advantage_large_n(M)
    return lambda x: x * (1 - x) * np.tanh(0.5 * beta * h(x))


def noise_variance(N: int):
    return lambda x: x * (1 - x) / N


def fixation_diffusion(M, N: int, beta: float, x0: float) -> float:
    """Kimura-type formula: int_0^x0 psi / int_0^1 psi, psi(y) = exp(-2N int_0^y tanh(beta h/2))."""
    h = advantage_large_n(M)
    grid = np.linspace(0, 1, 20001)
    v = np.tanh(0.5 * beta * h(grid))
    inner = np.concatenate([[0.0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(grid))])
    e = -2 * N * inner
    psi = np.exp(e - e.max())
    area = np.concatenate([[0.0], np.cumsum((psi[1:] + psi[:-1]) / 2 * np.diff(grid))])
    return float(np.interp(x0, grid, area) / area[-1])


def langevin(M, N: int, beta: float, x0: float, t_end: float, dt: float = 0.01, runs: int = 1, seed: int = 0):
    """Euler-Maruyama paths of dx = drift dt + sqrt(x(1-x)/N) dW with absorbing ends."""
    f, rng = drift(M, beta), np.random.default_rng(seed)
    steps = int(round(t_end / dt))
    x = np.full(runs, float(x0))
    out = np.empty((steps + 1, runs))
    out[0] = x
    for s in range(1, steps + 1):
        x = x + f(x) * dt + np.sqrt(np.clip(x * (1 - x), 0, None) / N * dt) * rng.standard_normal(runs)
        x = np.clip(x, 0, 1)
        out[s] = x
    return np.arange(steps + 1) * dt, out


def lifetime_exponents(M, beta: float) -> tuple[float, float]:
    """(S_0, S_1): the coexistence in a Chicken game ends at all-B after a time ~ exp(N S_0),
    at all-A after ~ exp(N S_1); the smaller exponent wins.

    S_0 = beta int_0^x* h dx and S_1 = -beta int_x*^1 h dx.
    """
    h = advantage_large_n(M)
    x = h(0) / (h(0) - h(1))
    if not (h(0) > 0 > h(1)):
        raise ValueError("needs a stable mixture")
    return beta * quad(h, 0, x)[0], -beta * quad(h, x, 1)[0]
