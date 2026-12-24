"""The replicator equation dx_i/dt = x_i [(A x)_i - x^T A x] for a matrix game."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp


def replicator_field(A):
    """Vector field F(x) of the replicator equation."""
    A = np.asarray(A, dtype=float)

    def field(x):
        x = np.asarray(x, dtype=float)
        f = A @ x
        return x * (f - x @ f)

    return field


def trajectory(A, x0, t_end: float, points: int = 1000, rtol: float = 1e-9, atol: float = 1e-10):
    """Solve the replicator equation from an interior point x0.

    Works with the logarithms y_i = ln x_i + const, which obey dy_i/dt = (A x)_i
    with x = softmax(y). Orbits that approach the boundary stay accurate, because
    a tiny x_i is a large negative y_i. Returns (t, X); entries below 1e-300 are
    returned as 0.
    """
    A = np.asarray(A, dtype=float)
    x0 = np.asarray(x0, dtype=float)
    if np.any(x0 <= 0):
        raise ValueError("x0 must be interior; restrict the game to the strategies present")

    def shares(y):
        z = np.exp(y - y.max())
        return z / z.sum()

    def rhs(t, y):
        f = A @ shares(y)
        return f - f.mean()

    t_eval = np.linspace(0, t_end, points)
    sol = solve_ivp(rhs, (0, t_end), np.log(x0) - np.log(x0).mean(), t_eval=t_eval,
                    method="DOP853", rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.t, np.array([shares(y) for y in sol.y.T])


def jacobian(A, x) -> np.ndarray:
    """Jacobian of the field: dF_i/dx_j = delta_ij (f_i - mean) + x_i (a_ij - f_j - (A^T x)_j)."""
    A, x = np.asarray(A, dtype=float), np.asarray(x, dtype=float)
    f = A @ x
    return np.diag(f - x @ f) + x[:, None] * (A - f[None, :] - (A.T @ x)[None, :])


def tangent_eigenvalues(A, x) -> np.ndarray:
    """Eigenvalues of the linearisation on the simplex (directions with zero sum)."""
    n = len(x)
    basis = np.vstack([np.eye(n - 1), -np.ones((1, n - 1))])
    reduced = np.linalg.pinv(basis) @ jacobian(A, x) @ basis
    ev = np.linalg.eigvals(reduced)
    return ev[np.argsort(-ev.real)]


@dataclass(frozen=True)
class RestPoint:
    x: np.ndarray
    eigenvalues: np.ndarray
    nash: bool

    @property
    def stability(self) -> str:
        """'stable', 'unstable' or 'undecided' (an eigenvalue with zero real part)."""
        top = self.eigenvalues.real.max()
        if top < -1e-9:
            return "stable"
        return "unstable" if top > 1e-9 else "undecided"


def rest_points(A) -> list[RestPoint]:
    """All isolated rest points: one candidate for every set of strategies present."""
    A = np.asarray(A, dtype=float)
    n = A.shape[0]
    found = []
    for size in range(1, n + 1):
        for support in combinations(range(n), size):
            s = list(support)
            M = np.block([[A[np.ix_(s, s)], -np.ones((size, 1))], [np.ones((1, size)), np.zeros((1, 1))]])
            if abs(np.linalg.det(M)) < 1e-12:
                continue
            sol = np.linalg.solve(M, np.r_[np.zeros(size), 1.0])[:size]
            if np.any(sol <= 1e-12):
                continue
            x = np.zeros(n)
            x[s] = sol
            f = A @ x
            found.append(RestPoint(x, tangent_eigenvalues(A, x), bool(f.max() <= x @ f + 1e-9)))
    return found
