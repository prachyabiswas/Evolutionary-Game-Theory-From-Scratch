"""Computing Nash equilibria of two-player games."""

from __future__ import annotations

from itertools import combinations

import numpy as np
from scipy.optimize import linprog

from .bimatrix import BimatrixGame


def _indifference(U, rows, cols):
    """Mixture over ``cols`` that makes every row in ``rows`` earn the same, or None."""
    k = len(rows)
    M = np.zeros((k + 1, k + 1))
    M[:k, :k] = U[np.ix_(rows, cols)]
    M[:k, k] = -1.0          # minus the common payoff
    M[k, :k] = 1.0           # probabilities sum to one
    rhs = np.zeros(k + 1)
    rhs[k] = 1.0
    if abs(np.linalg.det(M)) < 1e-12:
        return None
    sol = np.linalg.solve(M, rhs)[:k]
    if np.any(sol <= 1e-12):
        return None
    mix = np.zeros(U.shape[1])
    mix[list(cols)] = sol
    return mix


def support_enumeration(game: BimatrixGame, tol: float = 1e-9):
    """All Nash equilibria of a nondegenerate game, as a list of (x, y).

    In a nondegenerate game both players mix over equally many strategies. For
    each pair of supports of equal size the indifference principle gives a
    linear system; its solution is an equilibrium if no strategy outside the
    support does better. Degenerate games can have further equilibria (even a
    continuum) that this method does not list.
    """
    n, m = game.A.shape
    found = []
    for size in range(1, min(n, m) + 1):
        for rows in combinations(range(n), size):
            for cols in combinations(range(m), size):
                y = _indifference(game.A, rows, cols)          # y makes the row player indifferent
                x = _indifference(game.B.T, cols, rows)        # x makes the column player indifferent
                if x is None or y is None:
                    continue
                if game.is_nash(x, y, tol):
                    found.append((x, y))
    return found


def zero_sum_solution(A):
    """Value and optimal strategies (v, x, y) of the zero-sum game with row payoffs ``A``.

    x maximises the payoff that the row player can guarantee, min_j (x^T A)_j,
    and y minimises max_i (A y)_i. Both are linear programmes, and by the
    minimax theorem they have the same optimal value v.
    """
    A = np.asarray(A, dtype=float)
    n, m = A.shape

    def maximin(U):
        r, c = U.shape
        res = linprog(np.r_[np.zeros(r), -1.0],
                      A_ub=np.hstack([-U.T, np.ones((c, 1))]), b_ub=np.zeros(c),
                      A_eq=np.r_[np.ones(r), 0.0][None, :], b_eq=[1.0],
                      bounds=[(0, None)] * r + [(None, None)], method="highs")
        return -res.fun, res.x[:-1]

    v, x = maximin(A)
    minus_w, y = maximin(-A.T)
    if abs(v + minus_w) > 1e-7:
        raise RuntimeError("primal and dual values differ")
    return float(v), x, y


def mixed_2x2(game: BimatrixGame):
    """Interior equilibrium (p, q) of a 2x2 game: p = Pr(row 0), q = Pr(column 0), or None.

    Each player's mixture is fixed by the other player's payoffs.
    """
    if game.A.shape != (2, 2):
        raise ValueError("needs a 2x2 game")
    A, B = game.A, game.B
    dA = A[0, 0] - A[1, 0] - A[0, 1] + A[1, 1]
    dB = B[0, 0] - B[0, 1] - B[1, 0] + B[1, 1]
    if dA == 0 or dB == 0:
        return None
    q = (A[1, 1] - A[0, 1]) / dA
    p = (B[1, 1] - B[1, 0]) / dB
    return (float(p), float(q)) if 0 < p < 1 and 0 < q < 1 else None
