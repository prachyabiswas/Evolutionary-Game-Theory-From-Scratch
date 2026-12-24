"""Weak selection on any graph with death-Birth updating.

Theory of Allen et al. (2017), extended to directed graphs and arbitrary donations
(McAvoy, Allen & Nowak 2020; Su, Allen & Plotkin 2022): a producer at l gives B[l, k]
to k and pays C[l] in total. P[i, j] is the probability that a vacancy at i is filled
from j in the absence of selection.
"""

from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, gmres


def _step(W):
    W = np.asarray(W, dtype=float)
    return W / W.sum(axis=1, keepdims=True)


def reproductive_values(P) -> np.ndarray:
    """Fixation probability of a neutral type starting at each node: pi = pi P, sum 1."""
    n = len(P)
    M = np.vstack([P.T - np.eye(n), np.ones(n)])
    return np.linalg.lstsq(M, np.r_[np.zeros(n), 1.0], rcond=None)[0]


def _solve_pairs(P, keep: float, source) -> np.ndarray:
    """Symmetric X with X_ij = source_ij + (keep/2) sum_k (p_ik X_kj + p_jk X_ik) for i != j and X_ii = 0."""
    n = len(P)
    off = ~np.eye(n, dtype=bool)
    if (P > 0).mean() < 0.1:
        P = csr_matrix(P)

    def apply(x):
        X = np.zeros((n, n))
        X[off] = x
        M = P @ X
        return (X - 0.5 * keep * (M + M.T))[off]      # X is symmetric, so X P^T = (P X)^T

    size = n * (n - 1)
    x, info = gmres(LinearOperator((size, size), matvec=apply), source[off], rtol=1e-11, atol=0, restart=40, maxiter=400)
    if info:
        raise RuntimeError("the pair equations did not converge")
    X = np.zeros((n, n))
    X[off] = x
    return X


def coalescence_times(P) -> np.ndarray:
    """tau_ij = 1 + (1/2) sum_k (p_ik tau_kj + p_jk tau_ik), tau_ii = 0; P may be directed."""
    P = np.asarray(P, dtype=float)
    return _solve_pairs(P, 1.0, np.ones(P.shape))


def selection_gradient(P, B, C) -> tuple[float, float]:
    """(benefit part, cost part) of the first-order effect of selection on producers.

    Producers are favoured under weak selection iff benefit part - cost part > 0.
    """
    P, B, C = np.asarray(P, dtype=float), np.asarray(B, dtype=float), np.asarray(C, dtype=float)
    pi, tau = reproductive_values(P), coalescence_times(P)
    help_to = -tau @ B                          # <s_j * help received by k> up to a constant, entry (j, k)
    pay_of = -tau * C[None, :]                  # <s_j * cost paid by k>
    weight_one = pi @ P                         # vacancy at i filled by j
    benefit = weight_one @ np.diag(help_to) - np.einsum("i,ij,ik,jk->", pi, P, P, help_to)
    cost = weight_one @ np.diag(pay_of) - np.einsum("i,ij,ik,jk->", pi, P, P, pay_of)
    return float(benefit), float(cost)


def critical_ratio(P, B, C) -> float:
    """Critical b/c when B and C are given for b = c = 1; negative or infinite if cooperation never pays."""
    benefit, cost = selection_gradient(P, B, C)
    return np.inf if abs(benefit) < 1e-10 * max(1.0, abs(cost)) else cost / benefit


# ----------------------------------------------------------------------
# Types of social goods on an undirected network (McAvoy, Allen & Nowak 2020)
# ----------------------------------------------------------------------
def social_good(W, kind: str):
    """(B, C) for b = c = 1: "pp" (b and c per neighbour), "ff" (b divided, c fixed), "pf" (b per neighbour, c fixed)."""
    W = (np.asarray(W) > 0).astype(float)
    k = W.sum(axis=1)
    if kind == "pp":
        return W, k
    if kind == "ff":
        return W / k[:, None], np.ones(len(W))
    if kind == "pf":
        return W, np.ones(len(W))
    raise ValueError(kind)


def payoffs_all_producers(W, kind: str, b: float, c: float) -> np.ndarray:
    B, C = social_good(W, kind)
    return b * B.sum(axis=0) - c * C


# ----------------------------------------------------------------------
# Directed networks (Su, Allen & Plotkin 2022)
# ----------------------------------------------------------------------
def direct_edges(W, share: float, rng) -> np.ndarray:
    """Make a random share of the edges of an undirected network one-way."""
    D = (np.asarray(W) > 0).astype(float)
    edges = [(i, j) for i in range(len(D)) for j in range(i + 1, len(D)) if D[i, j]]
    chosen = rng.permutation(len(edges))[: int(round(share * len(edges)))]
    for e in chosen:
        i, j = edges[e]
        if rng.random() < 0.5:
            i, j = j, i
        D[i, j] = 0
    return D


def directed_critical_ratio(D, dispersal: str = "downstream") -> float:
    """Donations flow along the edges of D (row gives to column, accumulated payoffs).

    "downstream": strategies are copied along the same direction (i copies from its donors);
    "upstream": against it. Returns nan if some node could never be reached.
    """
    D = np.asarray(D, dtype=float)
    W = D.T if dispersal == "downstream" else D
    if W.sum(axis=1).min() == 0:
        return np.nan
    P = _step(W)
    M = (np.eye(len(P)) + P > 0).astype(float)
    for _ in range(int(np.ceil(np.log2(len(P)))) + 1):
        M = ((M @ M) > 0).astype(float)
    if M.min() == 0:
        return np.nan
    return critical_ratio(P, D, D.sum(axis=1))


def one_way_limits(d: int) -> tuple[float, float]:
    """Critical b/c (downstream, upstream) on large random networks with d one-way edges into and out of each node.

    Neighbours along an edge share ancestry lam = 1 - sqrt(1 - 1/d), the solution of
    lam = 1/(2 d) + lam^2 / 2; two donors of the same player share none.
    """
    lam = 1 - np.sqrt(1 - 1 / d)
    return 1 / lam, 1 / (lam * (1 - 1 / d))


# ----------------------------------------------------------------------
# Mutation on vertex-transitive graphs (Allen et al. 2012)
# ----------------------------------------------------------------------
def identity_by_descent(W, u: float) -> np.ndarray:
    """q_ij = (1 - u)/2 sum_k (p_ik q_kj + p_jk q_ik) for i != j, q_ii = 1."""
    P = _step(W)
    q = _solve_pairs(P, 1 - u, 0.5 * (1 - u) * (P + P.T))    # the source is the contribution of q_ii = 1
    return q + np.eye(len(P))


def critical_ratio_from_identity(q: float, k: float, u: float) -> float:
    """Critical b/c for death-Birth updating with mutation, from the identity q of neighbours.

    (1 - q2) / (q - q3) with q2 = q / (1 - u) and q3 = [q2 - (1 - (1 - u) q) / k] / (1 - u).
    """
    q2 = q / (1 - u)
    q3 = (q2 - (1 - (1 - u) * q) / k) / (1 - u)
    return (1 - q2) / (q - q3)


def critical_ratio_with_mutation(W, u: float) -> float:
    q = identity_by_descent(W, u)
    W = np.asarray(W, dtype=float)
    j = int(np.nonzero(W[0])[0][0])
    return critical_ratio_from_identity(q[0, j], (W[0] > 0).sum(), u)


def tree_identity(k: int, u: float) -> float:
    """Identity of neighbours on the infinite k-regular tree: the limit of large random regular graphs."""
    s = 1 - u
    return (k - np.sqrt(k * k - 4 * (k - 1) * s * s)) / (2 * (k - 1) * s)


# ----------------------------------------------------------------------
# Two coupled layers (Su, McAvoy, Mori & Plotkin 2022)
# ----------------------------------------------------------------------
def _same_layer(P, pi, start):
    """Assortment beta_ij within a layer for a given initial configuration (their Eq. 3)."""
    n = len(P)
    I = np.eye(n)
    A = np.eye(n * n) - 0.5 * (np.kron(P, I) + np.kron(I, P))
    mean = pi @ start
    b = (n / 2 * (np.outer(start, start) - mean)).reshape(-1)
    for i in range(n):                              # the diagonal follows a single walk
        row = i * n + i
        A[row] = 0
        A[row, row] = 1
        for k in range(n):
            A[row, k * n + k] -= P[i, k]
        b[row] = n * (start[i] - mean)
    fix = np.zeros((1, n * n))
    fix[0, np.arange(n) * (n + 1)] = pi
    return np.linalg.lstsq(np.vstack([A, fix]), np.r_[b, 0], rcond=None)[0].reshape(n, n)


def _between_layers(P1, P2, pi1, pi2, start1, start2):
    n = len(P1)
    I = np.eye(n)
    A = np.eye(n * n) - (np.kron(P1, P2) + (n - 1) * (np.kron(P1, I) + np.kron(I, P2))) / (2 * n - 1)
    b = n**2 / (2 * n - 1) * (np.outer(start1, start2) - (pi1 @ start1) * (pi2 @ start2)).reshape(-1)
    fix = np.zeros((1, n * n))
    fix[0, np.arange(n) * (n + 1)] = pi1
    return np.linalg.lstsq(np.vstack([A, fix]), np.r_[b, 0], rcond=None)[0].reshape(n, n)


def two_layer_condition(W1, W2, start1, start2) -> dict[str, float]:
    """Coefficients of "cooperation in layer 1 is favoured iff b1 * x1 + b2 * x2 > c * (y1 + y2)".

    Donation games with averaged payoffs in both layers, success = sum of both payoffs, one
    death-Birth update per layer and time step, given initial cooperators (0/1 vectors).
    """
    P1, P2 = _step(W1), _step(W2)
    s1, s2 = np.asarray(start1, dtype=float), np.asarray(start2, dtype=float)
    pi1, pi2 = reproductive_values(P1), reproductive_values(P2)
    beta, gamma = _same_layer(P1, pi1, s1), _between_layers(P1, P2, pi1, pi2, s1, s2)

    def theta(m):
        return float(pi1 @ (np.linalg.matrix_power(P1, m) * beta).sum(axis=1))

    def phi(m, k):
        return float(pi1 @ ((np.linalg.matrix_power(P1, m) @ np.linalg.matrix_power(P2, k)) * gamma).sum(axis=1))

    return {"x1": theta(1) - theta(3), "x2": phi(0, 1) - phi(2, 1), "y1": theta(0) - theta(2), "y2": phi(0, 0) - phi(2, 0)}


def critical_ratio_with_second_layer(W1, W2, start1, start2, b2: float, c: float = 1.0) -> float:
    """Critical b1/c in layer 1 when layer 2 has benefit b2 (assumes that b1 helps, x1 > 0)."""
    q = two_layer_condition(W1, W2, start1, start2)
    return (c * (q["y1"] + q["y2"]) - b2 * q["x2"]) / (q["x1"] * c)
