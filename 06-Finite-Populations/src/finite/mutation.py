"""Mutation-selection balance."""

from __future__ import annotations

import numpy as np

from foundations.markov import birth_death_stationary, stationary_distribution

from .chains import fermi_process, moran
from .fixation import fixation_pair


def stationary(M, N: int, beta: float, u: float, process: str = "fermi") -> np.ndarray:
    """Stationary distribution of the number of A players with mutation rate u."""
    rates = fermi_process if process == "fermi" else moran
    return birth_death_stationary(*rates(M, N, beta, u))


def abundance(M, N: int, beta: float, u: float, process: str = "fermi") -> float:
    """Mean share of A in mutation-selection balance."""
    return float(np.arange(N + 1) @ stationary(M, N, beta, u, process) / N)


def structure_coefficient_well_mixed(N: int) -> float:
    """sigma in the condition sigma a + b > c + sigma d (Tarnita et al. 2009)."""
    return (N - 2) / N


# ----------------------------------------------------------------------
# Rare mutations: jumps between uniform populations
# ----------------------------------------------------------------------
def rare_mutation_chain(A, N: int, beta: float) -> np.ndarray:
    """Transition matrix between uniform populations (Fudenberg & Imhof 2006).

    Entry (i, j): a mutant j appears in a population of i and takes over.
    """
    A = np.asarray(A, dtype=float)
    n = len(A)
    P = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                rho, _ = fixation_pair([[A[j, j], A[j, i]], [A[i, j], A[i, i]]], N, beta)
                P[i, j] = rho / (n - 1)
        P[i, i] = 1 - P[i].sum()
    return P


def rare_mutation_distribution(A, N: int, beta: float) -> np.ndarray:
    """Long-run share of time spent in each uniform population."""
    P = rare_mutation_chain(A, N, beta)
    off = P - np.diag(np.diag(P))
    scale = off.sum(axis=1).max()                         # speed up the chain; same stationary law
    Q = off / scale
    np.fill_diagonal(Q, 1 - Q.sum(axis=1))
    return stationary_distribution(Q)


def three_strategy_stationary(A, N: int, beta: float, u: float) -> np.ndarray:
    """Mean shares of three strategies in the Fermi process with exploration rate u, exactly.

    Solves the stationary distribution on all (N+1)(N+2)/2 compositions. A player
    explores with probability u (one of the two other strategies, at random) and
    imitates otherwise, as in ``finite.simulate``.
    """
    from scipy.sparse import csc_matrix
    from scipy.sparse.linalg import splu

    A = np.asarray(A, dtype=float)
    states = [(i, j, N - i - j) for i in range(N + 1) for j in range(N + 1 - i)]
    index = {s: k for k, s in enumerate(states)}
    rows, cols, vals = [], [], []
    for s in states:
        n = np.array(s, dtype=float)
        f = (A @ n - np.diag(A)) / (N - 1)
        for i in range(3):
            if n[i] == 0:
                continue
            for j in range(3):
                if i == j:
                    continue
                rate = u * n[i] / N / 2
                if n[j] > 0:
                    z = np.clip(beta * (f[j] - f[i]), -700, 700)
                    rate += (1 - u) * n[i] / N * n[j] / (N - 1) / (1 + np.exp(-z))
                t = list(s)
                t[i] -= 1
                t[j] += 1
                rows += [index[tuple(t)], index[s]]          # generator, transposed
                cols += [index[s], index[s]]
                vals += [rate, -rate]
    size = len(states)
    G = csc_matrix((vals, (rows, cols)), shape=(size, size)).tolil()
    G[0, :] = 1.0                                            # replace one equation by the normalisation
    b = np.zeros(size)
    b[0] = 1.0
    psi = splu(G.tocsc()).solve(b)
    return psi @ np.array(states, dtype=float) / N


def repeated_pd_with_cost(rounds: int, cost: float = 0.8, payoffs=(3, 0, 5, 1)) -> np.ndarray:
    """ALLC, ALLD and TFT in a Prisoner's Dilemma of ``rounds`` rounds; TFT pays a complexity cost.

    The game of Imhof, Fudenberg & Nowak (2005). Payoffs are totals over all rounds.
    """
    R, S, T, P = payoffs
    m = rounds
    return np.array([[R * m, S * m, R * m],
                     [T * m, P * m, T + P * (m - 1)],
                     [R * m - cost, S + P * (m - 1) - cost, R * m - cost]], dtype=float)
