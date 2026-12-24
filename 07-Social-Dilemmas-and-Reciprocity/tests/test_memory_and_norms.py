"""Tests for memory-one strategies, stochastic games and social norms."""

import numpy as np
import pytest

from finite.mutation import rare_mutation_distribution
from foundations.games import Game2x2
from foundations.markov import memory_one_payoffs
from reciprocity.memory import (
    NAMES,
    best_reply_outcomes,
    donation,
    evolved_cooperation,
    is_partner,
    is_rival,
    long_run_payoffs,
    payoff_table,
    pure_strategies,
    selection_mutation,
)
from reciprocity.norms import analyse, critical_ratio, search

EPS = 0.001


def index_of(name):
    wanted = [k for k, v in NAMES.items() if v == name][0]
    return [tuple(s.astype(int).ravel()) for s in pure_strategies()].index(wanted)


def test_payoffs_agree_with_module_01():
    rng = np.random.default_rng(0)
    g = Game2x2(3, 0, 5, 1)
    for _ in range(10):
        p, q = rng.uniform(0.05, 0.95, 4), rng.uniform(0.05, 0.95, 4)
        u, _ = long_run_payoffs(p.reshape(1, 4), q.reshape(1, 4), [g.R, g.S, g.T, g.P])
        ref = memory_one_payoffs(p, q, g, error=0.0)
        assert u == pytest.approx(ref[0], abs=1e-9)


def test_partner_characterisation_against_all_best_replies():
    rng = np.random.default_rng(1)
    pay, delta = np.array([3.0, 0.0, 5.0, 1.0]), 0.9
    R, checked = pay[0], {True: 0, False: 0}
    for _ in range(400):
        p = np.r_[1.0, rng.uniform(0, 1, 3) ** 2]
        out = best_reply_outcomes(p, pay, delta)
        tempted = np.any((out[:, 1] >= R - 1e-9) & (np.abs(out[:, 0] - R) > 1e-6)) or out[:, 1].max() > R + 1e-9
        assert is_partner(p, pay, delta) == (not tempted)
        checked[not tempted] += 1
    assert min(checked.values()) > 40


def test_rivals_are_never_beaten():
    rng = np.random.default_rng(2)
    pay, delta = np.array([3.0, 0.0, 5.0, 1.0]), 0.8
    for _ in range(200):
        p = np.r_[rng.uniform(0, 1, 3), 0.0]
        out = best_reply_outcomes(p, pay, delta, first=0.0)
        assert is_rival(p, delta) == bool(np.all(out[:, 0] >= out[:, 1] - 1e-9))


def test_vectorised_selection_agrees_with_module_06():
    U, _ = payoff_table(pure_strategies(error=0.01), donation(3, 1))
    assert np.allclose(selection_mutation(U, 30, 0.5), rare_mutation_distribution(U, 30, 0.5), atol=1e-6)


def test_wsls_takes_over_when_the_benefit_is_twice_the_cost():
    S = pure_strategies(error=EPS)
    low, share_low = evolved_cooperation(S, donation(1.5, 1), 100, 1.0)
    high, share_high = evolved_cooperation(S, donation(3.0, 1), 100, 1.0)
    assert low < 0.3 and high > 0.9
    assert share_high.argmax() == index_of("WSLS")


def test_stochastic_game_supports_cooperation_that_neither_game_supports():
    # Hilbe et al. (2018), Fig. 2a: b1 = 2, b2 = 1.2, c = 1; the good state is reached by mutual cooperation only
    one = pure_strategies(error=EPS)
    only1, _ = evolved_cooperation(one, donation(2.0, 1), 100, 1.0)
    only2, _ = evolved_cooperation(one, donation(1.2, 1), 100, 1.0)
    two = pure_strategies(states=2, error=EPS)
    Q = np.array([[0, 0, 1.0], [0, 0, 1.0]])
    both, _ = evolved_cooperation(two, np.array([donation(2.0, 1), donation(1.2, 1)]), 100, 1.0, Q)
    assert both > 0.9 and only1 < 0.6 and only2 < 0.1


def test_wsls_threshold_in_stochastic_games():
    # WSLS against the best pure deviation: stable iff 2 b1 - b2 >= 2 c (small errors)
    two = pure_strategies(states=2, error=1e-6)
    wsls = [k for k, s in enumerate(two) if tuple(np.round(s).astype(int).ravel()) == (1, 0, 0, 1) * 2][0]
    Q = np.array([[0, 0, 1.0], [0, 0, 1.0]])
    for b1, stable in [(1.65, True), (1.55, False)]:                 # threshold b1 = (2 + 1.2)/2 = 1.6
        pay = np.array([donation(b1, 1), donation(1.2, 1)])
        u, _ = long_run_payoffs(two, np.repeat(two[wsls][None], len(two), axis=0), pay, Q)
        assert (u.max() <= u[wsls] + 1e-4) == stable


def test_the_search_over_all_norms_returns_the_leading_eight():
    found = search()
    assert len(found) == 8
    B, G, D, C = 0, 1, 0, 1
    for norm, rule, coop, h in found:
        assert norm[G, G, C] == G and norm[B, G, C] == G                # helping the good is good
        assert norm[G, G, D] == B and norm[B, G, D] == B                # refusing the good is bad
        assert norm[G, B, D] == G                                       # justified punishment stays good
        assert rule[G, G] == C and rule[B, G] == C and rule[G, B] == D
        assert coop > 0.9
    # two of them ignore the donor's own past reputation
    simple = [n for n, *_ in found if np.array_equal(n[0], n[1])]
    assert len(simple) == 2


def test_critical_ratio_of_the_leading_eight():
    # without errors b/c > 2/w - 1 for all eight; with errors the treatment of a bad donor
    # who refuses a bad recipient decides: strict norms need less benefit, lenient ones cooperate more
    found = search()
    for w in (0.4, 0.8):
        for norm, rule, *_ in found:
            assert critical_ratio(norm, rule, w, 1e-6, 1e-6) == pytest.approx(2 / w - 1, rel=1e-3)
    need, coop = {}, {}
    for norm, rule, *_ in found:
        kind = "helps" if rule[0, 0] else ("cleared" if norm[0, 0, 0] else "stays bad")
        need.setdefault(kind, set()).add(round(critical_ratio(norm, rule, 0.9, 0.01, 0.1), 6))
        coop.setdefault(kind, set()).add(round(analyse(norm, rule, 5.0, 1.0, 0.9, 0.01, 0.1)[1], 6))
    assert all(len(v) == 1 for v in need.values()) and all(len(v) == 1 for v in coop.values())
    assert max(need["stays bad"]) < max(need["cleared"]) < max(need["helps"])
    assert max(coop["stays bad"]) < max(coop["cleared"]) < max(coop["helps"])


def test_image_scoring_is_not_stable():
    # good = helped, bad = refused, whoever the recipient was; discriminators help the good only
    norm = np.zeros((2, 2, 2), dtype=int)
    norm[:, :, 1] = 1
    rule = np.array([[0, 1], [0, 1]])
    assert not analyse(norm, rule, 3.0, 1.0, 0.99)[0]
