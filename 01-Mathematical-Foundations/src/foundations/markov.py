"""Markov chains for finite-population and repeated-game models.

Covers
- stationary distributions of finite chains,
- one-dimensional birth-death chains (fixation probability, stationary law),
- the Fermi (pairwise comparison) and aspiration switching rules,
- payoffs of memory-one strategies in the repeated Prisoner's Dilemma,
- zero-determinant strategies (equalizers, extortion, generosity) and the
  weak-selection robustness test of Stewart & Plotkin (2013).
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


# ----------------------------------------------------------------------
# Zero-determinant strategies (Press & Dyson 2012; Stewart & Plotkin 2013)
# ----------------------------------------------------------------------
_BASE = np.array([1.0, 1.0, 0.0, 0.0])


def _payoff_vectors(game: Game2x2):
    s_x = np.array([game.R, game.S, game.T, game.P])  # focal player X, states (CC, CD, DC, DD)
    s_y = np.array([game.R, game.T, game.S, game.P])  # co-player Y, same states seen by X
    return s_x, s_y


def zd_direction(game: Game2x2, chi: float, kappa: float) -> np.ndarray:
    """Direction c of the ZD family p = (1, 1, 0, 0) + phi * c.

    c = (S_X - kappa 1) - chi (S_Y - kappa 1): a strategy of this form enforces
    s_X - kappa = chi (s_Y - kappa) against every co-player.
    """
    s_x, s_y = _payoff_vectors(game)
    return (s_x - kappa) - chi * (s_y - kappa)


def zd_phi_max(game: Game2x2, chi: float, kappa: float) -> float:
    """Largest phi > 0 for which the ZD strategy is a valid probability vector (0 if none)."""
    c = zd_direction(game, chi, kappa)
    bound = np.inf
    for base, ci in zip(_BASE, c):
        if base == 1.0:            # p_i = 1 + phi c_i needs c_i <= 0
            if ci > 1e-12:
                return 0.0
            if ci < 0:
                bound = min(bound, 1.0 / -ci)
        else:                      # p_i = phi c_i needs c_i >= 0
            if ci < -1e-12:
                return 0.0
            if ci > 0:
                bound = min(bound, 1.0 / ci)
    return float(bound)


def zd_strategy(game: Game2x2, chi: float, kappa: float, phi: float | None = None) -> np.ndarray:
    """Memory-one ZD strategy (p_CC, p_CD, p_DC, p_DD) enforcing s_X - kappa = chi (s_Y - kappa).

    kappa = P gives extortion (chi > 1), kappa = R gives generosity (chi > 1).
    If ``phi`` is omitted, the midpoint of its feasible range is used.
    """
    phi_max = zd_phi_max(game, chi, kappa)
    if phi_max <= 0:
        raise ValueError("no feasible ZD strategy for these chi and kappa")
    if phi is None:
        phi = phi_max / 2.0
    if not 0 < phi <= phi_max + 1e-12:
        raise ValueError(f"phi must lie in (0, {phi_max:.6g}]")
    return np.clip(_BASE + phi * zd_direction(game, chi, kappa), 0.0, 1.0)


def equalizer_strategy(game: Game2x2, p_cc: float, p_dd: float) -> np.ndarray:
    """Press-Dyson equalizer: fixes the co-player's score whatever he does (their Eq. 8)."""
    R, S, T, P = game.R, game.S, game.T, game.P
    p_cd = (p_cc * (T - P) - (1 + p_dd) * (T - R)) / (R - P)
    p_dc = ((1 - p_cc) * (P - S) + p_dd * (R - S)) / (R - P)
    p = np.array([p_cc, p_cd, p_dc, p_dd])
    if np.any(p < -1e-12) or np.any(p > 1 + 1e-12):
        raise ValueError("this (p_cc, p_dd) gives no feasible equalizer")
    return np.clip(p, 0.0, 1.0)


def equalizer_score(game: Game2x2, p_cc: float, p_dd: float) -> float:
    """Co-player score enforced by the equalizer: ((1 - p_cc) P + p_dd R) / ((1 - p_cc) + p_dd)."""
    return float(((1 - p_cc) * game.P + p_dd * game.R) / ((1 - p_cc) + p_dd))


def weak_selection_robust(s_xx: float, s_xy: float, s_yx: float, s_yy: float, N: int) -> bool:
    """Stewart & Plotkin (2013), Eq. 1: resident Y resists mutant X under weak selection.

    s_ab is the payoff of a against b. True when a single X cannot be favoured to replace Y.
    """
    return s_xx * (N - 2) + s_xy * (2 * N - 1) <= s_yx * (N + 1) + 2 * s_yy * (N - 2) + 1e-12
