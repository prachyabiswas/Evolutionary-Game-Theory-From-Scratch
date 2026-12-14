"""Random walks and coalescence times on graphs (Allen et al. 2017).

For Death-Birth updating under weak selection on a weighted graph, cooperation
in the donation game is favoured over defection exactly when

    b/c > (b/c)* = t2 / (t3 - t1),

where t_n is the expected coalescence time of the two ends of an n-step random
walk started from the stationary distribution. Coalescence times solve one
linear system, so the threshold is exact and cheap for any graph.
"""

from __future__ import annotations

from itertools import combinations

import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve


def _weights(W) -> np.ndarray:
    W = np.asarray(W, dtype=float)
    if W.ndim != 2 or W.shape[0] != W.shape[1]:
        raise ValueError("W must be a square matrix")
    if not np.allclose(W, W.T):
        raise ValueError("W must be symmetric (an undirected graph)")
    if np.any(np.diag(W) != 0):
        raise ValueError("W must have no self-loops")
    if np.any(W.sum(axis=1) <= 0):
        raise ValueError("every vertex needs at least one edge")
    return W


def step_matrix(W) -> np.ndarray:
    """One-step random-walk probabilities p_ij = w_ij / w_i."""
    W = _weights(W)
    return W / W.sum(axis=1, keepdims=True)


def stationary_weights(W) -> np.ndarray:
    """Stationary distribution of the walk, pi_i = w_i / sum_j w_j."""
    W = _weights(W)
    w = W.sum(axis=1)
    return w / w.sum()


def coalescence_times(W) -> np.ndarray:
    """Matrix tau of expected meeting times of two independent random walks.

    Solves tau_ij = 1 + (1/2) sum_k (p_ik tau_kj + p_jk tau_ik) for i != j,
    with tau_ii = 0 (Allen et al. 2017, Eq. 2), using tau_ij = tau_ji to halve
    the number of unknowns. Requires a connected graph.
    """
    P = step_matrix(W)
    N = P.shape[0]
    pairs = list(combinations(range(N), 2))
    index = {pair: m for m, pair in enumerate(pairs)}

    def idx(a, b):
        return index[(a, b) if a < b else (b, a)]

    A = lil_matrix((len(pairs), len(pairs)))
    rhs = np.ones(len(pairs))
    for m, (i, j) in enumerate(pairs):
        A[m, m] += 1.0
        for k in np.flatnonzero(P[i]):
            if k != j:
                A[m, idx(k, j)] -= 0.5 * P[i, k]
        for k in np.flatnonzero(P[j]):
            if k != i:
                A[m, idx(i, k)] -= 0.5 * P[j, k]
    sol = spsolve(A.tocsr(), rhs)
    if not np.all(np.isfinite(sol)):
        raise ValueError("no solution: is the graph connected?")
    tau = np.zeros((N, N))
    for m, (i, j) in enumerate(pairs):
        tau[i, j] = tau[j, i] = sol[m]
    return tau


def walk_coalescence_time(W, n: int, tau=None) -> float:
    """t_n = sum_ij pi_i (P^n)_ij tau_ij, the coalescence time of an n-step walk's two ends."""
    P = step_matrix(W)
    pi = stationary_weights(W)
    if tau is None:
        tau = coalescence_times(W)
    Pn = np.linalg.matrix_power(P, n)
    return float(np.sum(pi[:, None] * Pn * tau))


def critical_benefit_cost(W, tol: float = 1e-9) -> float:
    """Critical ratio (b/c)* = t2 / (t3 - t1) for Death-Birth updating.

    Returns +inf when t3 = t1 (neither cooperation nor spite is favoured, as
    on a star or any complete bipartite graph, where all walks of odd length
    are equivalent); a negative value means only spite can be favoured.
    """
    tau = coalescence_times(W)
    t1, t2, t3 = (walk_coalescence_time(W, n, tau) for n in (1, 2, 3))
    gap = t3 - t1
    if abs(gap) <= tol * max(1.0, t2):
        return float("inf")
    return t2 / gap


def simpson_degree(W) -> float:
    """kappa = 1 / sum_j p_ij^2 for a vertex-transitive graph (Allen et al., Appendix E)."""
    P = step_matrix(W)
    return float(1.0 / np.sum(P[0] ** 2))


def transitive_benefit_cost(N: int, kappa: float) -> float:
    """(b/c)* = (N - 2) / (N/kappa - 2) on a graph with transitive symmetry (their Eq. 45)."""
    return (N - 2) / (N / kappa - 2)


# ----------------------------------------------------------------------
# Small graph builders (unweighted adjacency matrices)
# ----------------------------------------------------------------------
def _from_edges(N: int, edges) -> np.ndarray:
    W = np.zeros((N, N))
    for a, b in edges:
        W[a, b] = W[b, a] = 1.0
    return W


def path_graph(N: int) -> np.ndarray:
    return _from_edges(N, [(i, i + 1) for i in range(N - 1)])


def cycle_graph(N: int) -> np.ndarray:
    return _from_edges(N, [(i, (i + 1) % N) for i in range(N)])


def complete_graph(N: int) -> np.ndarray:
    return _from_edges(N, combinations(range(N), 2))


def star_graph(leaves: int) -> np.ndarray:
    """Hub 0 joined to ``leaves`` leaves."""
    return _from_edges(leaves + 1, [(0, i) for i in range(1, leaves + 1)])


def double_star(leaves: int) -> np.ndarray:
    """Two stars whose hubs (0 and 1) are joined by an edge (Allen et al., Fig. 4b)."""
    edges = [(0, 1)]
    edges += [(0, 2 + i) for i in range(leaves)]
    edges += [(1, 2 + leaves + i) for i in range(leaves)]
    return _from_edges(2 + 2 * leaves, edges)


def stars_on_complete_hubs(m: int, leaves: int) -> np.ndarray:
    """m stars whose hubs form a complete graph (Allen et al., Fig. 4f)."""
    N = m * (1 + leaves)
    hubs = [s * (1 + leaves) for s in range(m)]
    edges = list(combinations(hubs, 2))
    for h in hubs:
        edges += [(h, h + 1 + i) for i in range(leaves)]
    return _from_edges(N, edges)
