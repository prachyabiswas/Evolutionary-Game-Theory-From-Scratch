"""Tests for the replicator equation: field, invariances, rest points, folk theorem."""

import numpy as np
import pytest

from foundations.maps import kl_divergence
from replicator.core import jacobian, replicator_field, rest_points, tangent_eigenvalues, trajectory
from replicator.transforms import add_column_constants, recentre, recentred_state, to_lotka_volterra, zero_diagonal

#: interior attractor that is not an ESS, next to a pure ESS (Chapter 03)
ATTRACTOR = np.array([[0.0, 6.0, -4.0], [-3.0, 0.0, 5.0], [-1.0, 3.0, 0.0]])


def random_interior(rng, n):
    return rng.dirichlet(np.ones(n) * 2)


def test_faces_and_simplex_are_invariant():
    rng = np.random.default_rng(0)
    for _ in range(20):
        F = replicator_field(rng.normal(size=(4, 4)))
        x = random_interior(rng, 4)
        assert F(x).sum() == pytest.approx(0, abs=1e-12)
        x[1] = 0
        assert F(x / x.sum())[1] == 0.0


def test_log_ratio_rule():
    # d/dt ln(x_i / x_j) = f_i - f_j
    rng = np.random.default_rng(1)
    A = rng.normal(size=(3, 3))
    t, X = trajectory(A, random_interior(rng, 3), 2.0, points=20001)
    mid = 10000
    slope = (np.log(X[mid + 1, 0] / X[mid + 1, 2]) - np.log(X[mid - 1, 0] / X[mid - 1, 2])) / (t[mid + 1] - t[mid - 1])
    f = A @ X[mid]
    assert slope == pytest.approx(f[0] - f[2], abs=1e-6)


def test_adding_column_constants_changes_nothing():
    rng = np.random.default_rng(2)
    A = rng.normal(size=(4, 4))
    x = random_interior(rng, 4)
    assert np.allclose(replicator_field(A)(x), replicator_field(add_column_constants(A, rng.normal(size=4)))(x))
    assert np.allclose(np.diag(zero_diagonal(A)), 0)
    assert np.allclose(replicator_field(A)(x), replicator_field(zero_diagonal(A))(x))


def test_recentring_moves_the_rest_point_to_the_middle_and_keeps_orbits():
    A = np.array([[0, -1, 3.0], [2, 0, -1], [-2, 1, 0]])
    interior = [r for r in rest_points(A) if np.all(r.x > 0)][0].x
    c = 1 / interior
    B = recentre(A, c)
    centre = [r for r in rest_points(B) if np.all(r.x > 0)][0].x
    assert np.allclose(centre, 1 / 3)
    # the transformed velocity is parallel to the new field, with a positive factor
    rng = np.random.default_rng(3)
    for _ in range(10):
        x = random_interior(rng, 3)
        h = 1e-6
        y0, y1 = recentred_state(x, c), recentred_state(x + h * replicator_field(A)(x), c)
        v, w = (y1 - y0) / h, replicator_field(B)(y0)
        assert np.allclose(np.cross(v, w), 0, atol=1e-5)
        assert v @ w > 0


def test_lotka_volterra_equivalence():
    rng = np.random.default_rng(4)
    for _ in range(20):
        A = rng.normal(size=(4, 4))
        r, B = to_lotka_volterra(A)
        x = random_interior(rng, 4)
        dx = replicator_field(A)(x)
        y = x[:-1] / x[-1]
        dy = dx[:-1] / x[-1] - x[:-1] * dx[-1] / x[-1] ** 2       # quotient rule
        assert np.allclose(dy, x[-1] * y * (r + B @ y))           # same up to the speed x_n


def test_jacobian_matches_finite_differences():
    rng = np.random.default_rng(5)
    A, x, h = rng.normal(size=(4, 4)), random_interior(rng, 4), 1e-6
    # differentiate x_i ((A x)_i - x^T A x) in all four coordinates
    F = replicator_field(A)
    num = np.array([(F(x + h * e) - F(x - h * e)) / (2 * h) for e in np.eye(4)]).T
    assert np.allclose(jacobian(A, x), num, atol=1e-6)


# ----------------------------------------------------------------------
# Folk theorem
# ----------------------------------------------------------------------
def test_equilibria_are_rest_points_and_stable_rest_points_are_equilibria():
    rng = np.random.default_rng(6)
    for _ in range(100):
        A = rng.normal(size=(3, 3))
        for r in rest_points(A):
            assert np.allclose(replicator_field(A)(r.x), 0, atol=1e-9)
            if r.stability == "stable":
                assert r.nash


def test_strict_equilibria_are_stable():
    rng = np.random.default_rng(7)
    for _ in range(100):
        A = rng.normal(size=(4, 4))
        for i in range(4):
            if A[i, i] > np.delete(A[:, i], i).max():
                assert tangent_eigenvalues(A, np.eye(4)[i]).real.max() < 0


def test_interior_attractor_that_is_not_an_ess():
    centre = np.full(3, 1 / 3)
    ev = tangent_eigenvalues(ATTRACTOR, centre)
    assert np.allclose(sorted(ev.imag), [-np.sqrt(2) / 3, np.sqrt(2) / 3])
    assert np.allclose(ev.real, -1 / 3)
    # strategy 1 is a strict equilibrium, so the centre cannot be an ESS (support theorem)
    assert ATTRACTOR[0, 0] > ATTRACTOR[1:, 0].max()
    z = np.array([1.0, 0.5, -1.5])
    values = [z @ ATTRACTOR @ z for z in np.array([[1, -1, 0], [1, 0, -1], [0, 1, -1]], dtype=float)]
    assert max(values) > 0
    # both states attract: two starts, two outcomes
    _, X = trajectory(ATTRACTOR, [0.35, 0.33, 0.32], 60)
    assert np.allclose(X[-1], centre, atol=1e-4)
    _, X = trajectory(ATTRACTOR, [0.9, 0.05, 0.05], 60)
    assert X[-1, 0] > 0.999


def test_ess_is_approached_with_falling_relative_entropy():
    A = np.array([[0, -1, 2.0], [2, 0, -1], [-1, 2, 0]])
    _, X = trajectory(A, [0.7, 0.2, 0.1], 30)
    D = [kl_divergence(np.full(3, 1 / 3), x) for x in X]
    assert np.all(np.diff(D) < 1e-12) and D[-1] < 1e-4


def test_strictly_dominated_strategies_vanish():
    rng = np.random.default_rng(8)
    A = np.vstack([rng.normal(size=(3, 4)), np.zeros((1, 4))])
    A[3] = 0.5 * A[0] + 0.5 * A[1] - 0.2          # dominated by a mixture only
    _, X = trajectory(A, np.full(4, 0.25), 200)
    assert X[-1, 3] < 1e-6


def test_time_averages_converge_to_the_interior_equilibrium():
    A = np.array([[0, -1, 1.0], [1, 0, -1], [-1, 1, 0]])         # closed orbits
    _, X = trajectory(A, [0.6, 0.3, 0.1], 400, points=40001)
    assert np.allclose(X.mean(axis=0), 1 / 3, atol=5e-3)
    assert np.abs(X[-1] - 1 / 3).max() > 0.01                    # the state itself does not converge
