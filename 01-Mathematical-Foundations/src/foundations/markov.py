"""Markov chains for finite-population and repeated-game models.

Covers
- stationary distributions of finite chains,
- one-dimensional birth-death chains (fixation probability, stationary law),
- the Fermi (pairwise comparison) and aspiration switching rules,
- payoffs of memory-one strategies in the repeated Prisoner's Dilemma.
"""

from __future__ import annotations

import numpy as np

from .games import Game2x2


# ----------------------------------------------------------------------
# General finite chains
# ----------------------------------------------------------------------
def stationary_distribution(P) -> np.ndarray:
    """Stationary row vector pi with pi P = pi and sum(pi) = 1.

    Solves the linear system (P^T - I) pi = 0 with the normalisation
    appended, which is more robust than picking an eigenvector.
    """
    P = np.asarray(P, dtype=float)
    n = P.shape[0]
    if not np.allclose(P.sum(axis=1), 1.0):
        raise ValueError("rows of a transition matrix must sum to 1")
    M = np.vstack([P.T - np.eye(n), np.ones(n)])
    b = np.zeros(n + 1)
    b[-1] = 1.0
    pi, *_ = np.linalg.lstsq(M, b, rcond=None)
    return pi


# ----------------------------------------------------------------------
# Birth-death chains on {0, 1, ..., N}
# ----------------------------------------------------------------------
def fixation_probability(t_plus, t_minus) -> float:
    """Probability that one mutant (state 1) takes over (state N).

    ``t_plus[i]`` and ``t_minus[i]`` are T_i^+ and T_i^- for i = 0..N;
    only i = 1..N-1 are used. rho = 1 / (1 + sum_k prod_{j<=k} T_j^- / T_j^+).
    """
    t_plus = np.asarray(t_plus, dtype=float)
    t_minus = np.asarray(t_minus, dtype=float)
    N = t_plus.size - 1
    gamma = t_minus[1:N] / t_plus[1:N]
    return float(1.0 / (1.0 + np.sum(np.cumprod(gamma))))


def birth_death_stationary(t_plus, t_minus) -> np.ndarray:
    """Stationary law of a birth-death chain without absorbing states.

    Detailed balance psi_{j+1} T_{j+1}^- = psi_j T_j^+ gives
    psi_j = psi_0 prod_{l<j} T_l^+ / T_{l+1}^-. Computed in log space.
    """
    t_plus = np.asarray(t_plus, dtype=float)
    t_minus = np.asarray(t_minus, dtype=float)
    log_ratio = np.log(t_plus[:-1]) - np.log(t_minus[1:])
    log_psi = np.concatenate([[0.0], np.cumsum(log_ratio)])
    log_psi -= log_psi.max()
    psi = np.exp(log_psi)
    return psi / psi.sum()


def birth_death_matrix(t_plus, t_minus) -> np.ndarray:
    """Full tridiagonal transition matrix of a birth-death chain."""
    t_plus = np.asarray(t_plus, dtype=float)
    t_minus = np.asarray(t_minus, dtype=float)
    n = t_plus.size
    P = np.zeros((n, n))
    for i in range(n):
        if i + 1 < n:
            P[i, i + 1] = t_plus[i]
        if i - 1 >= 0:
            P[i, i - 1] = t_minus[i]
        P[i, i] = 1.0 - P[i].sum()
    return P


# ----------------------------------------------------------------------
# Switching rules
# ----------------------------------------------------------------------
def fermi(payoff_gain, K: float):
    """Fermi rule: probability of adopting a strategy that earns ``payoff_gain`` more.

    1 / (1 + exp(-gain / K)); K is the noise (irrationality) of imitation.
    """
    return 1.0 / (1.0 + np.exp(-np.asarray(payoff_gain, dtype=float) / K))


def aspiration_switch(aspiration: float, payoff, omega: float):
    """Aspiration rule: probability of switching when ``payoff`` falls short.

    1 / (1 + exp(-omega (aspiration - payoff))), as in Du et al. (2014).
    """
    return 1.0 / (1.0 + np.exp(-omega * (aspiration - np.asarray(payoff, dtype=float))))


def finite_population_payoffs(game: Game2x2, N: int):
    """Average payoffs of C and D players when i of N play C (no self-play)."""
    i = np.arange(N + 1, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        f_c = (game.R * (i - 1) + game.S * (N - i)) / (N - 1)
        f_d = (game.T * i + game.P * (N - i - 1)) / (N - 1)
    return f_c, f_d


def pairwise_comparison_rates(game: Game2x2, N: int, K: float):
    """T_i^+ and T_i^- for imitation with the Fermi rule in a population of N."""
    i = np.arange(N + 1, dtype=float)
    f_c, f_d = finite_population_payoffs(game, N)
    meet = i * (N - i) / (N * (N - 1))  # pick one C and one D (either order)
    t_plus = meet * fermi(f_c - f_d, K)
    t_minus = meet * fermi(f_d - f_c, K)
    return np.nan_to_num(t_plus), np.nan_to_num(t_minus)


def aspiration_rates(game: Game2x2, N: int, omega: float, aspiration: float):
    """T_i^+ and T_i^- for aspiration-driven self-learning (Du et al. 2014, d = 2)."""
    i = np.arange(N + 1, dtype=float)
    f_c, f_d = finite_population_payoffs(game, N)
    t_plus = (N - i) / N * aspiration_switch(aspiration, np.nan_to_num(f_d), omega)
    t_minus = i / N * aspiration_switch(aspiration, np.nan_to_num(f_c), omega)
    return t_plus, t_minus


# ----------------------------------------------------------------------
# Memory-one strategies in the repeated Prisoner's Dilemma
# ----------------------------------------------------------------------
#: Strategies as (p_CC, p_CD, p_DC, p_DD): probability to cooperate after
#: the previous outcome (own move, co-player's move).
MEMORY_ONE = {
    "ALLC": (1.0, 1.0, 1.0, 1.0),
    "ALLD": (0.0, 0.0, 0.0, 0.0),
    "TFT": (1.0, 0.0, 1.0, 0.0),
    "GRIM": (1.0, 0.0, 0.0, 0.0),
    "WSLS": (1.0, 0.0, 0.0, 1.0),
}


def memory_one_payoffs(p, q, game: Game2x2, error: float = 0.01):
    """Long-run payoffs and cooperation rates of two memory-one strategies.

    The repeated game is a Markov chain on the outcomes (CC, CD, DC, DD),
    seen from player 1. Each intended move is flipped with probability
    ``error``, which makes the chain ergodic.
    """
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    p = (1 - error) * p + error * (1 - p)
    q = (1 - error) * q + error * (1 - q)
    q = q[[0, 2, 1, 3]]  # player 2 sees CD as DC and vice versa
    M = np.array([[p[s] * q[s], p[s] * (1 - q[s]), (1 - p[s]) * q[s], (1 - p[s]) * (1 - q[s])]
                  for s in range(4)])
    v = stationary_distribution(M)
    pay1 = v @ np.array([game.R, game.S, game.T, game.P])
    pay2 = v @ np.array([game.R, game.T, game.S, game.P])
    coop1 = v[0] + v[1]
    coop2 = v[0] + v[2]
    return float(pay1), float(pay2), float(coop1), float(coop2)
