"""Exact results on small graphs by solving the Markov chain on all 2^N states.

W[i, j] is the weight of the edge from i to j; a step from i goes to j with
probability W[i, j] / sum_j W[i, j]. "bd" (Birth-death): a parent is chosen in
proportion to fitness, its offspring replaces a random neighbour. "db" (death-Birth):
a random node dies, its neighbours compete in proportion to weight times fitness.
"""

from __future__ import annotations

import numpy as np


def _states(N: int) -> np.ndarray:
    return ((np.arange(2**N)[:, None] >> np.arange(N)) & 1).astype(float)


def _flips(W, fitness, process: str):
    """Probability that node j changes its type, for every state: array (2^N, N)."""
    W = np.asarray(W, dtype=float)
    N = len(W)
    P = W / W.sum(axis=1, keepdims=True)
    s = _states(N)
    differ = (s[:, :, None] != s[:, None, :]).astype(float)                 # (state, i, j)
    if process == "bd":
        parent = fitness / fitness.sum(axis=1, keepdims=True)
        return np.einsum("si,ij,sij->sj", parent, P, differ)
    if process == "db":
        weight = P[None, :, :] * fitness[:, None, :]                        # node j dies, neighbour i enters
        weight = weight / weight.sum(axis=2, keepdims=True)
        return np.einsum("sji,sij->sj", weight, differ) / N
    raise ValueError(process)


def constant_fitness(N: int, r: float) -> np.ndarray:
    return np.where(_states(N) == 1, r, 1.0)


def game_fitness(W, M, delta: float, average: bool = True) -> np.ndarray:
    """exp(delta * payoff) in every state for a 2x2 game M = ((R, S), (T, P)), type 1 = first strategy."""
    W = np.asarray(W, dtype=float)
    (R, S), (T, P) = np.asarray(M, dtype=float)
    s = _states(len(W))
    coop = s @ W.T                                                          # weight of cooperating neighbours
    deg = W.sum(axis=1)
    pay = s * (R * coop + S * (deg - coop)) + (1 - s) * (T * coop + P * (deg - coop))
    return np.exp(delta * (pay / deg if average else pay))


def donation_fitness(B, C, delta: float) -> np.ndarray:
    """1 + delta * payoff in every state when a type-1 player at l gives B[l, k] to k and pays C[l]."""
    s = _states(len(C))
    return 1 + delta * (s @ np.asarray(B, dtype=float) - s * np.asarray(C, dtype=float))


def fixation(W, fitness, process: str = "db") -> np.ndarray:
    """phi[i]: probability that type 1 takes over from a single player at node i."""
    N = len(W)
    flip = _flips(W, fitness, process)
    size = 2**N
    A = np.zeros((size, size))
    idx = np.arange(size)
    for j in range(N):
        A[idx, idx ^ (1 << j)] = -flip[:, j]
    A[idx, idx] = flip.sum(axis=1)
    A[0], A[-1] = 0, 0
    A[0, 0] = A[-1, -1] = 1
    b = np.zeros(size)
    b[-1] = 1
    phi = np.linalg.solve(A, b)
    return phi[1 << np.arange(N)]


def mean_fixation(W, fitness, process: str = "db") -> float:
    """Fixation probability of one mutant at a uniformly random node."""
    return float(fixation(W, fitness, process).mean())


def star_fixation(leaves: int, r: float, process: str) -> float:
    """Fixation probability of one mutant (random node) on a star of any size: states (hub type, mutant leaves)."""
    n = leaves
    size = 2 * (n + 1)
    A, b = np.eye(size), np.zeros(size)

    def index(hub, i):
        return hub * (n + 1) + i

    for hub in (0, 1):
        for i in range(n + 1):
            if (hub, i) in ((0, 0), (1, n)):
                b[index(hub, i)] = hub
                continue
            if process == "bd":                       # rates up to the common factor 1/(total fitness)
                spread = (r * (n - i) / n) if hub else (i / n)
                flip = (n - i) if hub else r * i
            elif process == "db":                     # rates up to the common factor 1/(n + 1)
                spread = (n - i) if hub else i
                flip = ((n - i) if hub else r * i) / (r * i + n - i)
            else:
                raise ValueError(process)
            row = index(hub, i)
            total = spread + flip
            A[row, index(hub, i + (1 if hub else -1))] -= spread / total
            A[row, index(1 - hub, i)] -= flip / total
    phi = np.linalg.solve(A, b)
    return float((phi[index(1, 0)] + n * phi[index(0, 1)]) / (n + 1))


def classify_graph(W, process: str, r: float = 1.1, tol: float = 1e-9) -> str:
    """Compare with the well-mixed population of the same size and update rule."""
    N = len(W)
    full = np.ones((N, N)) - np.eye(N)
    up = mean_fixation(W, constant_fitness(N, r), process) - mean_fixation(full, constant_fitness(N, r), process)
    down = mean_fixation(W, constant_fitness(N, 1 / r), process) - mean_fixation(full, constant_fitness(N, 1 / r), process)
    if abs(up) < tol and abs(down) < tol:
        return "equivalent"
    if up > tol and down < -tol:
        return "amplifier"
    if up < -tol and down > tol:
        return "suppressor"
    return "neither"


def stationary_share(W, fitness, u: float, process: str = "db") -> float:
    """Mean share of type 1 when every new occupant mutates (random type) with probability u."""
    N = len(W)
    s = _states(N)
    flip = _flips(W, fitness, process)
    W = np.asarray(W, dtype=float)
    P = W / W.sum(axis=1, keepdims=True)
    if process == "db":
        turnover = np.full(s.shape, 1 / N)
    else:
        parent = fitness / fitness.sum(axis=1, keepdims=True)
        turnover = parent @ P
    flip = (1 - u) * flip + u * turnover / 2
    size = 2**N
    A = np.zeros((size, size))
    idx = np.arange(size)
    for j in range(N):
        A[idx ^ (1 << j), idx] += flip[:, j]
        A[idx, idx] -= flip[:, j]
    A[0] = 1
    b = np.zeros(size)
    b[0] = 1
    psi = np.linalg.solve(A, b)
    return float(psi @ s.mean(axis=1))
