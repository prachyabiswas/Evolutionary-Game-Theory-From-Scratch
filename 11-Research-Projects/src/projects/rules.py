"""Project A: does the update rule matter? Three rules on a lattice and in a mixed population.

Every player earns the average payoff from four co-players and uses the same noise K:

- imitation   compare with a random neighbour and copy with the Fermi probability
- aspiration  leave the present strategy more easily, the further the payoff is below a fixed level
- learning    choose by softmax between the payoffs both strategies would have now

``fixed=True`` keeps the four neighbours of a square lattice, ``fixed=False`` draws new co-players
each time. The difference between the two is the effect of structure.
"""

from __future__ import annotations

import numpy as np

try:
    from numba import njit
except ImportError:                      # the code also runs, more slowly, without numba
    def njit(*args, **kwargs):
        if args and callable(args[0]):
            return args[0]
        return lambda f: f

RULES = ("imitation", "aspiration", "learning")


def matrix(dg: float, dr: float) -> np.ndarray:
    """Payoffs with R = 1, P = 0 and dilemma strengths Dg' = dg, Dr' = dr."""
    return np.array([[1.0, -dr], [1.0 + dg, 0.0]])


@njit(cache=True)
def _cooperators(x, state, L, fixed):
    """Cooperators (state 0) among the four co-players of x."""
    N = L * L
    if fixed:
        r, c = x // L, x % L
        return ((state[((r + 1) % L) * L + c] == 0) + (state[((r - 1) % L) * L + c] == 0)
                + (state[r * L + (c + 1) % L] == 0) + (state[r * L + (c - 1) % L] == 0))
    k = 0
    for _ in range(4):
        k += state[np.random.randint(N)] == 0
    return k


@njit(cache=True)
def _run(A, L, rule, K, level, sweeps, keep, fixed, start, seed):
    np.random.seed(seed)
    N = L * L
    state = np.zeros(N, np.int64)
    coop = 0
    for x in range(N):
        state[x] = 0 if np.random.random() < start else 1
        coop += state[x] == 0
    total = 0.0
    for t in range(sweeps):
        for _ in range(N):
            x = np.random.randint(N)
            s = state[x]
            k = _cooperators(x, state, L, fixed) / 4.0
            new = s
            if rule == 0:
                if fixed:
                    r, c, d = x // L, x % L, np.random.randint(4)
                    if d == 0:
                        y = ((r + 1) % L) * L + c
                    elif d == 1:
                        y = ((r - 1) % L) * L + c
                    elif d == 2:
                        y = r * L + (c + 1) % L
                    else:
                        y = r * L + (c - 1) % L
                else:
                    y = np.random.randint(N)
                other = state[y]
                if other != s:
                    m = _cooperators(y, state, L, fixed) / 4.0
                    mine = A[s, 0] * k + A[s, 1] * (1 - k)
                    theirs = A[other, 0] * m + A[other, 1] * (1 - m)
                    if np.random.random() < 1 / (1 + np.exp(-(theirs - mine) / K)):
                        new = other
            elif rule == 1:
                mine = A[s, 0] * k + A[s, 1] * (1 - k)
                if np.random.random() < 1 / (1 + np.exp(-(level - mine) / K)):
                    new = 1 - s
            else:
                gain = (A[0, 0] - A[1, 0]) * k + (A[0, 1] - A[1, 1]) * (1 - k)
                new = 0 if np.random.random() < 1 / (1 + np.exp(-gain / K)) else 1
            if new != s:
                state[x] = new
                coop += 1 if new == 0 else -1
        if t >= sweeps - keep:
            total += coop / N
        if rule == 0 and (coop == 0 or coop == N):
            return coop / N
    return total / keep


def cooperation(rule: str, dg: float, dr: float, fixed: bool = True, K: float = 0.1, level: float = 0.5,
                L: int = 50, sweeps: int = 2000, keep: int = 500, start: float = 0.5, seed: int = 0) -> float:
    """Average share of cooperators over the last ``keep`` sweeps."""
    return float(_run(matrix(dg, dr), L, RULES.index(rule), K, level, sweeps, keep, fixed, start, seed))


def plane(rule: str, grid, fixed: bool = True, **kwargs) -> np.ndarray:
    """Cooperation for all pairs (Dr' by rows, Dg' by columns) of a grid of dilemma strengths."""
    return np.array([[cooperation(rule, g, r, fixed, seed=int(1000 * i + j), **kwargs) for j, g in enumerate(grid)]
                     for i, r in enumerate(grid)])


def weak_selection(rule: str, dg: float, dr: float, K: float) -> float:
    """Share of cooperators to first order in 1/K for the two self-referential rules, on any graph.

    Without payoffs both rules choose at random, so neighbours are independent and half of them cooperate.
    """
    return 0.5 - (dg + dr) / (16 * K if rule == "aspiration" else 8 * K)


def exact_shares(rule: str, neighbours, dg: float, dr: float, K: float, level: float = 0.5) -> np.ndarray:
    """Exact long-run probability of cooperation for every node of a small graph (all 2^N states).

    ``neighbours`` is an adjacency matrix; payoffs are averages over neighbours. For the two self-referential rules.
    """
    W = np.asarray(neighbours, dtype=float)
    W = W / W.sum(axis=1, keepdims=True)
    N, A = len(W), matrix(dg, dr)
    states = (np.arange(2**N)[:, None] >> np.arange(N)) & 1                 # 1 = cooperator
    k = states @ W.T                                                      # share of cooperating neighbours
    both = np.stack([A[0, 0] * k + A[0, 1] * (1 - k), A[1, 0] * k + A[1, 1] * (1 - k)])
    if rule == "aspiration":
        switch = 1 / (1 + np.exp(-(level - np.where(states == 1, both[0], both[1])) / K))
    else:
        chosen = 1 / (1 + np.exp(-(both[0] - both[1]) / K))
        switch = np.where(states == 1, 1 - chosen, chosen)
    P = np.zeros((2**N, 2**N))
    for i in range(N):
        P[np.arange(2**N), np.arange(2**N) ^ (1 << i)] = switch[:, i] / N
    np.fill_diagonal(P, 1 - P.sum(axis=1))
    M = np.vstack([P.T - np.eye(2**N), np.ones(2**N)])
    stationary = np.linalg.lstsq(M, np.append(np.zeros(2**N), 1.0), rcond=None)[0]
    return stationary @ states


def ising_share(d: float, K: float) -> float:
    """Exact share of the majority for softmax learning on an infinite square lattice, Dg' = -d, Dr' = d.

    The rule is then the heat-bath dynamics of the Ising model with coupling d / (8 K) (Yang 1952).
    """
    s = np.sinh(d / (4 * K))
    return 0.5 if s <= 1 else float(0.5 * (1 + (1 - s**-4) ** 0.125))


def mixed_state(rule: str, dg: float, dr: float, K: float = 0.1, level: float = 0.5, start: float = 0.5,
                t_end: float = 400.0, dt: float = 0.05) -> float:
    """The same three rules in an infinite population with four random co-players per payoff."""
    A = matrix(dg, dr)
    k = np.arange(5)
    binomial = np.array([1, 4, 6, 4, 1])

    def logistic(v):
        return 1 / (1 + np.exp(-np.clip(v, -700, 700)))

    pay = np.array([A[s, 0] * k / 4 + A[s, 1] * (1 - k / 4) for s in (0, 1)])
    x = start
    for _ in range(int(t_end / dt)):
        w = binomial * x**k * (1 - x) ** (4 - k)
        if rule == "imitation":
            gap = (pay[0][:, None] - pay[1][None]) / K
            dx = x * (1 - x) * (w[:, None] * w[None] * (logistic(gap) - logistic(-gap))).sum()
        elif rule == "aspiration":
            leave = logistic((level - pay) / K)
            dx = (1 - x) * (w @ leave[1]) - x * (w @ leave[0])
        else:
            dx = w @ logistic((pay[0] - pay[1]) / K) - x
        x = float(np.clip(x + dt * dx, 0, 1))
        if abs(dx) < 1e-10:
            break
    return x
