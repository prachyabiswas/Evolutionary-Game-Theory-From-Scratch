"""Two models of bounded rationality: level-k reasoning and logit equilibrium."""

from __future__ import annotations

import numpy as np
from scipy.optimize import root

from .bimatrix import BimatrixGame


def level_k_guess(p: float, k: int, start: float = 50.0) -> float:
    """Guess of a level-k player in the "p times the average" game (level 0 guesses ``start``)."""
    return start * p**k


def undominated_bound(p: float, rounds: int, upper: float = 100.0) -> float:
    """Largest guess left after ``rounds`` rounds of eliminating dominated guesses (p < 1)."""
    return upper * p**rounds


def _softmax(u, lam):
    z = lam * (u - u.max())
    w = np.exp(z)
    return w / w.sum()


def logit_response(game: BimatrixGame, x, y, lam: float):
    """Each player's logit (softmax) reply with rationality ``lam`` to the other's mixture."""
    return _softmax(game.A @ y, lam), _softmax(np.asarray(x) @ game.B, lam)


def logit_path(game: BimatrixGame, lams):
    """Logit equilibria followed from lambda = 0 (uniform play) along increasing ``lams``.

    Returns arrays X (len(lams), n) and Y (len(lams), m). Each point solves
    x = softmax(lam A y), y = softmax(lam B^T x), starting from the previous one.
    """
    n, m = game.A.shape
    z = np.concatenate([np.full(n, 1 / n), np.full(m, 1 / m)])
    X, Y = [], []
    for lam in lams:
        def gap(v, lam=lam):
            a, b = logit_response(game, v[:n], v[n:], lam)
            return np.concatenate([v[:n] - a, v[n:] - b])

        sol = root(gap, z, method="hybr", tol=1e-12)
        if not sol.success or np.abs(gap(sol.x)).max() > 1e-8:
            raise RuntimeError(f"no logit equilibrium found near lambda = {lam}")
        z = sol.x
        X.append(z[:n].copy())
        Y.append(z[n:].copy())
    return np.array(X), np.array(Y)
