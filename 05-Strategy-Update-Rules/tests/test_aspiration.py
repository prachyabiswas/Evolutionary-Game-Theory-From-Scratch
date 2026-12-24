"""Tests for aspiration dynamics and its comparison with imitation (paper 39)."""

import numpy as np
import pytest

from foundations.games import EXAMPLES
from updating import protocols as pr
from updating.aspiration import (
    aspiration_score,
    bush_mosteller,
    critical_multiplier_aspiration,
    critical_multiplier_imitation,
    drift,
    expected_payoffs,
    finite_stationary,
    imitation_score,
    stationary_share,
    threshold_public_goods,
)


def two_player(game):
    """Payoffs a = (a_0, a_1) = (S, R) and b = (P, T)."""
    return np.array([game.S, game.R]), np.array([game.P, game.T])


def test_mean_field_matches_the_general_protocol():
    game = EXAMPLES["prisoners_dilemma"]
    a, b = two_player(game)
    F = pr.mean_dynamics(pr.aspiration(0.7, 1.5), game.matrix())
    for x in (0.1, 0.5, 0.8):
        assert drift(a, b, 0.7, 1.5)(x) == pytest.approx(F(np.array([x, 1 - x]))[0])


def test_weak_selection_shift_is_payoff_difference_at_one_half():
    rng = np.random.default_rng(0)
    for d in (2, 3, 5):
        a, b, omega = rng.normal(size=d), rng.normal(size=d), 1e-3
        pa, pb = expected_payoffs(a, b, 0.5)
        for level in (-1.0, 0.0, 2.0):
            x, = stationary_share(a, b, level, omega)
            assert (x - 0.5) == pytest.approx(omega * (pa - pb) / 8, rel=1e-2)       # independent of the level
        assert pa - pb == pytest.approx(aspiration_score(a, b) / 2 ** (d - 1))


def test_exact_finite_population_agrees_with_the_criterion():
    rng = np.random.default_rng(1)
    for _ in range(20):
        a, b = rng.normal(size=4), rng.normal(size=4)
        psi = finite_stationary(a, b, 30, level=0.3, omega=1e-3)
        mean = np.arange(31) @ psi / 30
        assert np.sign(mean - 0.5) == np.sign(aspiration_score(a, b))


def test_both_rules_agree_for_pairs_but_not_for_groups():
    for game in EXAMPLES.values():
        a, b = two_player(game)
        assert aspiration_score(a, b) == pytest.approx(imitation_score(a, b))
    a, b = np.array([2.0, 0.0, 0.0]), np.array([0.0, 1.2, 0.3])
    assert imitation_score(a, b) > 0 > aspiration_score(a, b)


def test_imitation_score_is_the_average_over_all_states():
    a, b = np.array([2.0, 0.0, 0.0]), np.array([0.0, 1.2, 0.3])
    x = (np.arange(20000) + 0.5) / 20000
    pa, pb = expected_payoffs(a, b, x)
    assert np.mean(pa - pb) == pytest.approx(imitation_score(a, b) / 3, abs=1e-6)


def test_threshold_public_goods_critical_multipliers():
    d = 10
    for m in range(1, d):
        for critical, score in [(critical_multiplier_imitation(d, m), imitation_score),
                                (critical_multiplier_aspiration(d, m), aspiration_score)]:
            assert score(*threshold_public_goods(d, m, critical + 1e-6)) > 0
            assert score(*threshold_public_goods(d, m, critical - 1e-6)) < 0
    # high thresholds favour cooperation more easily under aspiration, low thresholds under imitation
    assert critical_multiplier_aspiration(10, 7) < critical_multiplier_imitation(10, 7)
    assert critical_multiplier_aspiration(10, 2) > critical_multiplier_imitation(10, 2)


def test_two_aspiring_learners_lock_into_cooperation():
    # Prisoner's Dilemma (R, S, T, P) = (3, 0, 4, 1) with aspiration 2 between P and R
    p = bush_mosteller((3, 0, 4, 1), level=2.0, rate=0.5, rounds=400, runs=2000, seed=2)
    assert (p.min(axis=1) > 0.99).mean() > 0.9
    # a low aspiration is satisfied by mutual defection as well
    p = bush_mosteller((3, 0, 4, 1), level=0.5, rate=0.5, rounds=400, runs=2000, seed=2)
    assert (p.max(axis=1) < 0.01).mean() > 0.3
