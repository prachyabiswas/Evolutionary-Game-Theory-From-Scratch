"""Tests for environmental feedback games (feedback.py) and games on graphs (graphs.py)."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from foundations.feedback import (  # noqa: E402
    EnvironmentalGame,
    tilman_eps_crit,
    tilman_interior,
    tilman_rhs,
    weitz_interior,
    weitz_invariant,
    weitz_logit_rhs,
    weitz_rhs,
)
from foundations.graphs import (  # noqa: E402
    coalescence_times,
    complete_graph,
    critical_benefit_cost,
    cycle_graph,
    double_star,
    path_graph,
    simpson_degree,
    star_graph,
    stars_on_complete_hubs,
    step_matrix,
    transitive_benefit_cost,
)
from foundations.odes import integrate  # noqa: E402
from foundations.stability import numerical_jacobian  # noqa: E402


def logit(p):
    p = np.asarray(p, dtype=float)
    return np.log(p / (1 - p))


# ----------------------------------------------------------------------
# Weitz et al. (2016)
# ----------------------------------------------------------------------
WEITZ = EnvironmentalGame.weitz_symmetric(R=3, S=0, T=5, P=1)
STABLE_ASYM = EnvironmentalGame(R0=3.5, S0=1, T0=2, P0=0.05, R1=4, S1=1, T1=7, P1=2)
CYCLING_ASYM = EnvironmentalGame(R0=3.5, S0=1, T0=2, P0=0.05, R1=4, S1=1, T1=4.5, P1=2)


def test_symmetric_feedback_game_interior_point():
    assert weitz_interior(2.0) == (pytest.approx(1 / 3), 0.5)
    assert weitz_interior(2.0, WEITZ) == (pytest.approx(1 / 3), pytest.approx(0.5))
    assert np.allclose(weitz_rhs(WEITZ, 2.0, 0.1)(0, np.array([1 / 3, 0.5])), 0)


@pytest.mark.parametrize("R, S, T, P", [(3, 0, 5, 1), (3, 0, 4, 1)])  # b != 0 and b = 0
def test_constant_of_motion_is_conserved(R, S, T, P):
    game = EnvironmentalGame.weitz_symmetric(R, S, T, P)
    H = weitz_invariant(R, S, T, P, theta=2.0, eps=0.1)
    t, X = integrate(weitz_rhs(game, 2.0, 0.1), np.array([0.5, 0.4]), (0, 20), 0.002, "rk4")
    assert np.ptp(H(X[:, 0], X[:, 1])) < 1e-8
    assert np.ptp(X[:, 0]) > 0.3  # it does oscillate


def test_weitz_cycle_condition():
    assert not WEITZ.weitz_cycle_condition()  # equality: neutral cycles
    assert not STABLE_ASYM.weitz_cycle_condition()
    assert CYCLING_ASYM.weitz_cycle_condition()


def test_asymmetric_game_settles_at_interior_point():
    t, W = integrate(weitz_logit_rhs(STABLE_ASYM, 2.0, 0.1), logit([0.4, 0.45]), (0, 200), 0.01, "rk4")
    assert np.allclose(W[-1], logit(weitz_interior(2.0, STABLE_ASYM)), atol=1e-6)


def test_asymmetric_game_approaches_heteroclinic_cycle():
    t, W = integrate(weitz_logit_rhs(CYCLING_ASYM, 2.0, 0.1), logit([0.4, 0.45]), (0, 300), 0.01, "rk4")
    early = np.abs(W[t <= 50, 0]).max()
    late = np.abs(W[t > 150, 0]).max()
    assert late > 2 * early  # excursions towards the boundary keep growing


# ----------------------------------------------------------------------
# Tilman, Plotkin & Akcay (2020), decaying resource
# ----------------------------------------------------------------------
TILMAN = EnvironmentalGame(R0=2, S0=1, T0=0, P0=0, R1=3, S1=0, T1=4, P1=2)


def test_incentives_and_equilibria():
    inc = TILMAN.incentives()
    assert inc == {"Delta1_L": 1, "Delta1_H": 2, "delta0_L": 2, "delta0_H": 1}
    assert inc["Delta1_H"] + inc["delta0_L"] > 0
    assert inc["Delta1_H"] * inc["delta0_L"] > inc["Delta1_L"] * inc["delta0_H"]
    assert tilman_interior(TILMAN) == [pytest.approx(0.5)]
    assert tilman_eps_crit(TILMAN, 0.5) == pytest.approx(0.25, abs=1e-6)


@pytest.mark.parametrize("eps, sign", [(0.2, +1), (0.3, -1)])
def test_trace_changes_sign_at_eps_crit(eps, sign):
    J = numerical_jacobian(lambda z: tilman_rhs(TILMAN, eps)(0, z), np.array([0.5, 0.5]))
    assert np.sign(np.trace(J)) == sign
    assert np.trace(J) == pytest.approx(0.25 - eps, abs=1e-6)
    assert np.linalg.det(J) == pytest.approx(eps / 2, abs=1e-6)


def test_limit_cycle_below_and_focus_above_eps_crit():
    t, X = integrate(tilman_rhs(TILMAN, 0.1), np.array([0.3, 0.6]), (0, 300), 0.02, "rk4")
    assert np.ptp(X[t > 200, 0]) > 0.5
    t, X = integrate(tilman_rhs(TILMAN, 0.4), np.array([0.3, 0.6]), (0, 300), 0.02, "rk4")
    assert np.allclose(X[-1], [0.5, 0.5], atol=1e-6)


# ----------------------------------------------------------------------
# Allen et al. (2017): games on graphs
# ----------------------------------------------------------------------
def test_coalescence_times_on_complete_graph():
    N = 6
    tau = coalescence_times(complete_graph(N))
    assert np.allclose(np.diag(tau), 0)
    assert np.allclose(tau, tau.T)
    off = tau[~np.eye(N, dtype=bool)]
    assert np.allclose(off, N - 1)  # tau = 1 + (N-2)/(N-1) tau


def test_coalescence_equations_are_satisfied():
    W = double_star(4)
    P, tau = step_matrix(W), coalescence_times(W)
    N = len(W)
    for i in range(N):
        for j in range(N):
            if i != j:
                rhs = 1 + 0.5 * (P[i] @ tau[:, j] + P[j] @ tau[i, :])
                assert tau[i, j] == pytest.approx(rhs)


def test_small_graphs_from_the_paper():
    assert critical_benefit_cost(complete_graph(3)) == pytest.approx(-2)
    assert critical_benefit_cost(path_graph(3)) == np.inf
    assert critical_benefit_cost(star_graph(8)) == np.inf


def test_size_four_graphs_only_path_is_positive():
    def graph(edges):
        W = np.zeros((4, 4))
        for a, b in edges:
            W[a, b] = W[b, a] = 1
        return W

    values = {
        "path": critical_benefit_cost(graph([(0, 1), (1, 2), (2, 3)])),
        "star": critical_benefit_cost(graph([(0, 1), (0, 2), (0, 3)])),
        "cycle": critical_benefit_cost(graph([(0, 1), (1, 2), (2, 3), (3, 0)])),
        "paw": critical_benefit_cost(graph([(0, 1), (1, 2), (2, 0), (2, 3)])),
        "diamond": critical_benefit_cost(graph([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])),
        "complete": critical_benefit_cost(complete_graph(4)),
    }
    assert values["path"] == pytest.approx(4.0)
    assert values["star"] == values["cycle"] == np.inf
    assert all(values[k] < 0 for k in ("paw", "diamond", "complete"))


@pytest.mark.parametrize("N", [6, 10, 20])
def test_cycle_matches_transitive_formula(N):
    W = cycle_graph(N)
    assert simpson_degree(W) == pytest.approx(2)
    assert critical_benefit_cost(W) == pytest.approx(transitive_benefit_cost(N, 2))
    assert critical_benefit_cost(complete_graph(N)) == pytest.approx(-(N - 1))


def test_joined_stars_approach_the_paper_limits():
    two = [critical_benefit_cost(double_star(L)) for L in (10, 20, 40)]
    assert two[0] > two[1] > two[2] > 2.5
    assert two[2] == pytest.approx(2.5, abs=0.05)
    m = 3
    many = [critical_benefit_cost(stars_on_complete_hubs(m, L)) for L in (10, 20, 40)]
    limit = (3 * m - 1) / (2 * m - 2)
    assert many[0] > many[1] > many[2] > limit
    assert many[2] == pytest.approx(limit, abs=0.1)
