"""Deterministic imitation on a lattice (Nowak & May 1992)."""

from __future__ import annotations

import numpy as np

MOORE = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def nowak_may(state, b: float, steps: int, self_interaction: bool = True) -> list[np.ndarray]:
    """Synchronous "copy the best of your neighbourhood" with (R, S, T, P) = (1, 0, b, 0).

    ``state`` is an L x L array of 1 (cooperate) and 0. Returns the list of states.
    """
    s = np.asarray(state, dtype=int)
    out = [s.copy()]
    for _ in range(steps):
        coop = sum(np.roll(s, d, axis=(0, 1)) for d in MOORE) + (s if self_interaction else 0)
        pay = np.where(s == 1, coop, b * coop)
        best_pay, best_s = pay.copy(), s.copy()
        for d in MOORE:
            p, q = np.roll(pay, d, axis=(0, 1)), np.roll(s, d, axis=(0, 1))
            better = p > best_pay
            best_pay, best_s = np.where(better, p, best_pay), np.where(better, q, best_s)
        s = best_s
        out.append(s.copy())
    return out
