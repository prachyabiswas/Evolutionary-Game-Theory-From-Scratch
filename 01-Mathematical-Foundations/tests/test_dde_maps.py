"""Checks for delay differential equations and discrete-time maps."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from foundations.dde import late_amplitude, solve_dde  # noqa: E402
from foundations.games import EXAMPLES  # noqa: E402
from foundations.maps import (  # noqa: E402
    delayed_map_spectral_radius,
    discrete_replicator_step,
    kl_divergence,
    levin_may_bound,
    mwu_step,
    mwu_two_player,
)

# ---------------------------------------------------------------- DDEs


def test_dde_without_feedback_is_exact():
    # dx/dt = 1 regardless of the delay: x(t) = 1 + t
    t, X = solve_dde(lambda _t, x, xd: np.ones_like(x), 1.0, tau=1.0, t_end=5.0, h=0.01)
    assert X[:, 0] == pytest.approx(1.0 + t)


def test_method_of_steps_first_interval():
    # dx/dt = -x(t - 1) with history 1: on [0, 1] the solution is 1 - t
    t, X = solve_dde(lambda _t, x, xd: -xd, 1.0, tau=1.0, t_end=1.0, h=0.01)
    assert X[:, 0] == pytest.approx(1.0 - t, abs=1e-10)


@pytest.mark.parametrize("k_tau, grows", [(1.4, False), (1.75, True)])
def test_linear_dde_threshold_pi_over_two(k_tau, grows):
    tau = 1.0
    t, X = solve_dde(lambda _t, x, xd: -k_tau * xd, 1.0, tau=tau, t_end=80.0, h=0.01)
    early = np.abs(X[(t > 5) & (t < 15), 0]).max()
    late = np.abs(X[t > 70, 0]).max()
    assert (late > early) == grows


def test_delayed_snowdrift_hopf():
    g = EXAMPLES["chicken"]
    x_star, tau_c = g.interior_equilibrium(), g.critical_delay()

    def rhs(_t, x, xd):
        return x * (1 - x) * g.payoff_difference(xd)

    amps = {}
    for factor in (0.8, 1.2):
        t, X = solve_dde(rhs, x_star + 0.02, tau=round(factor * tau_c, 1), t_end=1500.0, h=0.05)
        amps[factor] = late_amplitude(X[:, 0])
    assert amps[0.8] < 1e-3      # perturbation dies out below the critical delay
    assert amps[1.2] > 0.05      # sustained oscillation (limit cycle) above it


# ---------------------------------------------------------------- maps


def test_mwu_is_replicator_to_first_order():
    rng = np.random.default_rng(0)
    x = rng.dirichlet(np.ones(4))
    f = rng.normal(size=4)
    eta = 1e-4
    euler = x + eta * x * (f - x @ f)
    assert mwu_step(x, f, eta) == pytest.approx(euler, abs=5 * eta**2)


def test_discrete_replicator_stays_on_simplex():
    A = np.array([[3.0, 1.0], [4.0, 2.0]])
    x = np.array([0.6, 0.4])
    for _ in range(50):
        x = discrete_replicator_step(x, A)
        assert x.sum() == pytest.approx(1.0)
        assert np.all(x >= 0)


def test_mwu_drifts_away_from_equilibrium_in_matching_pennies():
    A = np.array([[1.0, -1.0], [-1.0, 1.0]])
    xs, ys = mwu_two_player(A, -A, [0.6, 0.4], [0.5, 0.5], eta=0.1, steps=2000)
    p = np.array([0.5, 0.5])
    kl = np.array([kl_divergence(p, x) + kl_divergence(p, y) for x, y in zip(xs, ys)])
    assert np.all(np.diff(kl) >= -1e-12)   # never moves closer
    assert kl[-1] > 10 * kl[0]
    # the time average still approaches the mixed equilibrium
    assert xs.mean(axis=0) == pytest.approx(p, abs=0.05)


@pytest.mark.parametrize("d", [0, 1, 2, 3, 4, 6])
def test_levin_may_bound(d):
    k_max = levin_may_bound(d)
    assert delayed_map_spectral_radius(0.97 * k_max, d) < 1.0
    assert delayed_map_spectral_radius(1.03 * k_max, d) > 1.0


def test_kl_divergence_properties():
    p = np.array([0.2, 0.3, 0.5])
    assert kl_divergence(p, p) == pytest.approx(0.0)
    assert kl_divergence(p, np.array([0.4, 0.4, 0.2])) > 0
