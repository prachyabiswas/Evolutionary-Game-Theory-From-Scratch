"""Checks for two-strategy games, ODE integrators and stability tools.

Run from the module folder:  python -m pytest tests
"""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from foundations.games import EXAMPLES, Game2x2  # noqa: E402
from foundations.odes import integrate, logistic_exact  # noqa: E402
from foundations.stability import (  # noqa: E402
    characteristic_coefficients,
    classify_2d,
    is_hyperbolic,
    numerical_jacobian,
    routh_hurwitz,
)


# ---------------------------------------------------------------- games
@pytest.mark.parametrize(
    "name, expected",
    [
        ("prisoners_dilemma", "Prisoner's Dilemma"),
        ("chicken", "Chicken (Snowdrift)"),
        ("stag_hunt", "Stag Hunt"),
        ("harmony", "Harmony"),
    ],
)
def test_classification(name, expected):
    assert EXAMPLES[name].classify() == expected


def test_interior_equilibrium_formula():
    g = EXAMPLES["chicken"]
    dg, dr = g.scaled_dilemmas()
    assert g.interior_equilibrium() == pytest.approx(dr / (dr - dg))
    assert g.replicator(g.interior_equilibrium()) == pytest.approx(0.0, abs=1e-12)


def test_stable_states_match_signs_of_slope():
    for g in EXAMPLES.values():
        for x in g.stable_states():
            slope = (g.replicator(x + 1e-6) - g.replicator(x - 1e-6)) / 2e-6
            if 0 < x < 1:
                assert slope < 0
        # the boundary rest points are stable exactly when the flow points inward
        if 0.0 in g.stable_states():
            assert g.replicator(1e-4) < 0
        if 1.0 in g.stable_states():
            assert g.replicator(1 - 1e-4) > 0


def test_critical_delay_closed_form():
    g = EXAMPLES["chicken"]
    dg, dr = g.scaled_dilemmas()
    closed = np.pi / (2 * (g.R - g.P)) * (1 / dg + 1 / abs(dr))
    assert g.critical_delay() == pytest.approx(closed)


def test_no_critical_delay_without_stable_interior_point():
    assert EXAMPLES["stag_hunt"].critical_delay() is None
    assert EXAMPLES["prisoners_dilemma"].critical_delay() is None


def test_donation_game_has_constant_payoff_difference():
    b, c = 3.0, 1.0
    donation = Game2x2(R=b - c, S=-c, T=b, P=0.0)
    assert np.allclose(donation.payoff_difference(np.linspace(0, 1, 11)), -c)


# ---------------------------------------------------------------- ODEs
def test_rk4_matches_logistic_solution():
    r, x0 = 1.5, 0.05
    t, X = integrate(lambda _t, x: r * x * (1 - x), x0, (0.0, 10.0), h=0.01)
    assert np.max(np.abs(X[:, 0] - logistic_exact(t, x0, r))) < 1e-9


@pytest.mark.parametrize("method, order", [("euler", 1), ("heun", 2), ("rk4", 4)])
def test_convergence_order(method, order):
    r, x0, T = 1.0, 0.1, 5.0

    def error(h):
        t, X = integrate(lambda _t, x: r * x * (1 - x), x0, (0.0, T), h, method)
        return abs(X[-1, 0] - logistic_exact(T, x0, r))

    observed = np.log2(error(0.02) / error(0.01))
    assert observed == pytest.approx(order, abs=0.25)


def test_integrate_ends_exactly_at_final_time():
    t, _ = integrate(lambda _t, x: -x, 1.0, (0.0, 1.0), h=0.3)
    assert t[-1] == pytest.approx(1.0)


# ---------------------------------------------------------------- stability
def rps_reduced(x):
    """Rock-Paper-Scissors replicator in (x1, x2), x3 = 1 - x1 - x2."""
    x1, x2 = x
    return np.array([x1 * (1 - x1 - 2 * x2), x2 * (2 * x1 + x2 - 1)])


def test_rps_jacobian_at_centre():
    J = numerical_jacobian(rps_reduced, [1 / 3, 1 / 3])
    assert J == pytest.approx(np.array([[-1 / 3, -2 / 3], [2 / 3, 1 / 3]]), abs=1e-8)
    assert np.trace(J) == pytest.approx(0.0, abs=1e-8)
    assert np.linalg.det(J) == pytest.approx(1 / 3)
    assert not is_hyperbolic(J)
    assert classify_2d(J) == "center (linear)"


@pytest.mark.parametrize(
    "J, label",
    [
        ([[1, 1], [4, 1]], "saddle"),
        ([[-1, 2], [-2, -1]], "stable spiral"),
        ([[-2, 0], [0, -1]], "stable node"),
        ([[1, -3], [3, 1]], "unstable spiral"),
    ],
)
def test_classify_2d(J, label):
    assert classify_2d(J) == label


def test_routh_hurwitz_against_roots():
    rng = np.random.default_rng(1)
    for _ in range(300):
        n = rng.integers(2, 5)
        J = rng.normal(size=(n, n))
        coeffs = characteristic_coefficients(J)
        stable = np.all(np.linalg.eigvals(J).real < 0)
        assert routh_hurwitz(coeffs) == stable


def test_routh_hurwitz_cubic_condition():
    # lambda^3 + a1 lambda^2 + a2 lambda + a3 is stable iff a1, a3 > 0 and a1 a2 > a3
    assert routh_hurwitz([3.0, 3.0, 1.0])          # (lambda + 1)^3
    assert not routh_hurwitz([1.0, 1.0, 2.0])      # a1 a2 < a3
