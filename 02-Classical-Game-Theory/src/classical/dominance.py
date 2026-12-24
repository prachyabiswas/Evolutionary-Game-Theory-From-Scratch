"""Strict dominance and iterated elimination of dominated strategies."""

from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

from .bimatrix import BimatrixGame


def dominating_mixture(U, i: int, tol: float = 1e-9):
    """Mixture of the other rows of ``U`` that strictly dominates row ``i``, or None.

    ``U[k, j]`` is the payoff of strategy k against the opponent's j. The linear
    programme maximises the margin e subject to sum_k p_k U[k, j] >= U[i, j] + e
    for every j; row i is strictly dominated exactly when the optimum is positive.
    """
    U = np.asarray(U, dtype=float)
    n, m = U.shape
    others = [k for k in range(n) if k != i]
    if not others:
        return None
    c = np.zeros(len(others) + 1)
    c[-1] = -1.0  # maximise e
    A_ub = np.hstack([-U[others].T, np.ones((m, 1))])
    b_ub = -U[i]
    A_eq = np.hstack([np.ones((1, len(others))), np.zeros((1, 1))])
    bounds = [(0, None)] * len(others) + [(None, None)]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=bounds, method="highs")
    if not res.success or -res.fun <= tol:
        return None
    mixture = np.zeros(n)
    mixture[others] = res.x[:-1]
    return mixture


def strictly_dominated(U) -> list[int]:
    """Rows of ``U`` that are strictly dominated by a pure or mixed strategy."""
    return [i for i in range(np.shape(U)[0]) if dominating_mixture(U, i) is not None]


def iterated_elimination(game: BimatrixGame):
    """Remove strictly dominated strategies until none is left.

    Returns (rows, cols, rounds): the surviving strategies of each player and a
    list of the strategies removed in each round. For strict dominance the
    survivors do not depend on the order of removal.
    """
    rows, cols = list(range(game.A.shape[0])), list(range(game.A.shape[1]))
    rounds = []
    while True:
        dead_rows = [rows[i] for i in strictly_dominated(game.A[np.ix_(rows, cols)])] if len(rows) > 1 else []
        dead_cols = [cols[j] for j in strictly_dominated(game.B[np.ix_(rows, cols)].T)] if len(cols) > 1 else []
        if not dead_rows and not dead_cols:
            return rows, cols, rounds
        rounds.append((dead_rows, dead_cols))
        rows = [i for i in rows if i not in dead_rows]
        cols = [j for j in cols if j not in dead_cols]
