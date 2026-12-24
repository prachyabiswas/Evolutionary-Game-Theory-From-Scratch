"""Memory-one strategies in repeated and stochastic Prisoner's Dilemmas.

A strategy is an array p[s, o]: probability to cooperate when the current state of the
environment is s and the last outcome was o in {CC, CD, DC, DD} (own move first).
An ordinary repeated game has one state.
"""

from __future__ import annotations

from itertools import product

import numpy as np

from foundations.markov import stationary_distribution

SWAP = np.array([0, 2, 1, 3])                    # the same outcome seen by the co-player
COOPERATORS = np.array([2, 1, 1, 0])             # number of cooperators in each outcome
NAMES = {(1, 1, 1, 1): "ALLC", (0, 0, 0, 0): "ALLD", (1, 0, 1, 0): "TFT", (1, 0, 0, 1): "WSLS", (1, 0, 0, 0): "GRIM"}


def donation(b: float, c: float) -> np.ndarray:
    """Payoffs (R, S, T, P) of the donation game."""
    return np.array([b - c, -c, b, 0.0])


def pure_strategies(states: int = 1, error: float = 0.0) -> np.ndarray:
    """All 2^(4 states) deterministic strategies, shape (K, states, 4), with implementation errors."""
    raw = np.array(list(product((1.0, 0.0), repeat=4 * states))).reshape(-1, states, 4)
    return raw * (1 - 2 * error) + error


def _transition(p, q, Q):
    """Batched transition matrices on (state, outcome), shape (..., 4S, 4S).

    Q[s, m] = probability that the next state is state 0 after m cooperators in state s
    (two states), or None for one state.
    """
    S = p.shape[-2]
    if S == 1:
        to_state = np.ones((1, 4, 1))
    else:
        good = np.asarray(Q, dtype=float)[:, COOPERATORS]                 # (S, 4)
        to_state = np.stack([good, 1 - good], axis=-1)                    # (s, o, s')
    pc = np.moveaxis(p, -2, -1)                                           # (..., o, s')
    qc = np.moveaxis(q, -2, -1)[..., SWAP, :]
    joint = np.stack([pc * qc, pc * (1 - qc), (1 - pc) * qc, (1 - pc) * (1 - qc)], axis=-1)    # (..., o, s', o')
    M = to_state[:, :, :, None] * joint[..., None, :, :, :]               # (..., s, o, s', o')
    return M.reshape(M.shape[:-4] + (4 * S, 4 * S))


def long_run_payoffs(p, q, payoffs, Q=None):
    """Mean payoff of p against q and cooperation rate of p, without discounting (batched).

    ``payoffs`` has shape (S, 4): (R, S, T, P) in every state. All transition
    probabilities must lie strictly between 0 and 1 (use a small error rate).
    """
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    M = _transition(p, q, Q)
    n = M.shape[-1]
    B = np.swapaxes(M, -1, -2) - np.eye(n)
    B[..., -1, :] = 1.0
    rhs = np.zeros(n)
    rhs[-1] = 1.0
    v = np.linalg.solve(B, np.broadcast_to(rhs, B.shape[:-1])[..., None])[..., 0]
    own = np.tile(np.array([1.0, 1.0, 0.0, 0.0]), n // 4)
    return v @ np.asarray(payoffs, dtype=float).reshape(-1), v @ own


def discounted_payoffs(p, q, payoffs, delta: float, first=(1.0, 1.0)):
    """(payoff of p, payoff of q) in a one-state repeated game with continuation probability delta."""
    p, q = np.asarray(p, dtype=float).reshape(1, 4), np.asarray(q, dtype=float).reshape(1, 4)
    a, b = first
    v0 = np.array([a * b, a * (1 - b), (1 - a) * b, (1 - a) * (1 - b)])
    M = _transition(p, q, None)
    v = (1 - delta) * v0 @ np.linalg.inv(np.eye(4) - delta * M)
    payoffs = np.asarray(payoffs, dtype=float)
    return float(v @ payoffs), float(v @ payoffs[SWAP])


# ----------------------------------------------------------------------
# Partners and rivals (Hilbe, Chatterjee & Nowak 2018, Box 2)
# ----------------------------------------------------------------------
def is_partner(p, payoffs, delta: float, first: float = 1.0) -> bool:
    """Characterisation of partner strategies among memory-one strategies (needs T + S < 2R)."""
    R, S, T, P = payoffs
    p1, p2, p3, p4 = np.asarray(p, dtype=float).reshape(4)
    return bool(first == 1 and p1 == 1
                and delta * (T - R) * p4 - delta * (R - P) * (1 - p2) + (1 - delta) * (T - R) < 0
                and delta * (T - R) * p3 - delta * (R - S) * (1 - p2) + (1 - delta) * (T - R) < 0)


def is_rival(p, delta: float, first: float = 0.0) -> bool:
    p1, p2, p3, p4 = np.asarray(p, dtype=float).reshape(4)
    return bool(first == 0 and p4 == 0 and delta * (p2 + p3) <= 1)


def best_reply_outcomes(p, payoffs, delta: float, first: float = 1.0):
    """Payoff pairs (own, co-player) for all 32 deterministic memory-one replies.

    A best reply to a memory-one strategy can always be found among them.
    """
    out = []
    for start in (1.0, 0.0):
        for q in pure_strategies():
            a, b = discounted_payoffs(p, q, payoffs, delta, (first, start))
            out.append((a, b))
    return np.array(out)


# ----------------------------------------------------------------------
# Evolution with rare mutations
# ----------------------------------------------------------------------
def payoff_table(strategies, payoffs, Q=None):
    """(U, C): payoff and cooperation rate of strategy i against strategy j."""
    K = len(strategies)
    p = np.repeat(strategies, K, axis=0)
    q = np.tile(strategies, (K, 1, 1))
    u, c = long_run_payoffs(p, q, payoffs, Q)
    return u.reshape(K, K), c.reshape(K, K)


def selection_mutation(U, N: int, beta: float) -> np.ndarray:
    """Share of time at each uniform population for rare mutations (Fermi process), vectorised."""
    U = np.asarray(U, dtype=float)
    K = len(U)
    j = np.arange(1, N)
    own = np.diag(U)
    # mutant m (row) in resident r (column): payoff advantage with j mutants, summed over j
    a, b, c, d = own[:, None], U, U.T, own[None, :]
    slope, const = (a - b - c + d) / (N - 1), (-a + b * N - d * N + d) / (N - 1)
    total = slope[..., None] * j * (j + 1) / 2 + const[..., None] * j
    e = -beta * total
    top = np.maximum(e.max(axis=-1), 0)
    rho = np.exp(-top) / (np.exp(-top) + np.exp(e - top[..., None]).sum(axis=-1))
    P = rho.T / (K - 1)                                       # rows: resident, columns: mutant
    np.fill_diagonal(P, 0)
    P = P / P.sum(axis=1).max()
    np.fill_diagonal(P, 1 - P.sum(axis=1))
    return np.clip(stationary_distribution(P), 0, None)


def evolved_cooperation(strategies, payoffs, N: int, beta: float, Q=None):
    """(cooperation rate, shares of time) in the rare-mutation limit."""
    U, C = payoff_table(strategies, payoffs, Q)
    share = selection_mutation(U, N, beta)
    return float(share @ np.diag(C)), share
