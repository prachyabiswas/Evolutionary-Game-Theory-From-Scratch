"""Repeated group games: control by a single player and unequal players."""

from __future__ import annotations

from itertools import product

import numpy as np


# ----------------------------------------------------------------------
# Zero-determinant strategies in groups (Hilbe, Wu, Traulsen & Nowak 2014)
# ----------------------------------------------------------------------
def group_zd(game, l: float, s: float, phi: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Memory-one strategy that enforces (payoff of the others) = s * (own payoff) + (1 - s) * l.

    ``game`` = (a, b) as in ``gain``. Returns (p_C, p_D): probability to cooperate after own C or D when
    j co-players cooperated. ``phi`` defaults to the largest feasible value.
    """
    a, b = (np.asarray(v, dtype=float) for v in game)
    n = len(a)
    j = np.arange(n)
    others_c = np.array([(k * a[k] + (n - 1 - k) * (b[k + 1] if k + 1 < n else 0.0)) / (n - 1) for k in j])
    others_d = np.array([(k * (a[k - 1] if k else 0.0) + (n - 1 - k) * b[k]) / (n - 1) for k in j])
    shift_c = (1 - s) * (l - a) + (a - others_c)
    shift_d = (1 - s) * (l - b) + (b - others_d)
    if phi is None:
        limits = [np.inf]
        limits += [-1 / v for v in shift_c if v < -1e-12] + [1 / v for v in shift_d if v > 1e-12]
        phi = min(limits)
    pc, pd = 1 + phi * shift_c, phi * shift_d
    if min(pc.min(), pd.min()) < -1e-9 or max(pc.max(), pd.max()) > 1 + 1e-9:
        raise ValueError("this payoff relation cannot be enforced")
    return np.clip(pc, 0, 1), np.clip(pd, 0, 1)


def proportional_tit_for_tat(n: int) -> tuple[np.ndarray, np.ndarray]:
    share = np.arange(n) / (n - 1)
    return share, share


def long_run_payoffs(game, players, error: float = 0.0) -> np.ndarray:
    """Average payoffs of an infinitely repeated game between memory-one players (p_C, p_D)."""
    a, b = game
    n = len(players)
    states = np.array(list(product((1, 0), repeat=n)))
    P = np.ones((len(states), len(states)))
    pay = np.zeros((len(states), n))
    for i, state in enumerate(states):
        k = state.sum() - state
        prob = np.array([players[m][0][k[m]] if state[m] else players[m][1][k[m]] for m in range(n)])
        prob = (1 - error) * prob + error * (1 - prob)
        P[i] = np.prod(np.where(states == 1, prob, 1 - prob), axis=1)
        pay[i] = [a[k[m]] if state[m] else b[k[m]] for m in range(n)]
    M = np.vstack([P.T - np.eye(len(states)), np.ones(len(states))])
    v = np.linalg.lstsq(M, np.r_[np.zeros(len(states)), 1.0], rcond=None)[0]
    return v @ pay


# ----------------------------------------------------------------------
# Unequal players (Hauser, Hilbe, Chatterjee & Nowak 2019)
# ----------------------------------------------------------------------
def full_cooperation_possible(endowment, productivity, discount: float) -> bool:
    """Can full contribution be an equilibrium of the repeated linear public goods game?

    Player i has the endowment e_i and the productivity r_i; the pool sum_i r_i x_i is shared equally.
    The worst threat is that everybody stops contributing.
    """
    e, r = np.asarray(endowment, dtype=float), np.asarray(productivity, dtype=float)
    n = len(e)
    full = r @ e / n                                    # payoff from the pool when all contribute everything
    deviate = full - r * e / n + e                      # keep the endowment for one round
    return bool(np.all(full >= (1 - discount) * deviate + discount * e - 1e-12))


def critical_discount(endowment, productivity) -> float:
    """Smallest continuation probability with an equilibrium of full contribution (inf if none)."""
    e, r = np.asarray(endowment, dtype=float), np.asarray(productivity, dtype=float)
    n = len(e)
    full = r @ e / n
    deviate = full - r * e / n + e
    if np.any(full < e - 1e-12):
        return np.inf
    gain_now, loss_later = deviate - full, deviate - e
    d = np.where(gain_now <= 0, 0.0, gain_now / np.where(loss_later > 0, loss_later, np.inf))
    return float(d.max())
