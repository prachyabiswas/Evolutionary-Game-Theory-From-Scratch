"""Individual-based simulation of the Fermi process with any number of strategies."""

from __future__ import annotations

import numpy as np

try:
    from numba import njit
except ImportError:                      # the code also runs, more slowly, without numba
    def njit(*args, **kwargs):
        if args and callable(args[0]):
            return args[0]
        return lambda f: f


@njit(cache=True)
def _run(A, counts, beta, u, steps, record, seed):
    np.random.seed(seed)
    n = len(counts)
    N = counts.sum()
    counts = counts.copy()
    total = np.zeros(n)
    rows = steps // record + 1 if record > 0 else 1
    path = np.zeros((rows, n))
    path[0] = counts / N
    for s in range(1, steps + 1):
        # focal player
        r = np.random.randint(0, N)
        i = 0
        while r >= counts[i]:
            r -= counts[i]
            i += 1
        if np.random.random() < u:
            j = np.random.randint(0, n - 1)
            if j >= i:
                j += 1
            counts[i] -= 1
            counts[j] += 1
        else:
            counts[i] -= 1
            r = np.random.randint(0, N - 1)          # model: any other player
            j = 0
            while r >= counts[j]:
                r -= counts[j]
                j += 1
            counts[i] += 1
            if j != i:
                pi, pj = -A[i, i], -A[j, j]
                for k in range(n):
                    pi += A[i, k] * counts[k]
                    pj += A[j, k] * counts[k]
                if np.random.random() < 1 / (1 + np.exp(-beta * (pj - pi) / (N - 1))):
                    counts[i] -= 1
                    counts[j] += 1
        for k in range(n):
            total[k] += counts[k]
        if record > 0 and s % record == 0:
            path[s // record] = counts / N
    return total / (steps * N), path, counts


def simulate(A, counts, beta: float, u: float = 0.0, steps: int = 100000, record: int = 0, seed: int = 0):
    """Run the process; returns (time-averaged shares, recorded path, final counts).

    ``record`` = number of steps between two recorded states (0: only the start).
    """
    return _run(np.asarray(A, dtype=float), np.asarray(counts, dtype=np.int64), float(beta), float(u),
                int(steps), int(record), int(seed))
