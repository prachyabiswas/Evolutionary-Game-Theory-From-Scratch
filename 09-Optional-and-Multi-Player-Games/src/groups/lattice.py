"""Group games on a square lattice: every player takes part in five overlapping groups.

Strategies: 0 cooperator, 1 defector, 2 loner, 3 cooperator that punishes defectors,
4 defector that punishes cooperators (Szolnoki & Perc 2017).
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

NAMES = ("cooperator", "defector", "loner", "punishing cooperator", "punishing defector")


@njit(cache=True)
def _payoff(x, state, nbr, r, sigma, cost, fine):
    G = 5
    s, total = state[x], 0.0
    for g in range(G):
        centre = x if g == 0 else nbr[x, g - 1]
        count = np.zeros(5)
        count[state[centre]] += 1
        for q in range(4):
            count[state[nbr[centre, q]]] += 1
        if s == 2:
            total += sigma
            continue
        joined, givers = G - count[2], count[0] + count[3]
        total += r * givers / joined - (s == 0 or s == 3) if joined > 1 else sigma
        if s == 0 or s == 3:
            total -= fine * count[4] / (G - 1)
        else:
            total -= fine * count[3] / (G - 1)
        if s == 3:
            total -= cost * (count[1] + count[4]) / (G - 1)
        elif s == 4:
            total -= cost * (count[0] + count[3]) / (G - 1)
    return total


@njit(cache=True)
def _run(state, nbr, r, sigma, cost, fine, K, sweeps, seed):
    np.random.seed(seed)
    N = len(state)
    counts = np.zeros(5)
    for x in range(N):
        counts[state[x]] += 1
    path = np.empty((sweeps + 1, 5))
    path[0] = counts / N
    for t in range(1, sweeps + 1):
        for _ in range(N):
            x = np.random.randint(0, N)
            y = nbr[x, np.random.randint(0, 4)]
            if state[x] == state[y]:
                continue
            gap = _payoff(y, state, nbr, r, sigma, cost, fine) - _payoff(x, state, nbr, r, sigma, cost, fine)
            if np.random.random() < 1.0 / (1.0 + np.exp(-gap / K)):
                counts[state[x]] -= 1
                counts[state[y]] += 1
                state[x] = state[y]
        path[t] = counts / N
    return path


def neighbours(L: int) -> np.ndarray:
    i = np.arange(L * L)
    row, col = np.divmod(i, L)
    return np.stack([(row - 1) % L * L + col, (row + 1) % L * L + col, row * L + (col - 1) % L, row * L + (col + 1) % L],
                    axis=1).astype(np.int64)


def spatial_public_goods(L: int, start, r: float, sigma: float = 1.0, cost: float = 0.0, fine: float = 0.0, K: float = 0.5,
                         sweeps: int = 1000, seed: int = 0):
    """Monte Carlo simulation with the Fermi rule.

    ``start`` lists the strategies that are present initially (equal shares, random places) or gives the whole
    state as an array of length L * L. Returns (shares of the five strategies after every sweep, final state).
    """
    start = np.asarray(start, dtype=np.int64)
    state = start.copy() if len(start) == L * L else np.random.default_rng(seed).choice(start, L * L).astype(np.int64)
    path = _run(state, neighbours(L), float(r), float(sigma), float(cost), float(fine), float(K), int(sweeps), int(seed))
    return path, state
