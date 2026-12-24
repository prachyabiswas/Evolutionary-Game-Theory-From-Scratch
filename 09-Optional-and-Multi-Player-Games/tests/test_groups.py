"""Checks of the statements made in the notes of Module 09."""

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.special import comb

from groups import commons, gain, lattice, optional, punishment, repeated


# ---------------------------------------------------------------- Chapters 01 and 02
def test_gain_function_is_the_expected_payoff_difference():
    rng = np.random.default_rng(0)
    game = (rng.normal(size=5), rng.normal(size=5))
    x = 0.37
    direct = sum(comb(4, j) * x**j * (1 - x) ** (4 - j) * (game[0][j] - game[1][j]) for j in range(5))
    assert gain.gain(game, x) == pytest.approx(direct)
    assert gain.gain(game, 0.0) == pytest.approx(game[0][0] - game[1][0])
    assert gain.gain(game, 1.0) == pytest.approx(game[0][-1] - game[1][-1])


def test_number_of_rest_points_is_bounded_by_the_sign_changes():
    rng = np.random.default_rng(1)
    for _ in range(300):
        n = rng.integers(3, 8)
        game = (rng.normal(size=n), np.zeros(n))
        if min(abs(game[0][0]), abs(game[0][-1])) < 0.01:                 # a root too close to the edge of the grid
            continue
        roots = len(gain.rest_points(game, 4001))
        changes = gain.sign_changes(game)
        assert roots <= changes and (changes - roots) % 2 == 0


def test_public_goods_game_and_synergy():
    assert np.allclose(gain.gain(gain.public_goods(5, 3.0), np.linspace(0, 1, 7)), 3 / 5 - 1)
    a, b = gain.synergy(4, 3.0, 1.0, 1.0)
    assert np.allclose(a - b, gain.public_goods(4, 3.0)[0] - gain.public_goods(4, 3.0)[1])
    # closed form g(x) = (b/n) (1 - x + w x)^(n-1) - c and the four regimes of Hauert et al. (2006)
    x = np.linspace(0, 1, 9)
    for w in (0.6, 1.4):
        assert np.allclose(gain.gain(gain.synergy(5, 4.0, 1.0, w), x), 0.8 * (1 - x + w * x) ** 4 - 1.0)
    assert gain.rest_points(gain.synergy(5, 8.0, 1.0, 0.7))[0][1]                       # coexistence
    assert not gain.rest_points(gain.synergy(5, 3.0, 1.0, 1.5))[0][1]                   # coordination


def test_collective_risk_dilemma():
    n, m, c = 6, 3, 0.1
    x_bar = (m - 1) / (n - 1)
    gamma_bar = comb(n - 1, m - 1) * x_bar ** (m - 1) * (1 - x_bar) ** (n - m)
    assert gamma_bar == pytest.approx(0.3456)
    assert gain.rest_points(gain.collective_risk(n, m, 0.99 * c / gamma_bar, c)) == []
    points = gain.rest_points(gain.collective_risk(n, m, 1.0, c))
    assert [stable for _, stable in points] == [False, True] and points[0][0] < x_bar < points[1][0]


def test_shared_work_and_minimum_effort():
    volunteer = gain.rest_points(gain.threshold(5, 1, 1.0, 0.2))
    assert volunteer[0][1] and volunteer[0][0] == pytest.approx(1 - 0.2 ** (1 / 4), abs=1e-6)
    assert [s for _, s in gain.rest_points(gain.snowdrift(5, 1, 1.0, 0.8))] == [True]
    assert [s for _, s in gain.rest_points(gain.snowdrift(5, 3, 1.0, 0.8))] == [False, True]
    assert [s for _, s in gain.rest_points(gain.stag_hunt(5, 3, 3.0))] == []
    assert [s for _, s in gain.rest_points(gain.stag_hunt(5, 3, 4.0))] == [False, True]
    assert [s for _, s in gain.rest_points(gain.stag_hunt(5, 3, 6.0))] == [False]


# ---------------------------------------------------------------- Chapter 03
def test_weak_selection_sums_follow_from_integrals():
    rng = np.random.default_rng(2)
    game = (rng.normal(size=6), rng.normal(size=6))
    s1, s2 = gain.weak_selection_sums(game)
    assert quad(lambda x: (1 - x) * gain.gain(game, x), 0, 1)[0] == pytest.approx(s1 / (6 * 7))
    assert quad(lambda x: gain.gain(game, x), 0, 1)[0] == pytest.approx(s2 / 6)
    for _ in range(20):
        game = (rng.normal(size=4), rng.normal(size=4))
        s1, _ = gain.weak_selection_sums(game)
        if abs(s1) > 0.5:
            assert (gain.fixation(game, 2000, 1e-6) > 1 / 2000) == (s1 > 0)


def test_finite_populations_and_risk():
    pc, pd = gain.finite_payoffs(gain.public_goods(5, 3.0), 50)
    i = np.arange(1, 50)
    assert np.allclose((pd - pc)[i], 1 - 3 / 5 * (50 - 5) / (50 - 1))                   # defectors gain a little more
    share = [gain.stationary(gain.collective_risk(6, 3, r, 0.1), 50, 5.0, 0.01) @ np.arange(51) / 50 for r in (0, 0.5, 1)]
    assert share[0] < 0.1 and share[1] > 0.4 and share[2] > 0.65


# ---------------------------------------------------------------- Chapter 04
def test_loner_payoffs_in_closed_form():
    rng = np.random.default_rng(3)
    for _ in range(5):
        x = rng.dirichlet([1, 1, 1])
        assert np.allclose(optional.expected_payoffs(optional.loner_group(3.0, 1.0), 5, x),
                           optional.loner_payoffs(x, 5, 3.0, 1.0))


def test_optional_game_has_an_interior_balance_only_for_r_above_two():
    assert optional.loner_balance(5, 1.9) is None and optional.loner_balance(5, 3.0) == pytest.approx(0.4613, abs=1e-4)
    z = optional.loner_balance(5, 3.0)
    share = 1 / 2                                           # sigma / (r - 1): cooperators among participants
    x = np.array([share * (1 - z), (1 - share) * (1 - z), z])
    assert np.allclose(optional.loner_payoffs(x, 5, 3.0, 1.0), 1.0, atol=1e-6)


@pytest.mark.parametrize("kind", ["reward", "penalty"])
def test_institutions_in_the_compulsory_game(kind):
    n, c = 5, 1.0
    for x in (0.2, 0.8):
        p = optional.expected_payoffs(optional.institution_group(3.0, c, 0.5, 0.4, kind), n, [x, 1 - x, 0])
        assert p[0] - p[1] == pytest.approx(float(optional.compulsory_gain(x, n, c, 0.4, kind)))
    for incentive, ends in ((0.19, (-1, -1)), (1.01, (1, 1))):
        g = optional.compulsory_gain(np.array([0.0, 1.0]), n, c, incentive, kind)
        assert tuple(np.sign(g)) == ends


def institution_shares(incentive, optional_game, kind="penalty"):
    group = optional.institution_group(3.0, 1.0, 0.5, incentive, kind)
    m = 3 if optional_game else 2

    def payoff_of(s, same, t, different):
        others = [0, 0, 0]
        others[s] += same
        others[t] += different
        return group(s, others)
    return punishment.rare_mutations(payoff_of, m, 5, 100, 1.0)[0]


def test_exit_turns_a_small_penalty_into_full_cooperation():
    assert institution_shares(0.1, True)[0] < 0.3                           # the critical value is c/n = 0.2
    assert institution_shares(0.3, True)[0] > 0.99
    assert institution_shares(0.3, False)[0] < 0.01                         # compulsory: stuck with defectors
    assert institution_shares(0.3, True, "reward")[0] < 0.3                 # rewards gain nothing from the exit option
    # near the state of non-participation a few cooperators suffice, if defectors are rarer still
    game = optional.institution_group(3.0, 1.0, 0.5, 0.25, "penalty")
    path = optional.replicator(lambda x: optional.expected_payoffs(game, 5, x), [0.05, 0.0005, 0.9495], 300)
    assert path[-1][0] > 0.99


# ---------------------------------------------------------------- Chapter 05
def test_punishment_helps_only_if_cooperators_have_the_monopoly():
    game = punishment.Game()
    level = {}
    for kind in ("none", "limited", "full"):
        S = punishment.strategies(kind)
        share, _ = punishment.rare_mutation_shares(game, S, w=0.7)
        level[kind] = punishment.cooperation(share, S)
    assert len(punishment.strategies("full")) == 24
    assert level["limited"] > 0.85 and level["none"] < 0.35 and level["full"] < 0.4


def test_peer_punishment_threshold():
    n, r, fine = 5, 3.0, 1.0
    t = punishment.punisher_threshold(n, r, fine)
    for share, sign in ((0.9 * t, -1), (1.1 * t, 1)):
        p = punishment.peer_payoffs([0.5 - share, 0.5, share], n, r, 0.3, fine)
        assert np.sign(p[0] - p[1]) == sign
        assert p[2] < p[0]                                  # second-order free riders do better while defectors exist


# ---------------------------------------------------------------- Chapter 06
def test_zero_determinant_strategies_in_groups():
    rng = np.random.default_rng(4)
    for game, n in ((gain.public_goods(4, 2.4), 4), (gain.threshold(3, 1, 1.0, 0.5), 3)):
        others = [(rng.random(n), rng.random(n)) for _ in range(n - 1)]
        pay = repeated.long_run_payoffs(game, [repeated.proportional_tit_for_tat(n), *others])
        assert pay[0] == pytest.approx(pay[1:].mean())
    game = gain.public_goods(4, 2.4)
    others = [(rng.random(4), rng.random(4)) for _ in range(3)]
    for l, s in ((game[1][0], 0.6), (game[0][-1], 0.6)):                         # extortionate, generous
        pay = repeated.long_run_payoffs(game, [repeated.group_zd(game, l, s), *others])
        assert pay[1:].mean() == pytest.approx(s * pay[0] + (1 - s) * l)
    with pytest.raises(ValueError):
        repeated.group_zd(gain.public_goods(10, 2.0), 0.0, 0.1)                  # large groups limit extortion


def test_unequal_productivity_calls_for_unequal_endowments():
    r1, r2 = 1.9, 1.3
    best = np.sqrt(r2 * (2 - r2) / (r1 * (2 - r1)))
    e = np.linspace(0.05, 0.95, 3601)
    delta = [repeated.critical_discount([v, 1 - v], [r1, r2]) for v in e]
    v = e[int(np.argmin(delta))]
    assert v / (1 - v) == pytest.approx(best, rel=5e-3)
    assert min(delta) < repeated.critical_discount([1, 1], [r1, r2])
    d = repeated.critical_discount([1, 1], [r1, r2])
    assert repeated.full_cooperation_possible([1, 1], [r1, r2], d + 1e-6)
    assert not repeated.full_cooperation_possible([1, 1], [r1, r2], d - 1e-3)


def test_commons_with_inspection():
    strict, weak_control, poor = commons.Commons(), commons.Commons(p=0.05), commons.Commons(r=0.3)
    assert strict.is_stable(strict.fixed_points()["C"])
    x, y = weak_control.fixed_points()["mixed"]
    assert weak_control.is_stable((x, y)) and (x, y) == pytest.approx((0.84, 100.0))
    end = weak_control.trajectory(0.3, 600, 3000)[-1]
    assert np.allclose(end, (x, y), atol=(0.01, 1.0))
    assert poor.trajectory(0.5, 900, 400)[-1][1] < 1.0                           # full compliance, but the resource is gone


# ---------------------------------------------------------------- Chapter 07
def test_spatial_public_goods_game():
    def level(r, start, **kw):
        path, _ = lattice.spatial_public_goods(60, start, r, sweeps=1500, seed=1, **kw)
        return path[-300:].mean(axis=0)
    assert level(3.0, [0, 1])[0] < 0.01 and level(4.2, [0, 1])[0] > 0.4          # far below r = 5 of a mixed population
    mixed = level(3.0, [0, 1, 2], K=0.1)
    assert (mixed[:3] > 0.1).all()                                               # loners keep cooperators alive
