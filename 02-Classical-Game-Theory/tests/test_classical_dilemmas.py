"""Tests for welfare, repeated games, bounded rationality and public goods."""

import numpy as np
import pytest

from classical.bimatrix import EXAMPLES as BIMATRIX
from classical.bimatrix import BimatrixGame
from classical.bounded import level_k_guess, logit_path, undominated_bound
from classical.publicgoods import (
    feasibility_threshold,
    is_social_dilemma,
    most_cooperative_split,
    payoffs,
)
from classical.repeated import (
    best_memory_one_deviation,
    discounted_payoffs,
    grim_threshold,
    tft_threshold,
    wsls_threshold,
)
from classical.symmetric import efficiency_loss, risk_dominant, social_optimum, symmetric_equilibria, welfare
from foundations.games import EXAMPLES, Game2x2

ALLD = (0, 0, 0, 0)
TFT, GRIM, WSLS = (1, 0, 1, 0), (1, 0, 0, 0), (1, 0, 0, 1)


# ----------------------------------------------------------------------
# Welfare
# ----------------------------------------------------------------------
def test_social_optimum_matches_a_grid_search():
    rng = np.random.default_rng(0)
    grid = np.linspace(0, 1, 20001)
    for _ in range(200):
        R, P = 1.0, 0.0
        game = Game2x2(R, rng.uniform(-1.5, 1.5), rng.uniform(-0.5, 2.5), P)
        x, value = social_optimum(game)
        assert value == pytest.approx(float(welfare(game, grid).max()), abs=1e-6)
        assert float(welfare(game, x)) == pytest.approx(value)


def test_mutual_cooperation_is_optimal_iff_two_r_at_least_s_plus_t():
    assert social_optimum(Game2x2(1, -0.3, 1.4, 0))[0] == 1.0
    assert social_optimum(Game2x2(1, -0.3, 2.31, 0))[0] < 1.0     # S + T = 2.01 > 2R
    x, value = social_optimum(Game2x2(1, 0.8, 1.6, 0))            # the worked example of Chapter 04
    assert x == pytest.approx(6 / 7) and value == pytest.approx(36 / 35)


def test_efficiency_loss_of_the_four_classes():
    assert efficiency_loss(EXAMPLES["prisoners_dilemma"]) == pytest.approx(1.0)
    assert efficiency_loss(EXAMPLES["stag_hunt"]) == pytest.approx(1.0)      # all-D is the worst stable state
    assert efficiency_loss(EXAMPLES["harmony"]) == pytest.approx(0.0)
    chicken = EXAMPLES["chicken"]
    x = chicken.interior_equilibrium()
    assert efficiency_loss(chicken) == pytest.approx(1 - float(welfare(chicken, x)))
    assert efficiency_loss(chicken) == pytest.approx(0.4)


def test_chicken_efficiency_formula():
    # W(x*) - P = (R - P) Dr' (1 + Dg') / (Dr' - Dg'): derived in Chapter 04
    rng = np.random.default_rng(1)
    for _ in range(100):
        dg, dr = rng.uniform(0.05, 0.95), -rng.uniform(0.05, 0.95)
        game = Game2x2(1.0, -dr, 1.0 + dg, 0.0)
        x = game.interior_equilibrium()
        assert float(welfare(game, x)) == pytest.approx(dr * (1 + dg) / (dr - dg))


def test_risk_dominance_and_basin():
    hunt = Game2x2(R=4, S=0, T=3, P=2)
    assert risk_dominant(hunt) == "D"
    assert hunt.interior_equilibrium() > 0.5     # so the basin of C is the smaller one
    assert risk_dominant(Game2x2(R=4, S=1, T=2, P=2)) == "C"


def test_symmetric_equilibria():
    assert symmetric_equilibria(EXAMPLES["prisoners_dilemma"]) == [0.0]
    assert symmetric_equilibria(EXAMPLES["harmony"]) == [1.0]
    assert len(symmetric_equilibria(EXAMPLES["stag_hunt"])) == 3
    assert symmetric_equilibria(EXAMPLES["chicken"]) == [pytest.approx(3 / 7)]


# ----------------------------------------------------------------------
# Repeated games
# ----------------------------------------------------------------------
def test_discounted_payoffs_match_direct_summation():
    rng = np.random.default_rng(2)
    game = Game2x2(3, 0, 5, 1)
    for _ in range(10):
        p, q, delta = rng.uniform(size=4), rng.uniform(size=4), 0.9
        qs = q[[0, 2, 1, 3]]
        M = np.stack([p * qs, p * (1 - qs), (1 - p) * qs, (1 - p) * (1 - qs)], axis=1)
        v, total1, total2 = np.array([1.0, 0, 0, 0]), 0.0, 0.0
        for t in range(600):
            total1 += (1 - delta) * delta**t * (v @ np.array([3, 0, 5, 1]))
            total2 += (1 - delta) * delta**t * (v @ np.array([3, 5, 0, 1]))
            v = v @ M
        assert discounted_payoffs(p, q, game, delta) == (pytest.approx(total1), pytest.approx(total2))


@pytest.mark.parametrize("game", [Game2x2(3, 0, 5, 1), Game2x2(1, -0.3, 1.4, 0), Game2x2(2, -1, 3, 0),
                                  Game2x2(1, -0.1, 1.5, 0)])
@pytest.mark.parametrize("name", ["grim", "tft", "wsls"])
def test_critical_discount_factors(game, name):
    strategy = {"grim": GRIM, "tft": TFT, "wsls": WSLS}[name]
    delta_c = {"grim": grim_threshold, "tft": tft_threshold, "wsls": wsls_threshold}[name](game)
    if delta_c + 0.01 < 1:  # above the threshold no strategy beats mutual cooperation
        assert best_memory_one_deviation(strategy, game, delta_c + 0.01) <= game.R + 1e-9
    below = min(delta_c - 0.01, 0.99)
    assert best_memory_one_deviation(strategy, game, below) > game.R + 1e-9


def test_threshold_ordering():
    rng = np.random.default_rng(3)
    for _ in range(200):
        game = Game2x2(1.0, -rng.uniform(0.01, 2), 1 + rng.uniform(0.01, 2), 0.0)
        assert grim_threshold(game) <= tft_threshold(game) + 1e-12
        assert tft_threshold(game) <= wsls_threshold(game) + 1e-12


# ----------------------------------------------------------------------
# Bounded rationality
# ----------------------------------------------------------------------
def test_level_k_and_elimination_converge_to_zero():
    assert level_k_guess(2 / 3, 1) == pytest.approx(33.3333, abs=1e-3)
    assert level_k_guess(2 / 3, 2) == pytest.approx(22.2222, abs=1e-3)
    assert undominated_bound(2 / 3, 20) < 0.04


def test_logit_path_runs_from_uniform_play_to_nash():
    game = BimatrixGame([[9, 0], [0, 1]], [[0, 1], [1, 0]])       # asymmetric Matching Pennies
    X, Y = logit_path(game, np.linspace(0, 60, 400))
    assert np.allclose(X[0], 0.5) and np.allclose(Y[0], 0.5)
    assert np.allclose(X[-1], [0.5, 0.5], atol=0.03)
    assert np.allclose(Y[-1], [0.1, 0.9], atol=0.03)
    assert X[:, 0].max() > 0.7                                    # the "own-payoff effect" on the way


def test_logit_equilibrium_of_the_prisoners_dilemma_keeps_some_cooperation():
    X, _ = logit_path(BIMATRIX["prisoners_dilemma"], [0.0, 0.5, 1.0, 5.0])
    assert X[0, 0] == pytest.approx(0.5)
    assert np.all(np.diff(X[:, 0]) < 0) and X[-1, 0] < 0.01


# ----------------------------------------------------------------------
# Public goods among unequals (Hauser et al. 2019)
# ----------------------------------------------------------------------
def test_public_goods_payoffs_and_dilemma():
    e, r = [1, 1, 1], [2, 2, 2]
    assert np.allclose(payoffs([1, 1, 1], e, r), 2)
    assert np.allclose(payoffs([0, 1, 1], e, r), [7 / 3, 4 / 3, 4 / 3])
    assert is_social_dilemma(e, r)
    assert not is_social_dilemma(e, [3.5, 2, 2])


def test_feasibility_threshold_for_equal_players():
    n, r = 4, 1.6
    assert feasibility_threshold(np.ones(n), np.full(n, r)) == pytest.approx((n - r) / (r * (n - 1)))


def test_feasibility_threshold_with_unequal_productivities():
    # equal endowments: delta >= (n - r_min) / (sum r - r_min), Eq. 3 of the paper
    r = np.array([2.5, 2.0, 1.4])
    assert feasibility_threshold(np.ones(3), r) == pytest.approx((3 - 1.4) / (r.sum() - 1.4))


def test_most_cooperative_split():
    ratio, best = most_cooperative_split(1.9, 1.3)
    assert ratio == pytest.approx(np.sqrt(1.3 * 0.7 / (1.9 * 0.1)))
    assert ratio > 1                                              # the more productive player holds more
    assert feasibility_threshold([ratio, 1], [1.9, 1.3]) == pytest.approx(best)
    for other in (0.5, 1.0, ratio * 1.1, ratio * 0.9):
        assert feasibility_threshold([other, 1], [1.9, 1.3]) > best
    assert most_cooperative_split(1.6, 1.6)[0] == pytest.approx(1.0)
