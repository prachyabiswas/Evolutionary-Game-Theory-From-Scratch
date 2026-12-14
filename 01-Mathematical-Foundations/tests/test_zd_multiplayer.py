"""Tests for zero-determinant strategies (markov.py) and multiplayer games (multiplayer.py)."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from foundations.games import Game2x2  # noqa: E402
from foundations.markov import (  # noqa: E402
    MEMORY_ONE,
    equalizer_score,
    equalizer_strategy,
    memory_one_payoffs,
    weak_selection_robust,
    zd_phi_max,
    zd_strategy,
)
from foundations.multiplayer import (  # noqa: E402
    gain_coefficients,
    gain_function,
    interior_equilibria,
    public_goods_game,
    random_root_counts,
    sign_changes,
    volunteers_dilemma,
)

PD = Game2x2(R=3, S=0, T=5, P=1)            # Press & Dyson's (T, R, P, S) = (5, 3, 1, 0)
DONATION = Game2x2(R=2, S=-1, T=3, P=0)     # b = 3, c = 1


# ----------------------------------------------------------------------
# Zero-determinant strategies
# ----------------------------------------------------------------------
def test_press_dyson_extortion_example():
    p = zd_strategy(PD, chi=3, kappa=PD.P)
    assert np.allclose(p, [11 / 13, 1 / 2, 7 / 26, 0])
    assert zd_phi_max(PD, chi=3, kappa=PD.P) == pytest.approx(1 / 13)


@pytest.mark.parametrize("chi, kappa", [(3.0, PD.P), (1.5, PD.P), (2.0, PD.R)])
def test_zd_relation_holds_against_any_coplayer(chi, kappa):
    p = zd_strategy(PD, chi=chi, kappa=kappa)
    rng = np.random.default_rng(1)
    for _ in range(100):
        q = rng.uniform(0.01, 0.99, 4)
        s_x, s_y, _, _ = memory_one_payoffs(p, q, PD, error=0.0)
        assert s_x - kappa == pytest.approx(chi * (s_y - kappa), abs=1e-10)


def test_extortioner_against_full_cooperator():
    chi = 3.0
    p = zd_strategy(PD, chi=chi, kappa=PD.P)
    s_x, s_y, _, _ = memory_one_payoffs(p, MEMORY_ONE["ALLC"], PD, error=0.0)
    assert s_x == pytest.approx((2 + 13 * chi) / (2 + 3 * chi))
    assert s_y == pytest.approx((12 + 3 * chi) / (2 + 3 * chi))


def test_tit_for_tat_is_the_chi_one_member():
    assert np.allclose(zd_strategy(PD, chi=1, kappa=PD.P, phi=1 / 5), MEMORY_ONE["TFT"])


def test_generous_player_never_outscores_its_coplayer():
    p = zd_strategy(DONATION, chi=2.0, kappa=DONATION.R)
    rng = np.random.default_rng(2)
    for _ in range(50):
        s_x, s_y, _, _ = memory_one_payoffs(p, rng.uniform(0.01, 0.99, 4), DONATION, error=0.0)
        assert s_x <= s_y + 1e-12


def test_equalizer_fixes_the_coplayer_score():
    p = equalizer_strategy(PD, p_cc=0.9, p_dd=0.1)
    assert np.allclose(p, [0.9, 0.7, 0.2, 0.1])
    target = equalizer_score(PD, 0.9, 0.1)
    assert target == pytest.approx(2.0)
    rng = np.random.default_rng(3)
    for _ in range(100):
        _, s_y, _, _ = memory_one_payoffs(p, rng.uniform(0.01, 0.99, 4), PD, error=0.0)
        assert s_y == pytest.approx(target, abs=1e-10)


def test_infeasible_parameters_raise():
    with pytest.raises(ValueError):
        equalizer_strategy(PD, p_cc=0.2, p_dd=0.9)
    with pytest.raises(ValueError):
        zd_strategy(PD, chi=3, kappa=PD.P, phi=0.2)  # above 1/13


def test_weak_selection_robustness_criterion():
    R, S, T, P = DONATION.R, DONATION.S, DONATION.T, DONATION.P
    N = 10
    # resident ALLD resists mutant ALLC; resident ALLC does not resist mutant ALLD
    assert weak_selection_robust(s_xx=R, s_xy=S, s_yx=T, s_yy=P, N=N)
    assert not weak_selection_robust(s_xx=P, s_xy=T, s_yx=S, s_yy=R, N=N)
    # a mutant identical to the resident is neutral: equality holds
    assert weak_selection_robust(s_xx=R, s_xy=R, s_yx=R, s_yy=R, N=N)


# ----------------------------------------------------------------------
# Multiplayer games
# ----------------------------------------------------------------------
def test_volunteers_dilemma_has_one_stable_interior_point():
    d, benefit, cost = 5, 2.0, 1.0
    roots = interior_equilibria(gain_coefficients(*volunteers_dilemma(d, benefit, cost)))
    assert len(roots) == 1
    x_star, kind = roots[0]
    assert x_star == pytest.approx(1 - (cost / benefit) ** (1 / (d - 1)))
    assert kind == "stable"


def test_linear_public_goods_game_has_constant_gain():
    d, r = 5, 3.0
    beta = gain_coefficients(*public_goods_game(d, r))
    xs = np.linspace(0.05, 0.95, 7)
    assert np.allclose(gain_function(beta, xs), -(1 - r / d))
    assert interior_equilibria(beta) == []


def test_three_interior_points_alternate_in_stability():
    roots = interior_equilibria([1, -3, 3, -1.2])
    assert [k for _, k in roots] == ["stable", "unstable", "stable"]
    for x, _ in roots:
        assert gain_function([1, -3, 3, -1.2], x) == pytest.approx(0, abs=1e-9)


def test_roots_never_exceed_sign_changes():
    rng = np.random.default_rng(4)
    for _ in range(400):
        d = rng.integers(2, 7)
        beta = rng.normal(size=d)
        roots = [r for r in interior_equilibria(beta) if r[1] != "degenerate"]
        changes = sign_changes(beta)
        assert len(roots) <= changes <= d - 1
        assert (changes - len(roots)) % 2 == 0


def test_random_three_player_games_match_61_over_450():
    shares = random_root_counts(3, 200_000, rng=0, dist="uniform")
    assert shares.sum() == pytest.approx(1.0)
    assert shares[2] == pytest.approx(61 / 450, abs=0.003)


def test_random_two_player_games_have_an_interior_point_half_the_time():
    shares = random_root_counts(2, 100_000, rng=1)
    assert shares[1] == pytest.approx(0.5, abs=0.01)
