"""Fixation probabilities and times of birth-death chains with absorbing ends."""

from __future__ import annotations

import numpy as np

from .chains import advantage


def ratios(plus, minus) -> np.ndarray:
    """gamma_i = T_i^- / T_i^+ for i = 1..N-1."""
    return np.asarray(minus)[1:-1] / np.asarray(plus)[1:-1]


def fixation_from(plus, minus) -> np.ndarray:
    """phi[i] = probability that A takes over from i A players, i = 0..N."""
    logs = np.concatenate([[0.0], np.cumsum(np.log(ratios(plus, minus)))])
    w = np.exp(logs - logs.max())
    phi = np.concatenate([[0.0], np.cumsum(w)])
    return phi / phi[-1]


def fixation_pair(M, N: int, beta: float) -> tuple[float, float]:
    """(rho_A, rho_B): one A among B players, one B among A players.

    Valid for the Fermi process and for the Moran process with exponential fitness:
    both have gamma_i = exp(-beta (pi_A - pi_B)).
    """
    logs = np.concatenate([[0.0], np.cumsum(-beta * advantage(M, N))])
    w = np.exp(logs - logs.max())
    total = w.sum()
    return float(w[0] / total), float(w[-1] / total)


def constant_fitness(r: float, N: int, i: int = 1) -> float:
    """Fixation probability of i mutants with relative fitness r in the Moran process."""
    return i / N if r == 1 else (1 - r ** (-float(i))) / (1 - r ** (-float(N)))


def absorption_times(plus, minus) -> tuple[float, float, float]:
    """Mean times in steps from one A player.

    Returns (unconditional time until either type is gone, time conditional on
    fixation of A, time conditional on loss of A).
    """
    plus, minus = np.asarray(plus, dtype=float), np.asarray(minus, dtype=float)
    N = len(plus) - 1
    phi = fixation_from(plus, minus)
    g = ratios(plus, minus)

    def total(weight):
        s, out = 0.0, 0.0
        for k in range(1, N):
            s = g[k - 1] * s + weight[k] / plus[k]
            out += s
        return out

    t_all = phi[1] * total(np.ones(N + 1))
    t_fix = total(phi)
    t_loss = (t_all - phi[1] * t_fix) / (1 - phi[1])
    return float(t_all), float(t_fix), float(t_loss)


# ----------------------------------------------------------------------
# Weak selection
# ----------------------------------------------------------------------
def weak_selection_fixation(M, N: int, beta: float) -> float:
    """First-order expansion rho_A = 1/N + beta/N^2 * sum_i (N - i) Delta_i."""
    i = np.arange(1, N)
    return 1 / N + beta / N**2 * float(np.sum((N - i) * advantage(M, N)))


def invades_against_drift(M, N: int) -> bool:
    """Is rho_A > 1/N for weak selection? (one-third law for large N)"""
    i = np.arange(1, N)
    return bool(np.sum((N - i) * advantage(M, N)) > 0)


def more_abundant(M, N: int) -> bool:
    """Is rho_A > rho_B? Holds at every intensity: a (N-2) + b N > c N + d (N-2)."""
    (a, b), (c, d) = np.asarray(M, dtype=float)
    return a * (N - 2) + b * N > c * N + d * (N - 2)


def is_ess_n(M, N: int, beta: float) -> bool:
    """Is B evolutionarily stable in a population of N (Nowak et al. 2004)?

    (i) a single A player earns less than a B player, (ii) rho_A < 1/N.
    """
    return bool(advantage(M, N)[0] < 0 and fixation_pair(M, N, beta)[0] < 1 / N)
