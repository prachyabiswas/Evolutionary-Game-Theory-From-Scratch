"""Tests for bimatrix games, dominance and Nash equilibria."""

import numpy as np
import pytest

from classical.bimatrix import EXAMPLES, BimatrixGame
from classical.dominance import dominating_mixture, iterated_elimination, strictly_dominated
from classical.nash import mixed_2x2, support_enumeration, zero_sum_solution


def test_pure_equilibria_of_the_example_games():
    assert EXAMPLES["prisoners_dilemma"].pure_nash() == [(1, 1)]
    assert EXAMPLES["stag_hunt"].pure_nash() == [(0, 0), (1, 1)]
    assert EXAMPLES["chicken"].pure_nash() == [(0, 1), (1, 0)]
    assert EXAMPLES["battle_of_the_sexes"].pure_nash() == [(0, 0), (1, 1)]
    assert EXAMPLES["matching_pennies"].pure_nash() == []


def test_prisoners_dilemma_equilibrium_is_the_only_inefficient_profile():
    game = EXAMPLES["prisoners_dilemma"]
    efficient = game.pareto_efficient()
    assert (1, 1) not in efficient
    assert set(efficient) == {(0, 0), (0, 1), (1, 0)}


def test_payoff_equivalent_games_have_the_same_equilibria():
    # adding a constant to a column of A, or scaling A by a positive number, changes nothing
    rng = np.random.default_rng(0)
    for _ in range(20):
        A, B = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
        game = BimatrixGame(A, B)
        other = BimatrixGame(2.5 * A + rng.normal(size=(1, 3)), 0.3 * B + rng.normal(size=(3, 1)))
        eq1, eq2 = support_enumeration(game), support_enumeration(other)
        assert len(eq1) == len(eq2)
        for (x, y), (u, v) in zip(eq1, eq2):
            assert np.allclose(x, u) and np.allclose(y, v)


def test_dominance_by_a_mixed_strategy_only():
    # row 2 is beaten by no single row, but by half of row 0 plus half of row 1
    U = np.array([[4.0, 0.0], [0.0, 4.0], [1.5, 1.5]])
    mix = dominating_mixture(U, 2)
    assert mix is not None and np.all(mix @ U > U[2])
    assert strictly_dominated(U) == [2]
    assert not np.any(np.all(U[:2] > U[2], axis=1))


def test_iterated_elimination_worked_example():
    # the 3x3 example of Chapter 02
    A = np.array([[4, 5, 6], [2, 8, 3], [3, 9, 2]])
    B = np.array([[3, 1, 2], [1, 4, 6], [0, 6, 8]])
    rows, cols, rounds = iterated_elimination(BimatrixGame(A, B))
    assert (rows, cols) == ([0], [0])
    assert rounds == [([], [1]), ([1, 2], []), ([], [2])]


def test_elimination_never_removes_an_equilibrium():
    rng = np.random.default_rng(1)
    for _ in range(40):
        game = BimatrixGame(rng.normal(size=(4, 4)), rng.normal(size=(4, 4)))
        rows, cols, _ = iterated_elimination(game)
        for x, y in support_enumeration(game):
            assert set(np.flatnonzero(x > 1e-9)) <= set(rows)
            assert set(np.flatnonzero(y > 1e-9)) <= set(cols)


def test_generic_games_have_an_odd_number_of_equilibria():
    rng = np.random.default_rng(2)
    for n, m in [(2, 2), (3, 3), (3, 4), (4, 4)]:
        for _ in range(25):
            game = BimatrixGame(rng.normal(size=(n, m)), rng.normal(size=(n, m)))
            eq = support_enumeration(game)
            assert len(eq) % 2 == 1
            assert all(game.is_nash(x, y, 1e-8) for x, y in eq)


def test_battle_of_the_sexes_mixed_equilibrium():
    game = EXAMPLES["battle_of_the_sexes"]
    p, q = mixed_2x2(game)
    assert (p, q) == (pytest.approx(2 / 3), pytest.approx(1 / 3))
    u, v = game.payoffs([p, 1 - p], [q, 1 - q])
    assert (u, v) == (pytest.approx(2 / 3), pytest.approx(2 / 3))  # worse for both than either pure one


def test_minimax_theorem():
    v, x, y = zero_sum_solution(EXAMPLES["rock_paper_scissors"].A)
    assert v == pytest.approx(0, abs=1e-9)
    assert np.allclose(x, 1 / 3) and np.allclose(y, 1 / 3)
    rng = np.random.default_rng(3)
    for _ in range(20):
        A = rng.normal(size=(4, 5))
        v, x, y = zero_sum_solution(A)
        assert (x @ A).min() == pytest.approx(v, abs=1e-7)
        assert (A @ y).max() == pytest.approx(v, abs=1e-7)
        assert BimatrixGame.zero_sum(A).is_nash(x, y, 1e-6)


def test_equilibrium_of_an_estimated_game_is_two_epsilon_nash():
    # the lemma used by Tuyls et al. (2018): |A_hat - A| <= eps implies regret <= 2 eps
    rng = np.random.default_rng(4)
    eps = 0.1
    for _ in range(30):
        A, B = rng.uniform(size=(3, 3)), rng.uniform(size=(3, 3))
        noisy = BimatrixGame(A + rng.uniform(-eps, eps, (3, 3)), B + rng.uniform(-eps, eps, (3, 3)))
        true = BimatrixGame(A, B)
        for x, y in support_enumeration(noisy):
            assert true.regret(x, y) <= 2 * eps + 1e-9
