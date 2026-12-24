"""Changes of payoffs and coordinates that keep the replicator dynamics."""

from __future__ import annotations

import numpy as np


def add_column_constants(A, c) -> np.ndarray:
    """a_ij + c_j: leaves the replicator equation unchanged."""
    return np.asarray(A, dtype=float) + np.asarray(c, dtype=float)[None, :]


def zero_diagonal(A) -> np.ndarray:
    """Equivalent matrix with zeros on the diagonal."""
    A = np.asarray(A, dtype=float)
    return A - np.diag(A)[None, :]


def recentre(A, c) -> np.ndarray:
    """Matrix a_ij / c_j of the game seen in the coordinates y_i proportional to c_i x_i.

    If p is an interior rest point of A and c_i = 1/p_i, the new game has its rest
    point at the centre (1/n, ..., 1/n). Orbits are the same curves in new
    coordinates; only the speed along them changes.
    """
    return np.asarray(A, dtype=float) / np.asarray(c, dtype=float)[None, :]


def recentred_state(x, c) -> np.ndarray:
    y = np.asarray(x, dtype=float) * np.asarray(c, dtype=float)
    return y / y.sum(axis=-1, keepdims=True)


def to_lotka_volterra(A):
    """Growth rates r and interactions B of the equivalent Lotka-Volterra system.

    With y_i = x_i / x_n (i < n) the replicator equation becomes, up to a change of
    speed, dy_i/dt = y_i (r_i + sum_j B_ij y_j), where r_i = a_in - a_nn and
    B_ij = a_ij - a_nj (Hofbauer 1981).
    """
    A = np.asarray(A, dtype=float)
    return A[:-1, -1] - A[-1, -1], A[:-1, :-1] - A[-1, :-1][None, :]
