"""Tests for revision protocols, mean dynamics and best replies."""

import numpy as np
import pytest

from foundations.games import EXAMPLES, Game2x2
from replicator.core import replicator_field, trajectory
from replicator.cyclic import rps
from updating import protocols as pr
from updating.agents import simulate
from updating.bestreply import best_response_path, fictitious_play, logit_equilibria, shapley_triangle
from updating.fermi import fermi_field, speed_ratio, travel_time_strong_selection

ALL = {"proportional": pr.proportional_imitation, "if_better": pr.imitate_if_better, "fermi": pr.fermi(2.0),
       "dissatisfied": pr.imitation_by_dissatisfaction(5.0), "smith": pr.smith, "bnn": pr.bnn,
       "logit": pr.logit(3.0), "best_response": pr.best_response, "aspiration": pr.aspiration(0.5, 2.0)}


def test_every_mean_dynamic_stays_on_the_simplex():
    rng = np.random.default_rng(0)
    for rho in ALL.values():
        for _ in range(10):
            A, x = rng.normal(size=(4, 4)), rng.dirichlet(np.ones(4))
            assert pr.mean_dynamics(rho, A)(x).sum() == pytest.approx(0, abs=1e-12)


def test_two_imitation_rules_give_exactly_the_replicator_equation():
    rng = np.random.default_rng(1)
    for _ in range(20):
        A, x = rng.uniform(0, 1, size=(4, 4)), rng.dirichlet(np.ones(4))
        F = replicator_field(A)(x)
        assert np.allclose(pr.mean_dynamics(pr.proportional_imitation, A)(x), F)
        assert np.allclose(pr.mean_dynamics(pr.imitation_by_dissatisfaction(3.0), A)(x), F)


def test_fermi_rule_is_half_beta_replicator_for_weak_selection():
    rng = np.random.default_rng(2)
    A, x, beta = rng.normal(size=(3, 3)), rng.dirichlet(np.ones(3)), 1e-3
    assert np.allclose(pr.mean_dynamics(pr.fermi(beta), A)(x) / (beta / 2), replicator_field(A)(x), atol=1e-5)


def test_fermi_with_two_strategies_is_a_tanh():
    for game in EXAMPLES.values():
        for beta in (0.1, 1, 20):
            x = 0.37
            full = pr.mean_dynamics(pr.fermi(beta), game.matrix())(np.array([x, 1 - x]))[0]
            assert full == pytest.approx(fermi_field(game, beta)(x))
            z = beta * game.payoff_difference(x) / 2
            assert speed_ratio(game, beta, x) == pytest.approx(np.tanh(z) / z)


def test_strong_selection_forgets_the_size_of_the_dilemma():
    # for beta -> infinity every Prisoner's Dilemma takes the same time
    expected = travel_time_strong_selection(0.9, 0.1)
    assert expected == pytest.approx(2 * np.log(9))
    for game in (Game2x2(3, 0, 5, 1), Game2x2(1, -0.1, 1.1, 0)):
        t, X = pr.solve(pr.fermi(2000), game.matrix(), [0.9, 0.1], expected)
        assert X[-1, 0] == pytest.approx(0.1, abs=1e-3)


def test_nash_stationarity_separates_the_two_families():
    # all-C in the Prisoner's Dilemma: a rest point of imitation, not of the direct protocols
    A, x = EXAMPLES["prisoners_dilemma"].matrix(), np.array([1.0, 0.0])
    for name in ("proportional", "if_better", "fermi", "dissatisfied"):
        assert np.allclose(pr.mean_dynamics(ALL[name], A)(x), 0)
    for name in ("smith", "bnn", "best_response"):
        assert pr.mean_dynamics(ALL[name], A)(x)[1] > 0
    # and the mixture of Hawk-Dove is a rest point of all of them
    game = EXAMPLES["chicken"]
    x = np.array([game.interior_equilibrium(), 1 - game.interior_equilibrium()])
    for name in ("proportional", "fermi", "dissatisfied", "smith", "bnn"):
        assert np.allclose(pr.mean_dynamics(ALL[name], game.matrix())(x), 0, atol=1e-12)


def test_positive_correlation():
    # shares and payoffs move together for payoff-driven protocols: sum_i dx_i f_i >= 0
    rng = np.random.default_rng(3)
    for name in ("proportional", "if_better", "fermi", "smith", "bnn", "best_response"):
        for _ in range(50):
            A, x = rng.normal(size=(4, 4)), rng.dirichlet(np.ones(4))
            assert pr.mean_dynamics(ALL[name], A)(x) @ (A @ x) >= -1e-12


# ----------------------------------------------------------------------
# Best replies
# ----------------------------------------------------------------------
def test_best_response_dynamics_reaches_the_shapley_triangle():
    win, loss = 1.0, 2.0
    _, S = best_response_path(rps(win, loss), [0.5, 0.3, 0.2], 60)
    corners = shapley_triangle(win, loss)
    for s in S[-4:-1]:
        assert np.abs(corners - s).max(axis=1).min() < 1e-6


def test_best_response_dynamics_converges_when_winning_pays_more():
    _, S = best_response_path(rps(2.0, 1.0), [0.5, 0.3, 0.2], 30)
    assert np.allclose(S[-1], 1 / 3, atol=1e-3)


def test_fictitious_play_in_zero_sum_rps_converges_slowly():
    X = fictitious_play(rps(1, 1), 40000)
    assert np.abs(X[-1] - 1 / 3).max() < 0.02
    assert np.abs(X[200] - 1 / 3).max() > np.abs(X[-1] - 1 / 3).max()


def test_time_averages_of_the_heteroclinic_cycle_visit_the_same_triangle():
    # replicator orbit with loss > win: averages at the ends of the visits approach the Shapley triangle
    win, loss = 1.0, 2.0
    t, X = trajectory(rps(win, loss), [0.4, 0.35, 0.25], 1500, points=150001)
    avg = np.cumsum(X, axis=0) / np.arange(1, len(X) + 1)[:, None]
    lead = X.argmax(axis=1)
    ends = np.nonzero(np.diff(lead))[0]
    corners = shapley_triangle(win, loss)
    for k in ends[-3:]:
        assert np.abs(corners - avg[k]).max(axis=1).min() < 0.03


def test_logit_equilibria_of_coordination_and_their_number():
    game = Game2x2(1, 0, 0, 1)                 # symmetric coordination, h(x) = 2x - 1
    assert len(logit_equilibria(game, 1.9)) == 1        # critical noise: beta h'(1/2) / 4 = 1, beta = 2
    assert len(logit_equilibria(game, 2.2)) == 3


def test_logit_noise_stabilises_cyclic_games():
    # the centre of RPS with loss b > win a is stable for beta < 6 / (b - a)
    basis = np.array([[1, 0], [0, 1], [-1, -1.0]])
    for win, loss in [(1, 2), (0.5, 2)]:
        critical = 6 / (loss - win)
        for beta, sign in [(0.95 * critical, -1), (1.05 * critical, 1)]:
            F, x, h = pr.mean_dynamics(pr.logit(beta), rps(win, loss)), np.full(3, 1 / 3), 1e-6
            J = np.array([(F(x + h * v) - F(x - h * v)) / (2 * h) for v in basis.T]).T
            assert np.sign(np.linalg.eigvals(np.linalg.pinv(basis) @ J).real.max()) == sign


def test_every_odd_imitation_function_keeps_zero_sum_orbits_closed():
    A = rps(1, 1)
    for beta in (1.0, 20.0):
        t, X = pr.solve(pr.fermi(beta), A, [0.5, 0.3, 0.2], 200, points=40001, max_step=0.01)
        late = X[len(X) // 2:]
        assert np.abs(late - X[0]).max(axis=1).min() < 3e-3          # it comes back to its start
        assert late.min() == pytest.approx(X[: len(X) // 2].min(), abs=1e-3)


def test_dominated_strategies_die_under_imitation_and_survive_under_smith():
    A = np.zeros((4, 4))
    A[:3, :3] = rps(1, 2)
    A[:3, 3] = A[:3, 2]                        # the twin meets others as Scissors does
    A[3] = A[2] - 0.05                         # and earns 0.05 less: strictly dominated
    x0 = [0.4, 0.3, 0.2, 0.1]
    _, X = pr.solve(pr.smith, A, x0, 400, points=4000, max_step=0.05)
    assert X[-1000:, 3].mean() > 0.05
    _, X = trajectory(A, x0, 400)
    assert X[-1, 3] < 1e-6


# ----------------------------------------------------------------------
# Agents
# ----------------------------------------------------------------------
def test_simulated_population_follows_the_mean_dynamic():
    A = EXAMPLES["chicken"].matrix()
    for rho in (pr.fermi(2.0), pr.smith, pr.logit(3.0)):
        t, X = simulate(rho, A, [4000, 16000], 10, dt=0.01, seed=4)
        _, Y = pr.solve(rho, A, X[0], 10, points=len(t))
        assert np.abs(X - Y).max() < 0.03
