"""Tools that connect learning algorithms with evolutionary dynamics.

- softmax (logit / Gibbs-Boltzmann) choice and the Gibbs entropy
- exponential reinforcement learning and its replicator limit
- Boltzmann Q-learning (FAQ) dynamics: replicator plus an entropy term
- Fehr-Schmidt inequity aversion as a transformation of a 2x2 game
- Hoeffding sample sizes for empirical (meta-)games
"""

from __future__ import annotations

import numpy as np

from .games import Game2x2


def softmax(y, beta: float = 1.0) -> np.ndarray:
    """x_i = exp(beta y_i) / sum_j exp(beta y_j), computed stably."""
    z = beta * np.asarray(y, dtype=float)
    z = z - z.max()
    w = np.exp(z)
    return w / w.sum()


def gibbs_entropy(x) -> float:
    """H(x) = -sum_i x_i log x_i, with 0 log 0 = 0."""
    x = np.asarray(x, dtype=float)
    x = x[x > 0]
    return float(-np.sum(x * np.log(x)))


def regularised_objective(x, y, beta: float) -> float:
    """<y, x> + H(x) / beta: the quantity that softmax(y, beta) maximises on the simplex."""
    return float(np.dot(y, x) + gibbs_entropy(x) / beta)


def exponential_learning_rhs(A, B):
    """Exponential (logit) reinforcement learning on scores (Mertikopoulos & Sandholm 2016).

    State z = (y1, y2) are cumulative payoff scores; strategies are softmax(y).
    dy1/dt = A x2,  dy2/dt = B^T x1.
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    n = A.shape[0]

    def rhs(_t, z):
        y1, y2 = z[:n], z[n:]
        x1, x2 = softmax(y1), softmax(y2)
        return np.concatenate([A @ x2, B.T @ x1])

    return rhs


def faq_rhs(A, B, alpha: float, temperature: float):
    """Frequency-adjusted Boltzmann Q-learning dynamics (Tuyls et al. 2003).

    dx_i/dt = alpha x_i / tau [(A y)_i - x^T A y] - alpha x_i [log x_i - sum_k x_k log x_k]
    and likewise for y with B^T x.
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    n = A.shape[0]

    def part(x, f):
        selection = x * (f - x @ f) / temperature
        exploration = x * (np.log(x) - x @ np.log(x))
        return alpha * (selection - exploration)

    def rhs(_t, z):
        x, y = z[:n], z[n:]
        return np.concatenate([part(x, A @ y), part(y, B.T @ x)])

    return rhs


def inequity_averse_game(game: Game2x2, envy: float, guilt: float) -> Game2x2:
    """Two-player Fehr-Schmidt transformation of a symmetric 2x2 game.

    U_i = r_i - envy * max(r_j - r_i, 0) - guilt * max(r_i - r_j, 0).
    Only the off-diagonal payoffs change: S loses envy (T - S) and T loses
    guilt (T - S) when T > S.
    """
    gap = game.T - game.S
    S = game.S - envy * max(gap, 0.0) - guilt * max(-gap, 0.0)
    T = game.T - guilt * max(gap, 0.0) - envy * max(-gap, 0.0)
    return Game2x2(R=game.R, S=S, T=T, P=game.P)


def hoeffding_samples(epsilon: float, delta: float, n_entries: int) -> int:
    """Samples per payoff entry so that every entry is within epsilon w.p. >= 1 - delta.

    Payoffs are assumed to lie in [0, 1]. Solves
    (1 - 2 exp(-2 epsilon^2 n))^n_entries >= 1 - delta for n (Tuyls et al. 2018).
    """
    per_entry = 1.0 - (1.0 - delta) ** (1.0 / n_entries)
    n = np.log(2.0 / per_entry) / (2.0 * epsilon**2)
    return int(np.ceil(n))
