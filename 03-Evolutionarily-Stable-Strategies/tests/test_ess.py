"""Tests for ESS theory in matrix games."""

import numpy as np
import pytest

from ess.hawkdove import attrition_payoff, hawk_dove, hawk_dove_bourgeois, hawk_share
from ess.randomgames import ess_statistics, probability_no_pure_ess
from ess.stability import (
    best_replies,
    find_all_ess,
    invasion_barrier,
    is_ess,
    is_strictly_copositive,
    is_symmetric_nash,
    payoff,
    symmetric_equilibria,
    uniform_barrier,
)
from foundations.games import Game2x2


def rps(a: float, b: float) -> np.ndarray:
    """Rock-Paper-Scissors: win a, lose b, draw 0."""
    return np.array([[0, -b, a], [a, 0, -b], [-b, a, 0]], dtype=float)


def brute_force_ess(A, x, rng, samples=4000) -> bool:
    """Definition of local superiority, tested on random best replies near x."""
    x = np.asarray(x, dtype=float)
    if not is_symmetric_nash(A, x):
        return False
    n = len(x)
    for _ in range(samples):
        z = rng.dirichlet(np.full(n, rng.choice([0.3, 1.0])))
        y = x + 1e-3 * (z - x)
        if payoff(A, x, y) <= payoff(A, y, y):
            return False
    return True


# ----------------------------------------------------------------------
# Definition, barrier and local superiority
# ----------------------------------------------------------------------
def test_exact_test_agrees_with_the_definition():
    rng = np.random.default_rng(0)
    checked = 0
    for _ in range(150):
        A = rng.normal(size=(3, 3))
        for x in symmetric_equilibria(A):
            assert is_ess(A, x) == brute_force_ess(A, x, rng)
            checked += 1
    assert checked > 150


def test_degenerate_equilibrium_with_an_unused_best_reply():
    # x = (1/2, 1/2, 0): strategy 3 is a best reply too, so the support alone does not decide
    A = np.array([[0.0, 2.0, 1.0], [2.0, 0.0, 1.0], [1.0, 1.0, 0.0]])
    x = np.array([0.5, 0.5, 0.0])
    assert best_replies(A, x) == [0, 1, 2]
    assert is_ess(A, x)
    B = A.copy()
    B[2, 2] = 1.5          # now strategy 3 does well against itself
    assert is_symmetric_nash(B, x) and not is_ess(B, x)
    assert invasion_barrier(B, x, [0, 0, 1]) == 0.0


def test_copositivity_examples():
    assert is_strictly_copositive([[1, -0.9], [-0.9, 1]])
    assert not is_strictly_copositive([[1, -1.1], [-1.1, 1]])
    assert is_strictly_copositive([[1, 5], [5, 1]])            # not positive definite, but copositive
    rng = np.random.default_rng(1)
    for _ in range(300):
        G = rng.normal(size=(3, 3))
        M = (G + G.T) / 2 + 0.8 * np.eye(3)
        Z = np.vstack([rng.dirichlet(np.full(3, 0.4), size=4000), np.eye(3)])
        smallest = np.einsum("ij,jk,ik->i", Z, M, Z).min()
        if abs(smallest) > 0.02:                               # skip the numerically undecidable cases
            assert is_strictly_copositive(M) == (smallest > 0)


def test_invasion_barrier_worked_example():
    # Stag Hunt R, S, T, P = 4, 0, 3, 2: x* = 2/3 is the border between the basins
    A = Game2x2(4, 0, 3, 2).matrix()
    stag, hare = [1, 0], [0, 1]
    assert invasion_barrier(A, stag, hare) == pytest.approx(1 / 3)
    assert invasion_barrier(A, hare, stag) == pytest.approx(2 / 3)
    assert uniform_barrier(A, stag) == pytest.approx(1 / 3)


def test_invasion_barrier_is_where_the_advantage_vanishes():
    rng = np.random.default_rng(2)
    for _ in range(200):
        A = rng.normal(size=(3, 3))
        for x in find_all_ess(A):
            y = rng.dirichlet(np.ones(3))
            e = invasion_barrier(A, x, y)
            assert e > 0
            if e < 1:
                mix = (1 - e) * x + e * y
                assert payoff(A, x, mix) == pytest.approx(payoff(A, y, mix), abs=1e-9)


# ----------------------------------------------------------------------
# Relations to Nash equilibrium
# ----------------------------------------------------------------------
def test_strict_equilibria_are_ess_and_ess_are_equilibria():
    rng = np.random.default_rng(3)
    for _ in range(200):
        A = rng.normal(size=(4, 4))
        for i in range(4):
            if A[i, i] > np.delete(A[:, i], i).max():
                assert is_ess(A, np.eye(4)[i])
        assert all(is_symmetric_nash(A, x) for x in find_all_ess(A))


def test_every_two_strategy_game_has_an_ess():
    rng = np.random.default_rng(4)
    counts = [len(find_all_ess(rng.normal(size=(2, 2)))) for _ in range(400)]
    assert min(counts) == 1 and max(counts) == 2
    assert np.mean(np.array(counts) == 2) == pytest.approx(0.25, abs=0.07)


def test_no_ess_support_contains_another():
    rng = np.random.default_rng(5)
    for _ in range(300):
        supports = [frozenset(np.flatnonzero(x > 1e-9)) for x in find_all_ess(rng.normal(size=(4, 4)))]
        for s in supports:
            assert sum(s <= t for t in supports) == 1


def test_rock_paper_scissors_has_an_ess_only_if_winning_pays_more_than_losing():
    centre = np.full(3, 1 / 3)
    assert is_ess(rps(2, 1), centre)
    assert not is_ess(rps(1, 1), centre) and is_symmetric_nash(rps(1, 1), centre)
    assert find_all_ess(rps(1, 2)) == []


# ----------------------------------------------------------------------
# Contests
# ----------------------------------------------------------------------
@pytest.mark.parametrize("V, C", [(2, 3), (1, 4), (5, 2)])
def test_hawk_dove_ess(V, C):
    A = hawk_dove(V, C)
    ess = find_all_ess(A)
    assert len(ess) == 1
    assert ess[0][0] == pytest.approx(hawk_share(V, C))


def test_hawk_dove_identity():
    # u(p, q) - u(q, q) = (C/2)(p_H - q_H)^2 at p_H = V/C: Chapter 03
    V, C = 2.0, 5.0
    A = hawk_dove(V, C)
    p = np.array([V / C, 1 - V / C])
    for h in np.linspace(0, 1, 11):
        q = np.array([h, 1 - h])
        assert payoff(A, p, q) - payoff(A, q, q) == pytest.approx(C / 2 * (V / C - h) ** 2)


def test_hawk_dove_lies_on_the_line_dg_minus_dr_equal_one():
    for V, C in [(1, 2), (2, 3), (1, 10)]:
        A = hawk_dove(V, C)
        game = Game2x2(R=A[1, 1], S=A[1, 0], T=A[0, 1], P=A[0, 0])     # Dove = C, Hawk = D
        dg, dr = game.scaled_dilemmas()
        assert dg == pytest.approx(V / C) and dr == pytest.approx(V / C - 1)
        assert game.interior_equilibrium() == pytest.approx(1 - V / C)


def test_bourgeois_is_the_only_ess_when_fights_are_costly():
    ess = find_all_ess(hawk_dove_bourgeois(2, 3))
    assert len(ess) == 1 and np.allclose(ess[0], [0, 0, 1])
    # built from the 2x2 game by averaging over the two roles
    A = hawk_dove(2, 3)
    H, D = 0, 1
    roles = {"H": (H, H), "D": (D, D), "B": (H, D)}                    # (as owner, as intruder)
    M = [[(A[roles[r][0], roles[c][1]] + A[roles[r][1], roles[c][0]]) / 2 for c in "HDB"] for r in "HDB"]
    assert np.allclose(M, hawk_dove_bourgeois(2, 3))


def test_war_of_attrition_equilibrium_makes_everyone_indifferent():
    t = np.linspace(0, 30, 50)
    assert np.allclose(attrition_payoff(t, 1 / 4.0, 4.0), 0, atol=1e-12)
    assert attrition_payoff(1.0, 1.0, 4.0) > 0            # against impatient rivals waiting pays


# ----------------------------------------------------------------------
# Random games
# ----------------------------------------------------------------------
def test_probability_of_no_pure_ess():
    assert probability_no_pure_ess(2) == pytest.approx(0.25)
    assert probability_no_pure_ess(3) == pytest.approx(8 / 27)
    assert probability_no_pure_ess(500) == pytest.approx(np.exp(-1), abs=1e-3)
    stats = ess_statistics(3, 3000, rng=0)
    assert stats["no_pure_ess"] == pytest.approx(8 / 27, abs=0.03)
