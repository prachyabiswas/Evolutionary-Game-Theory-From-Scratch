"""Finite populations whose members follow a revision protocol."""

from __future__ import annotations

import numpy as np


def simulate(protocol, A, counts0, t_end: float, dt: float = 0.02, seed: int = 0, exact_payoffs: bool = False):
    """Simulate a well-mixed population; returns (t, shares).

    In every interval dt each player of type i switches to j with probability
    dt * rho[i, j]; dt must be small enough for these probabilities to stay below 1.
    ``exact_payoffs=True`` removes self-interaction from the payoffs.
    """
    A = np.asarray(A, dtype=float)
    n = np.asarray(counts0, dtype=int).copy()
    N, k = n.sum(), len(n)
    rng = np.random.default_rng(seed)
    steps = int(round(t_end / dt))
    out = np.empty((steps + 1, k))
    out[0] = n / N
    for s in range(1, steps + 1):
        x = n / N
        f = (A @ n - np.diag(A)) / (N - 1) if exact_payoffs else A @ x
        P = dt * np.array(protocol(f, x), dtype=float)
        np.fill_diagonal(P, 0)
        stay = 1 - P.sum(axis=1)
        if stay.min() < 0:
            raise ValueError("dt is too large for this protocol")
        P[np.arange(k), np.arange(k)] = stay
        n = sum(rng.multinomial(n[i], P[i]) for i in range(k))
        out[s] = n / N
    return np.arange(steps + 1) * dt, out
