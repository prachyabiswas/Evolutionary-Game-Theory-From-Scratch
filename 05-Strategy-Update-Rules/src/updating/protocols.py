"""Revision protocols rho[i, j] (rate of switching from i to j) and mean dynamics.

A protocol is a function rho(f, x) of the current payoffs f and shares x. The
expected change of the shares is the mean dynamic (Sandholm 2010)

    dx_j/dt = sum_i x_i rho[i, j] - x_j sum_i rho[j, i].
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def _gain(f):
    """gain[i, j] = f_j - f_i."""
    return f[None, :] - f[:, None]


# imitative protocols: contain the factor x_j, the chance of meeting a j player
def proportional_imitation(f, x):
    return x[None, :] * np.maximum(_gain(f), 0)


def imitate_if_better(f, x):
    return x[None, :] * (_gain(f) > 0)


def fermi(beta: float):
    def rho(f, x):
        return x[None, :] / (1 + np.exp(-np.clip(beta * _gain(f), -700, 700)))
    return rho


def imitation_by_dissatisfaction(ceiling: float):
    """Copy a random player with probability proportional to (ceiling - own payoff)."""
    def rho(f, x):
        return x[None, :] * (ceiling - f)[:, None]
    return rho


# direct protocols: the alternative is evaluated without meeting anybody who plays it
def smith(f, x):
    return np.maximum(_gain(f), 0)


def bnn(f, x):
    """Brown-von Neumann-Nash: switch to j in proportion to its excess over the mean payoff."""
    return np.broadcast_to(np.maximum(f - x @ f, 0)[None, :], (len(f), len(f)))


def logit(beta: float):
    def rho(f, x):
        z = np.exp(beta * (f - f.max()))
        return np.broadcast_to((z / z.sum())[None, :], (len(f), len(f)))
    return rho


def best_response(f, x):
    best = np.isclose(f, f.max(), rtol=0, atol=1e-12)
    return np.broadcast_to((best / best.sum())[None, :], (len(f), len(f)))


# inward-looking protocol: only the own payoff matters
def aspiration(level: float, omega: float):
    """Leave the current strategy with probability 1/(1+exp(-omega (level - payoff)))."""
    def rho(f, x):
        n = len(f)
        leave = 1 / (1 + np.exp(-omega * (level - f)))
        return (leave[:, None] / (n - 1)) * (1 - np.eye(n))
    return rho


def mean_dynamics(protocol, A):
    """Vector field of the mean dynamic of a protocol in the matrix game A."""
    A = np.asarray(A, dtype=float)

    def field(x):
        x = np.clip(np.asarray(x, dtype=float), 0, None)
        rho = protocol(A @ x, x)
        return x @ rho - x * rho.sum(axis=1)
    return field


def solve(protocol, A, x0, t_end: float, points: int = 1000, max_step: float = np.inf, rtol: float = 1e-8):
    """Integrate the mean dynamic; returns (t, X)."""
    F = mean_dynamics(protocol, A)
    t = np.linspace(0, t_end, points)
    sol = solve_ivp(lambda s, x: F(x), (0, t_end), np.asarray(x0, dtype=float), t_eval=t, rtol=rtol, atol=1e-10,
                    max_step=max_step, method="RK45")
    return sol.t, sol.y.T
