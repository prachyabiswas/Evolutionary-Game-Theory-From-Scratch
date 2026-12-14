"""Local stability tools: Jacobians, eigenvalue classification, Routh-Hurwitz."""

from __future__ import annotations

from typing import Callable

import numpy as np


def numerical_jacobian(F: Callable[[np.ndarray], np.ndarray], x, eps: float = 1e-6) -> np.ndarray:
    """Central-difference Jacobian J[i, j] = dF_i / dx_j at ``x``."""
    x = np.asarray(x, dtype=float)
    n = x.size
    f0 = np.asarray(F(x), dtype=float)
    J = np.empty((f0.size, n))
    for j in range(n):
        dx = np.zeros(n)
        dx[j] = eps
        J[:, j] = (np.asarray(F(x + dx)) - np.asarray(F(x - dx))) / (2.0 * eps)
    return J


def classify_2d(J, tol: float = 1e-9) -> str:
    """Name the rest point of a planar linear system from its trace and determinant."""
    J = np.asarray(J, dtype=float)
    if J.shape != (2, 2):
        raise ValueError("classify_2d expects a 2 x 2 matrix")
    tau = np.trace(J)
    delta = np.linalg.det(J)
    disc = tau**2 - 4.0 * delta
    if abs(delta) < tol:
        return "non-isolated (zero eigenvalue)"
    if delta < 0:
        return "saddle"
    if abs(tau) < tol:
        return "center (linear)"
    kind = "stable" if tau < 0 else "unstable"
    if abs(disc) < tol:
        return f"{kind} degenerate node"
    if disc > 0:
        return f"{kind} node"
    return f"{kind} spiral"


def hurwitz_matrix(coeffs) -> np.ndarray:
    """Hurwitz matrix of the monic polynomial lambda^n + a1 lambda^(n-1) + ... + an.

    ``coeffs`` is ``[a1, a2, ..., an]``.
    """
    a = np.concatenate([[1.0], np.asarray(coeffs, dtype=float)])
    n = len(a) - 1
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            k = 2 * (j + 1) - (i + 1)  # index into a for entry (i, j), 1-based rows/cols
            if 0 <= k <= n:
                H[i, j] = a[k]
    return H


def routh_hurwitz(coeffs) -> bool:
    """True if every root of lambda^n + a1 lambda^(n-1) + ... + an has negative real part.

    Uses the leading principal minors of the Hurwitz matrix: all must be positive.
    """
    H = hurwitz_matrix(coeffs)
    minors = [np.linalg.det(H[:k, :k]) for k in range(1, H.shape[0] + 1)]
    return all(m > 0 for m in minors)


def characteristic_coefficients(J) -> np.ndarray:
    """Coefficients [a1, ..., an] of det(lambda I - J) = lambda^n + a1 lambda^(n-1) + ... + an."""
    return np.poly(np.asarray(J, dtype=float))[1:].real


def is_hyperbolic(J, tol: float = 1e-9) -> bool:
    """True when no eigenvalue of J has zero real part (Hartman-Grobman applies)."""
    return bool(np.all(np.abs(np.linalg.eigvals(np.asarray(J, dtype=float)).real) > tol))
