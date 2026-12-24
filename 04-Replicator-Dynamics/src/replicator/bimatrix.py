"""Two populations that play an asymmetric game against each other."""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def bimatrix_trajectory(A, B, x0, y0, t_end: float, points: int = 1000, rtol: float = 1e-10, atol: float = 1e-12,
                        adjusted: bool = False):
    """Two-population replicator dynamics, solved in log coordinates.

    dx_i/dt = x_i [(A y)_i - x^T A y],  dy_j/dt = y_j [(B^T x)_j - x^T B y].
    ``adjusted=True`` divides each right-hand side by the mean payoff of its own
    population (Maynard Smith 1982); all payoffs must then be positive.
    Returns (t, X, Y).
    """
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    n = A.shape[0]

    def shares(v):
        z = np.exp(v - v.max())
        return z / z.sum()

    def rhs(t, v):
        x, y = shares(v[:n]), shares(v[n:])
        f, g = A @ y, x @ B
        if adjusted:
            f, g = f / (x @ f), g / (g @ y)
        return np.concatenate([f - f.mean(), g - g.mean()])

    start = np.concatenate([np.log(np.asarray(x0, dtype=float)), np.log(np.asarray(y0, dtype=float))])
    sol = solve_ivp(rhs, (0, t_end), start, t_eval=np.linspace(0, t_end, points), method="DOP853",
                    rtol=rtol, atol=atol)
    return (sol.t, np.array([shares(v[:n]) for v in sol.y.T]), np.array([shares(v[n:]) for v in sol.y.T]))


def mixed_equilibrium_2x2(A, B):
    """Interior rest point (x, y), as probabilities of the first strategies, or None."""
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    dA = A[0, 0] - A[1, 0] - A[0, 1] + A[1, 1]
    dB = B[0, 0] - B[0, 1] - B[1, 0] + B[1, 1]
    if dA == 0 or dB == 0:
        return None
    y = (A[1, 1] - A[0, 1]) / dA
    x = (B[1, 1] - B[1, 0]) / dB
    return (float(x), float(y)) if 0 < x < 1 and 0 < y < 1 else None


def mixed_eigenvalues_2x2(A, B):
    """Eigenvalues +-sqrt(x(1-x) y(1-y) dA dB) at the interior rest point: a saddle or a centre."""
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    point = mixed_equilibrium_2x2(A, B)
    if point is None:
        return None
    x, y = point
    dA = A[0, 0] - A[1, 0] - A[0, 1] + A[1, 1]
    dB = B[0, 0] - B[0, 1] - B[1, 0] + B[1, 1]
    root = np.sqrt(complex(x * (1 - x) * y * (1 - y) * dA * dB))
    return root, -root


def rescaled_divergence(A, B, x, y, h: float = 1e-6) -> float:
    """Divergence of the field divided by prod(x_i) prod(y_j), in free coordinates.

    It vanishes everywhere inside the state space (Hofbauer & Sigmund 1998), so no
    interior point or cycle can attract a whole neighbourhood.
    """
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    n, m = A.shape

    def G(v):
        a = np.append(v[: n - 1], 1 - v[: n - 1].sum())
        b = np.append(v[n - 1:], 1 - v[n - 1:].sum())
        f, g = A @ b, a @ B
        da, db = a * (f - a @ f), b * (g - b @ g)
        return np.concatenate([da[:-1], db[:-1]]) / (np.prod(a) * np.prod(b))

    v = np.concatenate([np.asarray(x, dtype=float)[:-1], np.asarray(y, dtype=float)[:-1]])
    total = 0.0
    for k in range(len(v)):
        e = np.zeros(len(v))
        e[k] = h
        total += (G(v + e)[k] - G(v - e)[k]) / (2 * h)
    return float(total)
