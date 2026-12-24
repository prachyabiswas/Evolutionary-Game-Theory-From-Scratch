"""Tests for two strategies, cycles, two populations and delays."""

import numpy as np
import pytest

from foundations.dde import late_amplitude
from foundations.games import EXAMPLES, Game2x2
from replicator.bimatrix import (
    bimatrix_trajectory,
    mixed_eigenvalues_2x2,
    mixed_equilibrium_2x2,
    rescaled_divergence,
)
from replicator.core import tangent_eigenvalues, trajectory
from replicator.cyclic import (
    coexistence_density,
    general_rps,
    may_leonard,
    mutation_hopf_point,
    rps,
    rps_verdict,
    sojourn_times,
)
from replicator.delay import critical_delay_of_mixture, delayed_trajectory, rps_critical_delay
from replicator.twostrategy import average_final_cooperation, eigenvalues, final_cooperation, travel_time


# ----------------------------------------------------------------------
# Two strategies
# ----------------------------------------------------------------------
def test_eigenvalues_in_terms_of_greed_and_fear():
    for game in EXAMPLES.values():
        lam = eigenvalues(game)
        assert lam["all-D"] == pytest.approx(tangent_eigenvalues(game.matrix(), np.array([0.0, 1.0]))[0].real)
        assert lam["all-C"] == pytest.approx(tangent_eigenvalues(game.matrix(), np.array([1.0, 0.0]))[0].real)
        if "mixed" in lam:
            x = game.interior_equilibrium()
            assert lam["mixed"] == pytest.approx(tangent_eigenvalues(game.matrix(), np.array([x, 1 - x]))[0].real)


@pytest.mark.parametrize("name, start, end", [("prisoners_dilemma", 0.9, 0.05), ("chicken", 0.02, 0.40),
                                              ("chicken", 0.95, 0.45), ("stag_hunt", 0.45, 0.98),
                                              ("stag_hunt", 0.40, 0.03), ("harmony", 0.1, 0.9)])
def test_exact_travel_time_matches_integration(name, start, end):
    game = EXAMPLES[name]
    T = travel_time(game, start, end)
    _, X = trajectory(game.matrix(), [start, 1 - start], T)
    assert X[-1, 0] == pytest.approx(end, abs=1e-6)


def test_final_cooperation_and_basin():
    hunt = EXAMPLES["stag_hunt"]
    assert final_cooperation(hunt, 0.42) == 0.0 and final_cooperation(hunt, 0.44) == 1.0
    grid = (np.arange(4000) + 0.5) / 4000
    for game in EXAMPLES.values():
        assert average_final_cooperation(game) == pytest.approx(np.mean([final_cooperation(game, x) for x in grid]), abs=1e-3)


# ----------------------------------------------------------------------
# Cycles
# ----------------------------------------------------------------------
def test_determinant_decides_the_fate_of_rps():
    rng = np.random.default_rng(0)
    for _ in range(8):
        w, l = rng.uniform(0.5, 2, 3), rng.uniform(0.5, 2, 3)
        if abs(np.prod(w) - np.prod(l)) < 0.3:
            continue
        A = general_rps(w, l)
        assert np.linalg.det(A) == pytest.approx(np.prod(w) - np.prod(l))
        _, X = trajectory(A, [0.5, 0.3, 0.2], 400)
        early, late = X[:100].min(), X[-200:].min()
        if rps_verdict(w, l) == "converge to the mixture":
            assert np.ptp(X[-50:], axis=0).max() < 0.05
        else:
            assert late < 1e-3 and late < early


def test_sojourn_times_grow_by_loss_over_win():
    # durations are c (loss / win)^n + const, so their increments grow by exactly loss / win
    d = np.diff(sojourn_times(win=1.0, loss=1.5, visits=16))
    assert np.allclose(d[-5:] / d[-6:-1], 1.5, atol=0.005)


def test_mutation_creates_a_hopf_bifurcation_in_cyclic_competition():
    p, q, z = 1.0, 1.0, 0.0
    s = np.full(3, coexistence_density(p, q))
    h = 1e-6
    for mu, sign in [(0.9 * mutation_hopf_point(p, q), +1), (1.1 * mutation_hopf_point(p, q), -1)]:
        F = may_leonard(p, q, z, mu)
        assert np.allclose(F(s), 0, atol=1e-12)
        J = np.array([(F(s + h * e) - F(s - h * e)) / (2 * h) for e in np.eye(3)]).T
        ev = np.linalg.eigvals(J)
        pair = ev[np.abs(ev.imag) > 1e-9]
        assert len(pair) == 2 and np.sign(pair[0].real) == sign
    assert mutation_hopf_point(p, q) == pytest.approx(1 / 24)


# ----------------------------------------------------------------------
# Two populations
# ----------------------------------------------------------------------
PENNIES = (np.array([[1.0, -1.0], [-1.0, 1.0]]), np.array([[-1.0, 1.0], [1.0, -1.0]]))
SEXES = (np.array([[2.0, 0.0], [0.0, 1.0]]), np.array([[1.0, 0.0], [0.0, 2.0]]))


def test_mixed_point_is_a_centre_or_a_saddle():
    lam = mixed_eigenvalues_2x2(*PENNIES)
    assert mixed_equilibrium_2x2(*PENNIES) == (0.5, 0.5)
    assert abs(lam[0].real) < 1e-12 and lam[0].imag == pytest.approx(1.0)
    lam = mixed_eigenvalues_2x2(*SEXES)
    assert abs(lam[0].imag) < 1e-12 and lam[0].real == pytest.approx(2 / 3)


def test_zero_sum_orbits_are_closed():
    A, B = PENNIES
    t, X, Y = bimatrix_trajectory(A, B, [0.8, 0.2], [0.6, 0.4], 60, points=6001)
    H = np.log(X).sum(axis=1) + np.log(Y).sum(axis=1)            # conserved: sum of relative entropies
    assert np.ptp(H) < 1e-7
    distance = np.abs(X[1000:, 0] - 0.8) + np.abs(Y[1000:, 0] - 0.6)
    assert distance.min() < 0.01                                 # the orbit returns to its start


def test_adjusted_dynamics_turns_the_centre_into_an_attractor():
    # same game, payoffs shifted to be positive, each growth rate divided by its own mean payoff
    A, B = PENNIES[0] + 2, PENNIES[1] + 2
    start = ([0.8, 0.2], [0.6, 0.4])
    _, X, Y = bimatrix_trajectory(A, B, *start, 4000, adjusted=True)
    assert np.abs(X[-100:, 0] - 0.5).max() < 0.1 and np.abs(Y[-100:, 0] - 0.5).max() < 0.1
    _, X, Y = bimatrix_trajectory(A, B, *start, 4000, points=20000)
    assert np.abs(X[-2000:, 0] - 0.5).max() > 0.29


def test_mean_payoff_grows_at_twice_the_variance_in_common_interest_games():
    rng = np.random.default_rng(9)
    S = rng.normal(size=(4, 4))
    S = S + S.T
    x = rng.dirichlet(np.ones(4))
    f = S @ x
    dx = x * (f - x @ f)
    assert 2 * dx @ f == pytest.approx(2 * (x @ f**2 - (x @ f) ** 2))
    _, X = trajectory(S, x, 5)
    assert np.all(np.diff(np.einsum("ti,ij,tj->t", X, S, X)) > -1e-12)


def test_rescaled_field_is_divergence_free():
    rng = np.random.default_rng(1)
    for n, m in [(2, 2), (3, 2), (3, 4)]:
        A, B = rng.normal(size=(n, m)), rng.normal(size=(n, m))
        x, y = rng.dirichlet(np.full(n, 5)), rng.dirichlet(np.full(m, 5))
        assert abs(rescaled_divergence(A, B, x, y)) < 1e-2 * max(1.0, 1 / (np.prod(x) * np.prod(y)) * 1e-2)


# ----------------------------------------------------------------------
# Delay
# ----------------------------------------------------------------------
def test_general_formula_contains_the_snowdrift_result():
    for game in (EXAMPLES["chicken"], Game2x2(1, 0.7, 1.9, 0)):
        x = game.interior_equilibrium()
        assert critical_delay_of_mixture(game.matrix(), np.array([x, 1 - x])) == pytest.approx(game.critical_delay())


def test_closed_form_for_rps_matches_the_eigenvalues():
    for a, b in [(2, 1), (1.2, 1), (5, 0.5)]:
        assert critical_delay_of_mixture(rps(a, b), np.full(3, 1 / 3)) == pytest.approx(rps_critical_delay(a, b))
    assert rps_critical_delay(1, 1) is None


def test_delay_destabilises_rps_at_the_predicted_value():
    a, b = 2.0, 1.0
    tau_c = rps_critical_delay(a, b)
    amplitude = []
    for factor in (0.7, 1.3):
        tau = factor * tau_c
        _, X = delayed_trajectory(rps(a, b), [0.36, 0.33, 0.31], tau, 150, tau / 4)
        amplitude.append(late_amplitude(X[:, 0]))
    assert amplitude[0] < 1e-3
    assert amplitude[1] > 0.2
