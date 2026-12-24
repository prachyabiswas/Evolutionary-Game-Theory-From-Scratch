"""Nash equilibria and evolutionarily stable strategies of symmetric matrix games.

``A[i, j]`` is the payoff of pure strategy i against j, and u(x, y) = x^T A y.
"""

from __future__ import annotations

from itertools import combinations

import numpy as np


def payoff(A, x, y) -> float:
    """Expected payoff u(x, y) = x^T A y."""
    return float(np.asarray(x, dtype=float) @ np.asarray(A, dtype=float) @ np.asarray(y, dtype=float))


def is_symmetric_nash(A, x, tol: float = 1e-9) -> bool:
    """True if x is a best reply to itself."""
    f = np.asarray(A, dtype=float) @ np.asarray(x, dtype=float)
    return bool(f.max() <= np.asarray(x) @ f + tol)


def best_replies(A, x, tol: float = 1e-9) -> list[int]:
    """Pure best replies to x (the "extended support" when x is an equilibrium)."""
    f = np.asarray(A, dtype=float) @ np.asarray(x, dtype=float)
    return [int(i) for i in np.flatnonzero(f >= f.max() - tol)]


# ----------------------------------------------------------------------
# Invasion barriers
# ----------------------------------------------------------------------
def invasion_barrier(A, x, y) -> float:
    """Largest share of y-mutants that a population of x can repel.

    In the mixture (1 - e) x + e y the resident's advantage is a - e b, with
    a = (x - y)^T A x and b = (x - y)^T A (x - y). It is positive for all
    e in (0, barrier). Returns 0 if y can invade from arbitrarily small numbers
    (or is neutral) and 1 if it can never invade.
    """
    A, x, y = np.asarray(A, dtype=float), np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    d = x - y
    if np.allclose(d, 0):
        raise ValueError("x and y must differ")
    a, b = float(d @ A @ x), float(d @ A @ d)
    if a < -1e-12:
        return 0.0
    if abs(a) <= 1e-12:
        return 1.0 if b < -1e-12 else 0.0
    return 1.0 if b <= a else a / b


def uniform_barrier(A, x, samples: int = 20000, rng=None) -> float:
    """Smallest invasion barrier over all mutants, estimated on the boundary of the simplex.

    The barrier only shrinks when a mutant moves straight away from x, so the
    minimum is attained by mutants that lack at least one pure strategy.
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[0]
    rng = np.random.default_rng(rng)
    mutants = [np.eye(n)[i] for i in range(n)]
    for _ in range(samples if n > 2 else 0):
        y = rng.dirichlet(np.ones(n))
        y[rng.integers(n)] = 0.0
        mutants.append(y / y.sum())
    return min(invasion_barrier(A, x, y) for y in mutants if not np.allclose(x, y))


# ----------------------------------------------------------------------
# An exact ESS test
# ----------------------------------------------------------------------
def is_strictly_copositive(M, tol: float = 1e-12) -> bool:
    """True if z^T M z > 0 for every nonzero z >= 0 (M symmetric, small).

    Keller's criterion: every principal submatrix for which the cofactors of the
    last row are all positive must have a positive determinant.
    """
    M = np.asarray(M, dtype=float)
    n = M.shape[0]
    for size in range(1, n + 1):
        for idx in combinations(range(n), size):
            B = M[np.ix_(idx, idx)]
            if size == 1:
                cofactors = np.array([1.0])
            else:
                rows = list(range(size - 1))
                cofactors = np.array([
                    (-1) ** (size - 1 + j) * np.linalg.det(B[np.ix_(rows, [k for k in range(size) if k != j])])
                    for j in range(size)])
            if np.all(cofactors > tol) and np.linalg.det(B) <= tol:
                return False
    return True


def is_ess(A, x, tol: float = 1e-9) -> bool:
    """Exact test of evolutionary stability for a small matrix game.

    x must be a symmetric equilibrium, and u(x, y) > u(y, y) must hold for every
    other best reply y to x. With z = y - x this says -z^T A z > 0 for every
    direction z that may have any sign on the support of x and is nonnegative on
    the unused best replies (Haigh 1975; Abakuks 1980). The free directions need a
    positive definite block, and the remaining Schur complement must be strictly
    copositive.
    """
    A, x = np.asarray(A, dtype=float), np.asarray(x, dtype=float)
    if not is_symmetric_nash(A, x, tol):
        return False
    support = [int(i) for i in np.flatnonzero(x > tol)]
    extended = best_replies(A, x, tol)
    extra = [i for i in extended if i not in support]
    pivot, free = support[0], support[1:]
    order = free + extra
    if not order:
        return True  # strict equilibrium
    # columns e_i - e_pivot span the directions with zero sum
    basis = np.zeros((A.shape[0], len(order)))
    for col, i in enumerate(order):
        basis[i, col], basis[pivot, col] = 1.0, -1.0
    Q = -basis.T @ (A + A.T) @ basis / 2.0
    k = len(free)
    if k and np.linalg.eigvalsh(Q[:k, :k]).min() <= tol:
        return False
    if not extra:
        return True
    S = Q[k:, k:]
    if k:
        S = S - Q[k:, :k] @ np.linalg.solve(Q[:k, :k], Q[:k, k:])
    return is_strictly_copositive(S)


def equilibrium_on(A, support, tol: float = 1e-12):
    """Point with the given support at which all supported strategies earn the same, or None."""
    A = np.asarray(A, dtype=float)
    support = list(support)
    k = len(support)
    M = np.zeros((k + 1, k + 1))
    M[:k, :k] = A[np.ix_(support, support)]
    M[:k, k] = -1.0
    M[k, :k] = 1.0
    if abs(np.linalg.det(M)) < tol:
        return None
    sol = np.linalg.solve(M, np.r_[np.zeros(k), 1.0])[:k]
    if np.any(sol <= 1e-10):
        return None
    x = np.zeros(A.shape[0])
    x[support] = sol
    return x


def symmetric_equilibria(A) -> list[np.ndarray]:
    """All symmetric Nash equilibria of a nondegenerate symmetric game."""
    A = np.asarray(A, dtype=float)
    found = []
    for size in range(1, A.shape[0] + 1):
        for support in combinations(range(A.shape[0]), size):
            x = equilibrium_on(A, support)
            if x is not None and is_symmetric_nash(A, x):
                found.append(x)
    return found


def find_all_ess(A) -> list[np.ndarray]:
    """All evolutionarily stable strategies of a nondegenerate symmetric game."""
    return [x for x in symmetric_equilibria(A) if is_ess(A, x)]
