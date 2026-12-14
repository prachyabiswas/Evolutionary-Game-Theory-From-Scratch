"""Multiplayer two-strategy games: the gain function and its interior equilibria.

In a d-player game an A-player whose d - 1 co-players include k A-players
earns a_k, a B-player earns b_k. With A at frequency x and random grouping,

    x' = x (1 - x) g(x),   g(x) = sum_k C(d-1, k) x^k (1-x)^(d-1-k) beta_k,

with beta_k = a_k - b_k (see the review of Gokhale & Traulsen 2014). g is a
polynomial of degree at most d - 1, so it has at most d - 1 roots in (0, 1).
With y = x / (1 - x) it becomes an ordinary polynomial whose coefficients
C(d-1, k) beta_k have the signs of beta_k, so by Descartes' rule of signs it
has no more roots in (0, 1) than sign changes in (beta_0, ..., beta_{d-1}),
and the same parity.
"""

from __future__ import annotations

from math import comb

import numpy as np


def gain_coefficients(a, b) -> np.ndarray:
    """beta_k = a_k - b_k for k = 0, ..., d - 1."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.shape != b.shape or a.ndim != 1:
        raise ValueError("a and b must be 1-d arrays of the same length d")
    return a - b


def gain_function(beta, x):
    """g(x) = sum_k C(d-1, k) x^k (1-x)^(d-1-k) beta_k (vectorised in x)."""
    beta = np.asarray(beta, dtype=float)
    m = len(beta) - 1
    x = np.asarray(x, dtype=float)
    return sum(comb(m, k) * x**k * (1 - x) ** (m - k) * beta[k] for k in range(m + 1))


def sign_changes(beta, tol: float = 0.0) -> int:
    """Number of sign changes in a sequence, zeros skipped."""
    s = [np.sign(v) for v in beta if abs(v) > tol]
    return int(sum(1 for u, v in zip(s, s[1:]) if u != v))


def interior_equilibria(beta, tol: float = 1e-10) -> list:
    """Roots of g in (0, 1), each with its stability under x' = x(1-x)g(x).

    With y = x / (1 - x), g(x) (1 - x)^-(d-1) = sum_k C(d-1, k) beta_k y^k,
    an ordinary polynomial whose positive roots map back to x = y / (1 + y).
    Returns a list of (x*, "stable" | "unstable" | "degenerate").
    """
    beta = np.asarray(beta, dtype=float)
    m = len(beta) - 1
    coeffs = np.array([comb(m, k) * beta[k] for k in range(m, -1, -1)])  # highest power first
    nz = np.flatnonzero(np.abs(coeffs) > tol)
    if len(nz) == 0:
        raise ValueError("g is identically zero: every x is an equilibrium")
    coeffs = coeffs[nz[0]:]
    out = []
    for y in np.roots(coeffs):
        if abs(y.imag) > 1e-9 or y.real <= tol:
            continue
        x = y.real / (1 + y.real)
        h = 1e-6
        slope = (gain_function(beta, x + h) - gain_function(beta, x - h)) / (2 * h)
        kind = "stable" if slope < -1e-9 else "unstable" if slope > 1e-9 else "degenerate"
        out.append((float(x), kind))
    return sorted(out)


def public_goods_game(d: int, r: float, c: float = 1.0):
    """Linear public goods game: cooperators pay c, the pot r c (#cooperators) is shared by d.

    Returns (a, b): a_k for a cooperator with k cooperating co-players, b_k for a defector.
    """
    k = np.arange(d)
    a = r * c * (k + 1) / d - c
    b = r * c * k / d
    return a, b


def volunteers_dilemma(d: int, benefit: float, cost: float):
    """Everyone gets ``benefit`` if at least one volunteers; volunteers pay ``cost``."""
    k = np.arange(d)
    a = np.full(d, benefit - cost)
    b = np.where(k > 0, benefit, 0.0)
    return a, b


def random_root_counts(d: int, samples: int, rng=None, dist: str = "uniform",
                       chunk: int = 5000) -> np.ndarray:
    """Share of random d-player games with 0, 1, ..., d-1 interior equilibria.

    a_k and b_k are drawn independently from U(0, 1) (``dist="uniform"``) or
    N(0, 1) (``dist="normal"``); counting uses the sign changes of g on a
    fine grid, which is exact up to roots closer together than the grid.
    """
    rng = np.random.default_rng(rng)
    draw = rng.uniform if dist == "uniform" else rng.standard_normal
    if dist not in ("uniform", "normal"):
        raise ValueError("dist must be 'uniform' or 'normal'")
    x = np.linspace(0, 1, 2001)[1:-1]
    m = d - 1
    basis = np.array([comb(m, k) * x**k * (1 - x) ** (m - k) for k in range(d)])  # d x grid
    tally = np.zeros(d)
    done = 0
    while done < samples:  # in chunks, to keep memory small
        size = min(chunk, samples - done)
        beta = draw(size=(size, d)) - draw(size=(size, d))
        g = beta @ basis
        counts = np.sum(np.signbit(g[:, 1:]) != np.signbit(g[:, :-1]), axis=1)
        tally += np.bincount(counts, minlength=d)[:d]
        done += size
    return tally / samples
