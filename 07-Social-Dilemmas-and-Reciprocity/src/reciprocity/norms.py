"""Indirect reciprocity with public binary reputations (good = 1, bad = 0).

A social norm d[i, j, X] assigns a new reputation to a donor of reputation i who did X
(1 = help, 0 = refuse) to a recipient of reputation j. An action rule p[i, j] says
whether to help. Following Ohtsuki & Iwasa (2004).
"""

from __future__ import annotations

from itertools import product

import numpy as np


def _good(norm, i, j, intended, execution, assessment):
    """Probability that the donor is seen as good after an intended action."""
    def label(x):
        return 1 - assessment if x else assessment
    if intended:
        return (1 - execution) * label(norm[i, j, 1]) + execution * label(norm[i, j, 0])
    return label(norm[i, j, 0])


def reputation_level(norm, rule, execution: float, assessment: float) -> float:
    """Stationary share of good players in a population that follows one rule."""
    h = 0.5
    for _ in range(20000):
        x = (1 - h, h)
        new = sum(x[i] * x[j] * _good(norm, i, j, rule[i, j], execution, assessment)
                  for i in (0, 1) for j in (0, 1))
        if abs(new - h) < 1e-13:
            break
        h = 0.5 * h + 0.5 * new
    return h


def analyse(norm, rule, b: float, c: float, w: float, execution: float = 0.01, assessment: float = 0.01):
    """(is_ess, cooperation rate, share of good players) of an action rule under a norm.

    Players are donors or recipients with equal probability and play another round with
    probability w. The rule is an ESS if a one-time deviation is strictly worse in all
    four situations; errors make sure that all of them occur.
    """
    norm, rule = np.asarray(norm), np.asarray(rule)
    h = reputation_level(norm, rule, execution, assessment)
    x = (1 - h, h)
    act = 1 - execution
    # value of each reputation when everybody, including the focal player, follows the rule
    A, rhs = np.eye(2), np.zeros(2)
    for i in (0, 1):
        A[i, i] -= 0.5 * w
        rhs[i] += 0.5 * b * act * sum(x[k] * rule[k, i] for k in (0, 1))
        for j in (0, 1):
            g = _good(norm, i, j, rule[i, j], execution, assessment)
            rhs[i] -= 0.5 * x[j] * c * act * rule[i, j]
            A[i, 1] -= 0.5 * x[j] * w * g
            A[i, 0] -= 0.5 * x[j] * w * (1 - g)
    bad, good = np.linalg.solve(A, rhs)
    ess = True
    for i, j in product((0, 1), repeat=2):
        gain = -c * act + w * (good - bad) * (_good(norm, i, j, 1, execution, assessment)
                                             - _good(norm, i, j, 0, execution, assessment))
        ess &= gain > 1e-12 if rule[i, j] else gain < -1e-12
    cooperation = act * sum(x[i] * x[j] * rule[i, j] for i in (0, 1) for j in (0, 1))
    return bool(ess), float(cooperation), h


def search(b: float = 2.0, c: float = 1.0, w: float = 0.99, execution: float = 0.01, assessment: float = 0.01,
           threshold: float = 0.9):
    """All pairs (norm, rule) that are ESS with a cooperation rate above ``threshold``.

    Each pair has a mirror image in which "good" and "bad" exchange names; only the
    version in which good players are the majority is returned.
    """
    found = []
    for bits in product((0, 1), repeat=8):
        norm = np.array(bits).reshape(2, 2, 2)
        for r in product((0, 1), repeat=4):
            rule = np.array(r).reshape(2, 2)
            if rule.sum() == 0:
                continue
            ess, coop, h = analyse(norm, rule, b, c, w, execution, assessment)
            if ess and coop > threshold and h > 0.5:
                found.append((norm, rule, coop, h))
    return found


def critical_ratio(norm, rule, w: float, execution: float = 0.01, assessment: float = 0.01) -> float:
    """Smallest b/c at which the rule is an ESS under the norm (nan if it never is)."""
    low, high = 1.0, 1e4
    if not analyse(norm, rule, high, 1.0, w, execution, assessment)[0]:
        return float("nan")
    for _ in range(60):
        mid = (low * high) ** 0.5
        if analyse(norm, rule, mid, 1.0, w, execution, assessment)[0]:
            high = mid
        else:
            low = mid
    return high


def discriminator_critical_ratio(q: float) -> float:
    """Discriminators who know a reputation with probability q resist defectors if b/c > 1/q."""
    return 1 / q
