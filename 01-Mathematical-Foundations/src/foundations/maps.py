"""Discrete-time dynamics on the simplex.

- the discrete replicator map ``x_i <- x_i f_i / mean payoff``
- multiplicative weights (Hedge): ``x_i <- x_i exp(eta f_i) / Z``
- relative entropy (Kullback-Leibler divergence) as a distance to equilibrium
"""

from __future__ import annotations

import numpy as np


def kl_divergence(p, x) -> float:
    """D(p || x) = sum_i p_i log(p_i / x_i), with 0 log 0 = 0."""
    p = np.asarray(p, dtype=float)
    x = np.asarray(x, dtype=float)
    mask = p > 0
    return float(np.sum(p[mask] * np.log(p[mask] / x[mask])))


def discrete_replicator_step(x, A) -> np.ndarray:
    """x_i' = x_i (A x)_i / (x^T A x); payoffs must be positive."""
    x = np.asarray(x, dtype=float)
    f = A @ x
    phi = x @ f
    if np.any(f <= 0):
        raise ValueError("the discrete replicator map needs positive payoffs")
    return x * f / phi


def mwu_step(x, payoffs, eta: float) -> np.ndarray:
    """One multiplicative-weights (Hedge) update with learning rate eta."""
    x = np.asarray(x, dtype=float)
    z = eta * np.asarray(payoffs, dtype=float)
    w = x * np.exp(z - z.max())  # shift for numerical safety; cancels on normalising
    return w / w.sum()


def mwu_two_player(A, B, x0, y0, eta: float, steps: int):
    """Simultaneous Hedge for a bimatrix game (A for player 1, B for player 2).

    Player 1's payoff is x^T A y and player 2's is x^T B y.
    Returns arrays of mixed strategies with shape (steps + 1, n) and (steps + 1, m).
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    xs = np.empty((steps + 1, A.shape[0]))
    ys = np.empty((steps + 1, A.shape[1]))
    xs[0], ys[0] = x0, y0
    for t in range(steps):
        x, y = xs[t], ys[t]
        xs[t + 1] = mwu_step(x, A @ y, eta)
        ys[t + 1] = mwu_step(y, B.T @ x, eta)
    return xs, ys


def replicator_two_player(A, B):
    """Right-hand side f(t, z) of the two-population replicator equation.

    ``z`` stacks (x, y); x evolves with A y, y with B^T x.
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    n = A.shape[0]

    def rhs(_t, z):
        x, y = z[:n], z[n:]
        fx = A @ y
        fy = B.T @ x
        return np.concatenate([x * (fx - x @ fx), y * (fy - y @ fy)])

    return rhs


def levin_may_bound(d: int) -> float:
    """Largest stable gain for x_{t+1} = x_t - k x_{t-d}: 2 cos(d pi / (2 d + 1))."""
    return float(2.0 * np.cos(d * np.pi / (2 * d + 1)))


def delayed_map_spectral_radius(k: float, d: int) -> float:
    """Largest root modulus of z^(d+1) - z^d + k = 0 (stable iff < 1)."""
    coeffs = np.zeros(d + 2)
    coeffs[0], coeffs[1], coeffs[-1] = 1.0, -1.0, k
    if d == 0:
        coeffs = np.array([1.0, k - 1.0])
    return float(np.max(np.abs(np.roots(coeffs))))
