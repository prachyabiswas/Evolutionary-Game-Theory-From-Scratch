"""Tests for fixation probabilities and times."""

import numpy as np
import pytest

from finite.chains import advantage, fermi_process, moran, payoffs
from finite.fixation import (
    absorption_times,
    constant_fitness,
    fixation_from,
    fixation_pair,
    invades_against_drift,
    is_ess_n,
    more_abundant,
    weak_selection_fixation,
)
from foundations.markov import birth_death_matrix

PD, CHICKEN = ((1, -0.3), (1.3, 0)), ((1, 0.5), (1.5, 0))
HUNT, HARMONY = ((1, -0.5), (0.5, 0)), ((1, 0.3), (0.7, 0))


def linear_solution(plus, minus):
    """Fixation probability and times from the linear system of the full chain."""
    P = birth_death_matrix(plus, minus)
    N = len(P) - 1
    Q = P[1:N, 1:N]
    I = np.eye(N - 1)
    phi = np.linalg.solve(I - Q, P[1:N, N])
    t = np.linalg.solve(I - Q, np.ones(N - 1))
    t_fix = np.linalg.solve(I - Q, phi) / phi
    return phi, t[0], t_fix[0]


def test_payoffs_exclude_self_interaction():
    pa, pb = payoffs(((1, 2), (3, 4)), 5)
    assert pa[1] == 2 and pb[4] == 3                       # a lone A meets only B, a lone B only A
    assert pa[3] == pytest.approx((2 * 1 + 2 * 2) / 4)


def test_formulas_agree_with_the_full_chain():
    for M in (PD, CHICKEN, HUNT, HARMONY):
        for process in (moran, fermi_process):
            plus, minus = process(M, 12, 1.5)
            phi, t, t_fix = linear_solution(plus, minus)
            assert np.allclose(fixation_from(plus, minus)[1:-1], phi)
            a, b, c = absorption_times(plus, minus)
            assert a == pytest.approx(t) and b == pytest.approx(t_fix)
            assert phi[0] * b + (1 - phi[0]) * c == pytest.approx(a)


def test_moran_with_exponential_fitness_and_fermi_fix_with_the_same_probability():
    for M in (PD, CHICKEN, HUNT):
        f1 = fixation_from(*moran(M, 20, 0.8))
        f2 = fixation_from(*fermi_process(M, 20, 0.8))
        assert np.allclose(f1, f2)
        assert fixation_pair(M, 20, 0.8)[0] == pytest.approx(f1[1])
        assert fixation_pair(M, 20, 0.8)[1] == pytest.approx(1 - f1[-2])


def test_constant_fitness():
    N, r = 15, 1.2
    M = ((1.2, 1.2), (1.0, 1.0))
    plus, minus = moran(M, N, 1.0, fitness="linear")
    assert fixation_from(plus, minus)[1] == pytest.approx(constant_fitness(r, N))
    assert constant_fitness(1.0, N) == pytest.approx(1 / N)
    assert constant_fitness(1.5, 1000) == pytest.approx(1 - 1 / 1.5)


def test_neutral_times():
    # a neutral mutant that takes over needs N (N - 1) steps on average
    N = 20
    plus, minus = moran(np.zeros((2, 2)), N, 0.0)
    assert absorption_times(plus, minus)[1] == pytest.approx(N * (N - 1))
    plus, minus = fermi_process(np.zeros((2, 2)), N, 0.0)
    assert absorption_times(plus, minus)[1] == pytest.approx(2 * (N - 1) ** 2)


def test_weak_selection_expansion():
    for M in (PD, CHICKEN, HUNT):
        exact = fixation_pair(M, 25, 1e-4)[0]
        assert (exact - 1 / 25) == pytest.approx(weak_selection_fixation(M, 25, 1e-4) - 1 / 25, rel=1e-2)


def test_one_third_law():
    # coordination game with unstable point x*: A beats drift iff x* < 1/3 (large N)
    for x_star in np.linspace(0.05, 0.95, 19):
        M = ((1 - x_star, 0), (0, x_star))
        assert invades_against_drift(M, 10**5) == (x_star < 1 / 3)
        assert more_abundant(M, 10**5) == (x_star < 1 / 2)


def test_comparison_of_fixation_probabilities_holds_for_every_intensity():
    rng = np.random.default_rng(0)
    for _ in range(100):
        M, N, beta = rng.normal(size=(2, 2)), int(rng.integers(3, 40)), 10 ** rng.uniform(-3, 0.5)
        a, b = fixation_pair(M, N, beta)
        assert (a > b) == more_abundant(M, N)
        assert np.log(b / a) == pytest.approx(-beta * advantage(M, N).sum(), abs=1e-8)


def test_ess_in_finite_populations():
    # defection is ESS_N in the Prisoner's Dilemma; in a tiny population even spite can invade
    assert is_ess_n(((0, -1), (1, 0)), 50, 0.1)
    spite = ((-1, -0.1), (-0.5, 0))          # A harms its co-player: -0.5 for the victim at a cost of 0.1
    assert not is_ess_n(spite, 3, 0.1)
    assert is_ess_n(spite, 50, 0.1)
