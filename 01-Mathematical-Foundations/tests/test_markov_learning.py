"""Checks for Markov chains, switching rules and learning tools."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from foundations.games import EXAMPLES, Game2x2  # noqa: E402
from foundations.learning import (  # noqa: E402
    faq_rhs,
    gibbs_entropy,
    hoeffding_samples,
    inequity_averse_game,
    regularised_objective,
    softmax,
)
from foundations.markov import (  # noqa: E402
    MEMORY_ONE,
    aspiration_rates,
    birth_death_matrix,
    birth_death_stationary,
    fermi,
    fixation_probability,
    memory_one_payoffs,
    pairwise_comparison_rates,
    stationary_distribution,
)
from foundations.odes import integrate  # noqa: E402

PD = Game2x2(R=3.0, S=0.0, T=5.0, P=1.0)


# ---------------------------------------------------------------- Markov chains
def test_stationary_distribution_two_state():
    a, b = 0.1, 0.3
    P = np.array([[1 - a, a], [b, 1 - b]])
    assert stationary_distribution(P) == pytest.approx([b / (a + b), a / (a + b)])


def test_neutral_fixation_is_one_over_n():
    N = 25
    t = np.full(N + 1, 0.2)
    assert fixation_probability(t, t) == pytest.approx(1 / N)


def test_constant_fitness_fixation_formula():
    # Moran-like chain with gamma = 1 / r gives (1 - 1/r) / (1 - 1/r^N)
    N, r = 20, 1.1
    t_plus = np.full(N + 1, r)
    t_minus = np.ones(N + 1)
    expected = (1 - 1 / r) / (1 - r ** (-N))
    assert fixation_probability(t_plus, t_minus) == pytest.approx(expected)


def test_birth_death_stationary_matches_matrix_method():
    game = EXAMPLES["chicken"]
    t_plus, t_minus = aspiration_rates(game, N=30, omega=2.0, aspiration=0.5)
    psi = birth_death_stationary(t_plus, t_minus)
    pi = stationary_distribution(birth_death_matrix(t_plus, t_minus))
    assert psi == pytest.approx(pi, abs=1e-10)


def test_aspiration_condition_two_player_games():
    # Du et al. (2014), d = 2: C is favoured under weak selection iff R + S > T + P
    for game in EXAMPLES.values():
        t_plus, t_minus = aspiration_rates(game, N=40, omega=0.05, aspiration=0.7)
        psi = birth_death_stationary(t_plus, t_minus)
        mean_c = psi @ (np.arange(41) / 40)
        assert (mean_c > 0.5) == (game.R + game.S > game.T + game.P)


def test_fermi_rule_limits():
    assert fermi(0.0, 0.5) == pytest.approx(0.5)
    assert fermi(10.0, 0.01) == pytest.approx(1.0)
    assert fermi(1.0, 0.5) + fermi(-1.0, 0.5) == pytest.approx(1.0)


def test_pairwise_comparison_mean_field_is_tanh():
    game, N, K = EXAMPLES["chicken"], 200, 0.4
    t_plus, t_minus = pairwise_comparison_rates(game, N, K)
    i = np.arange(N + 1)
    f_c = (game.R * (i - 1) + game.S * (N - i)) / (N - 1)
    f_d = (game.T * i + game.P * (N - i - 1)) / (N - 1)
    drift = i * (N - i) / (N * (N - 1)) * np.tanh((f_c - f_d) / (2 * K))
    assert (t_plus - t_minus)[1:-1] == pytest.approx(drift[1:-1])


def test_memory_one_payoffs():
    pay, _, coop, _ = memory_one_payoffs(MEMORY_ONE["ALLD"], MEMORY_ONE["ALLD"], PD, error=0.0 + 1e-9)
    assert pay == pytest.approx(PD.P, abs=1e-6)
    _, _, coop_wsls, _ = memory_one_payoffs(MEMORY_ONE["WSLS"], MEMORY_ONE["WSLS"], PD, error=0.01)
    _, _, coop_tft, _ = memory_one_payoffs(MEMORY_ONE["TFT"], MEMORY_ONE["TFT"], PD, error=0.01)
    assert coop_wsls > 0.95          # WSLS recovers from errors
    assert coop_tft == pytest.approx(0.5, abs=0.01)  # TFT echoes errors forever


# ---------------------------------------------------------------- learning
def test_softmax_maximises_regularised_payoff():
    rng = np.random.default_rng(3)
    y, beta = rng.normal(size=4), 2.0
    best = regularised_objective(softmax(y, beta), y, beta)
    for _ in range(500):
        x = rng.dirichlet(np.ones(4))
        assert regularised_objective(x, y, beta) <= best + 1e-12


def test_gibbs_entropy_bounds():
    assert gibbs_entropy([1.0, 0.0, 0.0]) == pytest.approx(0.0)
    assert gibbs_entropy(np.full(5, 0.2)) == pytest.approx(np.log(5))


def test_faq_rest_point_is_softmax_of_payoffs():
    # Against a fixed co-player, Boltzmann Q-learning settles at softmax(payoffs / tau)
    A = np.array([[3.0, 0.0], [5.0, 1.0]])
    y_fixed = np.array([0.7, 0.3])
    tau = 0.8
    rhs = faq_rhs(A, np.zeros((2, 2)), alpha=1.0, temperature=tau)

    def only_x(_t, x):
        return rhs(_t, np.concatenate([x, y_fixed]))[:2]

    _, X = integrate(only_x, [0.5, 0.5], (0.0, 60.0), h=0.01)
    assert X[-1] == pytest.approx(softmax(A @ y_fixed, 1 / tau), abs=1e-6)


def test_inequity_aversion_can_remove_greed():
    g = inequity_averse_game(PD, envy=0.0, guilt=0.6)
    assert PD.classify() == "Prisoner's Dilemma"
    assert g.dg < 0 and g.classify() == "Stag Hunt"


def test_hoeffding_sample_size():
    n = hoeffding_samples(epsilon=0.05, delta=0.05, n_entries=18)
    assert (1 - 2 * np.exp(-2 * 0.05**2 * n)) ** 18 >= 0.95
    assert (1 - 2 * np.exp(-2 * 0.05**2 * (n - 1))) ** 18 < 0.95
