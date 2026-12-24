"""Tests for the five rules as affine maps and for the social efficiency deficit."""

import numpy as np
import pytest

from finite.fixation import fixation_pair
from foundations.games import Game2x2
from reciprocity.deficit import deficit, evolutionary_payoff, mean_payoff, public_goods_deficit, social_optimum
from reciprocity.scaling import (
    CRITICAL_RATIO,
    affine_map,
    classify,
    critical_continuation,
    direct_reciprocity,
    game_from_strengths,
    group_selection,
    group_selection_fixation,
    indirect_reciprocity,
    inequity_aversion,
    kin_selection,
    network_reciprocity,
)
from replicator.core import trajectory

RULES = {"direct": (direct_reciprocity, (0.3,)), "indirect": (indirect_reciprocity, (0.4,)),
         "kin": (kin_selection, (0.25,)), "group": (group_selection, (5, 10)),
         "network": (network_reciprocity, (4,)), "inequity": (inequity_aversion, (0.4, 0.2))}


def strengths(g):
    return (g.T - g.R) / (g.R - g.P), (g.P - g.S) / (g.R - g.P)


def test_every_rule_is_the_stated_affine_map():
    rng = np.random.default_rng(0)
    for _ in range(50):
        P, gap, dg, dr = rng.normal(), rng.uniform(0.5, 3), rng.uniform(-1, 1), rng.uniform(-1, 1)
        g = game_from_strengths(dg, dr, R=P + gap, P=P)
        for name, (f, p) in RULES.items():
            assert np.allclose(strengths(f(g, *p)), affine_map(name, dg, dr, *p)), name


def test_critical_ratios_of_the_donation_game():
    for name, p in [("direct", (0.3,)), ("indirect", (0.4,)), ("kin", (0.25,)), ("group", (6, 4)), ("network", (5,))]:
        ratio = CRITICAL_RATIO[name](*p)
        for b, sign in [(ratio * 1.001, -1), (ratio * 0.999, 1)]:
            d = 1 / (b - 1)                                  # Dg' = Dr' = c / (b - c)
            assert np.sign(affine_map(name, d, d, *p)[0]) == sign


def test_reciprocity_never_removes_fear():
    # direct and indirect reciprocity leave the sign of Dr' unchanged: PD -> Stag Hunt, never Harmony
    dg, dr = np.meshgrid(np.linspace(0.01, 1, 30), np.linspace(0.01, 1, 30))
    for w in (0.1, 0.5, 0.95):
        cls = classify(*affine_map("direct", dg, dr, w))
        assert set(np.unique(cls)) <= {0, 2}
    assert 3 in classify(*affine_map("kin", dg, dr, 0.6))


def test_scaled_strengths_and_not_the_raw_ones_decide():
    # equal T - R and P - S but different R - P: different critical continuation probabilities
    a, b = Game2x2(1, -0.3, 1.3, 0), Game2x2(3, -0.3, 3.3, 0)
    assert (a.dg, a.dr) == pytest.approx((b.dg, b.dr))
    assert critical_continuation(a) != pytest.approx(critical_continuation(b))
    # equal scaled strengths: equal critical values, whatever the payoffs
    a, b = game_from_strengths(0.4, 0.2, 1, 0), game_from_strengths(0.4, 0.2, 12, -3)
    assert critical_continuation(a) == pytest.approx(critical_continuation(b)) == pytest.approx(0.4 / 1.4)


def test_group_selection_condition_from_two_moran_processes():
    # weak selection: rho_C > 1/(n m) iff b/c > 1 + n/(m - 2)
    n, m, beta = 10, 12, 1e-6
    critical = 1 + n / (m - 2)
    for b, better in [(critical * 1.01, True), (critical * 0.99, False)]:
        rho_c, rho_d = group_selection_fixation(b, 1.0, n, m, beta)
        assert (rho_c > 1 / (n * m)) == better
    # the within-group part is the donation game of Module 06
    b, c = 3.0, 1.0
    within = fixation_pair(((b - c, -c), (b, 0)), n, 0.2)
    x = np.exp(0.2 * (c + b / (n - 1)))
    assert within[0] == pytest.approx((x - 1) / (x**n - 1))


# ----------------------------------------------------------------------
# Social efficiency deficit
# ----------------------------------------------------------------------
def test_optimum_and_outcome_against_brute_force():
    x = np.linspace(0, 1, 20001)
    rng = np.random.default_rng(1)
    for _ in range(40):
        dg, dr = rng.uniform(-1, 2, 2)
        y = mean_payoff(dg, dr, x)
        assert social_optimum(dg, dr)[1] == pytest.approx(y.max(), abs=1e-7)
        g = game_from_strengths(dg, dr)
        _, X = trajectory(g.matrix(), [1e-3, 1 - 1e-3], 4000)
        assert evolutionary_payoff(dg, dr) == pytest.approx(mean_payoff(dg, dr, X[-1, 0]), abs=0.02)


def test_examples_of_arefin_et_al():
    R, delta = 1.0, 0.3
    assert deficit(delta / R, delta / R) == pytest.approx(1)                               # donor-recipient game: SED = R
    assert deficit(delta / R, -delta / R) == pytest.approx((R - delta) / 2)                # Chicken with 2 delta <= R
    delta = 0.8
    assert deficit(delta / R, -delta / R) == pytest.approx(R**2 / (8 * delta))             # Chicken with 2 delta > R
    assert public_goods_deficit(2.5, 1.0, 5) == 1.5 and public_goods_deficit(6, 1.0, 5) == 0


def test_deficit_is_never_negative_and_zero_in_harmony_without_strong_greed():
    dg, dr = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41))
    d = deficit(dg, dr)
    assert d.min() >= -1e-12
    assert np.allclose(d[(dg <= 0) & (dr <= 0) & (dg - dr <= 1)], 0)
