"""Tests for mutation-selection balance, rare mutations, simulation and the diffusion limit."""

import numpy as np
import pytest

from finite.chains import fermi_process
from finite.diffusion import fixation_diffusion, langevin, lifetime_exponents
from finite.fixation import absorption_times, fixation_from, fixation_pair, more_abundant
from finite.mutation import (
    abundance,
    rare_mutation_chain,
    rare_mutation_distribution,
    repeated_pd_with_cost,
    stationary,
    three_strategy_stationary,
)
from finite.simulate import simulate
from foundations.markov import birth_death_matrix, stationary_distribution

PD, CHICKEN, HUNT = ((1, -0.3), (1.3, 0)), ((1, 0.5), (1.5, 0)), ((1, -0.5), (0.5, 0))


def test_stationary_distribution_matches_the_matrix_solution():
    for process in ("fermi", "moran"):
        psi = stationary(CHICKEN, 15, 1.0, 0.05, process)
        from finite.chains import moran
        rates = fermi_process if process == "fermi" else moran
        assert np.allclose(psi, stationary_distribution(birth_death_matrix(*rates(CHICKEN, 15, 1.0, 0.05))), atol=1e-8)


def test_abundance_condition_does_not_depend_on_the_mutation_rate():
    # a (N-2) + b N > c N + d (N-2) decides for all u and beta (two strategies, well-mixed)
    rng = np.random.default_rng(1)
    for _ in range(60):
        M, N = rng.normal(size=(2, 2)), int(rng.integers(4, 30))
        for u in (0.001, 0.1, 0.4):                 # below 1/2, so that offspring resemble their parent
            for process in ("fermi", "moran"):
                assert (abundance(M, N, 0.5, u, process) > 0.5) == more_abundant(M, N)


def test_rare_mutations_reproduce_the_two_strategy_limit():
    for M in (PD, HUNT):
        p = rare_mutation_distribution(M, 20, 0.7)
        a, b = fixation_pair(M, 20, 0.7)
        assert p[0] == pytest.approx(a / (a + b))
        assert abundance(M, 20, 0.7, 1e-7) == pytest.approx(p[0], abs=1e-3)


def test_simulation_agrees_with_theory():
    M, N, beta, u = CHICKEN, 20, 1.0, 0.02
    mean, _, _ = simulate(M, [10, 10], beta, u, steps=4_000_000, seed=1)
    assert mean[0] == pytest.approx(abundance(M, N, beta, u), abs=0.01)


def test_simulated_fixation_probability():
    wins = 0
    for seed in range(4000):
        _, _, final = simulate(PD, [1, 7], 0.5, 0.0, steps=3000, seed=seed)
        wins += final[0] == 8
    rho = fixation_from(*fermi_process(PD, 8, 0.5))[1]
    assert wins / 4000 == pytest.approx(rho, abs=3.5 * np.sqrt(rho * (1 - rho) / 4000))


def test_tit_for_tat_wins_in_finite_populations():
    # Imhof, Fudenberg & Nowak (2005): with a complexity cost the replicator equation ends in ALLD,
    # a finite population with rare mutations and weak selection is found most often at TFT
    A = repeated_pd_with_cost(10)
    assert A[0, 2] > A[2, 2] and A[1, 0] > A[0, 0] and A[1, 1] > A[2, 1]     # ALLC beats TFT, ALLD beats ALLC, ALLD stable
    p = rare_mutation_distribution(A, 100, 0.01)
    assert p[2] > 0.55 and p[2] > p[1] > p[0]
    assert rare_mutation_distribution(A, 500, 0.1)[1] > 0.99        # strong selection in a large population: ALLD
    P = rare_mutation_chain(A, 100, 0.01)
    assert np.allclose(P.sum(axis=1), 1)


def test_rare_mutation_limit_against_the_exact_three_strategy_chain():
    A = repeated_pd_with_cost(5)
    p = rare_mutation_distribution(A, 20, 0.05)
    assert np.abs(three_strategy_stationary(A, 20, 0.05, 1e-6) - p).max() < 1e-3
    exact = three_strategy_stationary(A, 20, 0.05, 0.02)
    mean, _, _ = simulate(A, [7, 7, 6], 0.05, 0.02, steps=8_000_000, seed=3)
    assert np.abs(mean - exact).max() < 0.02


def test_low_and_high_mutation_criteria_for_three_strategies():
    # Antal et al. (2009): for weak selection strategy k is above 1/n iff L_k + N u H_k > 0 (large N)
    A = np.array([[1, 0, 13], [0, 7, 8], [0, 9, 9.0]])
    n, N, beta = 3, 60, 1e-4
    L = np.array([np.mean([A[k, k] + A[k, i] - A[i, k] - A[i, i] for i in range(n)]) for k in range(n)])
    H = np.array([np.mean([[A[k, j] - A[i, j] for i in range(n)] for j in range(n)]) for k in range(n)])
    for u in (1e-4, 0.3):
        excess = three_strategy_stationary(A, N, beta, u) - 1 / n
        score = L + N * u * H
        big = np.abs(score) > 0.35 * np.abs(score).max()
        assert np.array_equal(np.sign(excess[big]), np.sign(score[big]))


def test_diffusion_formula_for_weak_and_strong_selection():
    N, x0 = 200, 0.3
    phi = fixation_from(*fermi_process(HUNT, N, 0.1))
    assert fixation_diffusion(HUNT, N, 0.1, x0) == pytest.approx(phi[int(x0 * N)], abs=0.02)
    assert fixation_diffusion(np.zeros((2, 2)), N, 1.0, x0) == pytest.approx(x0)


def test_langevin_paths_absorb_with_the_right_probability():
    _, X = langevin(HUNT, 100, 0.2, 0.4, 400, dt=0.05, runs=2000, seed=0)
    p = fixation_diffusion(HUNT, 100, 0.2, 0.4)
    done = (X[-1] == 0) | (X[-1] == 1)
    assert done.mean() > 0.95
    assert X[-1][done].mean() == pytest.approx(p, abs=0.05)


def test_lifetime_of_coexistence_grows_exponentially():
    M, beta = ((1, 0.4), (1.6, 0)), 1.0
    s0, s1 = lifetime_exponents(M, beta)
    assert s0 == pytest.approx(0.4**2 / 2) and s1 == pytest.approx(0.6**2 / 2)
    t = []
    for N in (200, 300, 400):
        plus, minus = fermi_process(M, N, beta)
        t.append(absorption_times(plus, minus)[0])                                     # dominated by the metastable state
        assert fixation_from(plus, minus)[N // 2] < 0.05                               # the end is all-B, S_0 < S_1
    slope = np.diff(np.log(t)) / 100
    assert slope[-1] == pytest.approx(min(s0, s1), rel=0.03)
