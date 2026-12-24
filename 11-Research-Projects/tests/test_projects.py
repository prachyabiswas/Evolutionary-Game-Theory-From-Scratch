"""Checks of the results quoted in the Module 11 notes."""

import pathlib
import sys

import numpy as np
import pytest

MODULE = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(MODULE / "src")] + [str(p) for p in sorted(MODULE.parent.glob("[01][0-9]-*/src")) if p.parent != MODULE]

from foundations.games import Game2x2  # noqa: E402
from projects import delay, exploration, reproduce, rules, stats  # noqa: E402

SNOW = Game2x2(R=2, S=1, T=3, P=0)                       # x* = 1/2


# --- statistics (Chapter 01) -----------------------------------------------------------------------

def autoregressive(a, runs, n, seed):
    noise = np.random.default_rng(seed).normal(size=(runs, n))
    x = np.zeros((runs, n))
    for t in range(1, n):
        x[:, t] = a * x[:, t - 1] + noise[:, t]
    return x


def test_autocorrelation_time_of_known_series():
    x = autoregressive(0.9, 20, 20_000, 1)
    assert np.mean([stats.autocorrelation_time(v) for v in x]) == pytest.approx(1.9 / 0.1, rel=0.05)
    white = np.random.default_rng(2).normal(size=(20, 5000))
    assert np.mean([stats.autocorrelation_time(v) for v in white]) == pytest.approx(1, abs=0.1)


def test_intervals_with_and_without_correlation():
    x = autoregressive(0.9, 200, 4000, 3)
    inside = np.mean([abs(m) <= h for m, h in (stats.mean_ci(v) for v in x)])
    naive = np.mean([abs(v.mean()) <= 1.96 * v.std() / np.sqrt(len(v)) for v in x])
    assert inside > 0.9 and naive < 0.45


def test_warm_up_removes_the_transient():
    rng = np.random.default_rng(4)
    t = np.arange(5000)
    cut = [stats.warm_up(np.exp(-t / 100) + 0.05 * rng.normal(size=5000)) for _ in range(20)]
    assert 250 <= np.median(cut) <= 700
    assert np.median([stats.warm_up(rng.normal(size=5000)) for _ in range(20)]) < 1000


def test_replicates_bootstrap_and_exponent():
    v = np.random.default_rng(5).normal(3, 1, 40)
    m, h = stats.replicate_ci(v)
    low, high = stats.bootstrap_ci(v)
    assert m == pytest.approx(v.mean()) and high - low == pytest.approx(2 * h, rel=0.15)
    slope, error = stats.exponent([10, 20, 40, 80], [3 * n**-0.5 for n in (10, 20, 40, 80)])
    assert slope == pytest.approx(-0.5) and error < 1e-9


# --- reproductions (Chapter 02) --------------------------------------------------------------------

EXACT = [e for e in reproduce.ENTRIES if e.kind == "exact"]


@pytest.mark.parametrize("entry", EXACT, ids=lambda e: f"{e.source}: {e.claim}"[:60])
def test_published_results(entry):
    value, agrees = entry.run()
    if entry.source == "paper 22":                       # the known exception: pair approximation
        assert not agrees and value == pytest.approx(3 + np.sqrt(6), abs=1e-6)
    else:
        assert agrees, f"{value} instead of {entry.published}"


# --- project A (Chapter 03) ------------------------------------------------------------------------

@pytest.mark.parametrize("rule", rules.RULES)
def test_equations_of_the_mixed_population(rule):
    for dg, dr in ((0.5, -0.5), (0.4, -1.0)):
        simulated = rules.cooperation(rule, dg, dr, fixed=False, L=60, sweeps=1500, keep=1000, seed=1)
        assert simulated == pytest.approx(rules.mixed_state(rule, dg, dr), abs=0.01)


def test_softmax_learning_is_the_ising_model():
    share = rules.cooperation("learning", -0.5, 0.5, K=0.1, L=60, sweeps=1500, keep=1200, start=1.0)
    assert rules.ising_share(0.5, 0.1) == pytest.approx(0.98981, abs=1e-5)
    assert share == pytest.approx(rules.ising_share(0.5, 0.1), abs=0.002)
    critical = 8 * 0.1 * np.log(1 + np.sqrt(2)) / 2
    assert rules.ising_share(critical - 1e-6, 0.1) == 0.5 and rules.ising_share(critical + 1e-3, 0.1) > 0.7


@pytest.mark.parametrize("rule", ["aspiration", "learning"])
def test_self_referential_rules_ignore_structure_when_noise_is_strong(rule):
    theory = rules.weak_selection(rule, 0.5, 0.5, 3.0)
    lattice = rules.cooperation(rule, 0.5, 0.5, True, K=3.0, L=60, sweeps=1500, keep=1400)
    assert rules.mixed_state(rule, 0.5, 0.5, K=3.0) == pytest.approx(theory, abs=1e-3)
    assert lattice == pytest.approx(theory, abs=3e-3)


@pytest.mark.parametrize("rule", ["aspiration", "learning"])
def test_strong_noise_formula_is_exact_on_irregular_graphs(rule):
    star = np.zeros((6, 6))
    star[0, 1:] = star[1:, 0] = 1
    ring = np.roll(np.eye(6), 1, axis=0) + np.roll(np.eye(6), -1, axis=0)
    for graph in (star, ring, 1 - np.eye(6)):
        shares = rules.exact_shares(rule, graph, 0.4, 0.8, K=100.0)
        assert np.allclose(shares, rules.weak_selection(rule, 0.4, 0.8, 100.0), atol=2e-6)
    strong = rules.exact_shares("aspiration", star, 0.4, 0.8, K=0.1)
    assert strong[1] - strong[0] > 0.2                       # with little noise the hub and the leaves differ


def test_imitation_needs_a_harmless_dilemma_on_the_lattice():
    assert rules.cooperation("imitation", 0.1, 0.1, L=40, sweeps=1000) == 0
    assert rules.cooperation("imitation", -0.8, 0.9, L=40, sweeps=1000) == 1
    assert rules.mixed_state("imitation", -0.8, 0.9) < 1e-6


# --- project B (Chapter 04) ------------------------------------------------------------------------

def test_critical_delay_and_variance_formula():
    x, a, b = delay.feedback(SNOW, 1.0)
    assert (x, a, b) == (0.5, 0.25, 0)
    assert delay.critical_delay(a) == pytest.approx(2 * np.pi)
    assert delay.predicted_variance(SNOW, 1.0, 0.0, 100) == pytest.approx(0.005)
    for tau in (1.0, 4.0):
        assert delay.noise_gain(a, tau) == pytest.approx((1 + np.sin(a * tau)) / (a * np.cos(a * tau)))
        assert delay.noise_gain(a, tau, 1e-9) == pytest.approx(delay.noise_gain(a, tau))
        assert delay.noise_gain(0.25, tau, 0.25 - 1e-7) == pytest.approx(delay.noise_gain(0.25, tau, 0.25), rel=1e-5)


def test_variance_against_simulation():
    v = np.mean([delay.population(SNOW, 1.0, 3.0, 400, 6000, seed=s)[0][500:].var() for s in range(8)])
    assert v == pytest.approx(delay.predicted_variance(SNOW, 1.0, 3.0, 400), rel=0.06)


def test_cycle_solves_the_delay_equation():
    tau = 1.5 * 2 * np.pi
    t, x = delay.cycle(SNOW, 1.0, tau, points=4001)
    assert x.min() == pytest.approx(0.0549, abs=1e-4) and x[-1] == pytest.approx(x[0], abs=1e-6)
    past = np.roll(x[:-1], 1000)                         # the period is 4 tau
    speed = x[:-1] * (1 - x[:-1]) * np.tanh((1 - 2 * past) / 2)
    assert np.allclose(np.gradient(x, t)[5:-5], speed[5:-4], atol=1e-4)
    assert np.all(delay.cycle(SNOW, 1.0, 6.0)[1] == 0.5)


def test_lifetimes_without_delay_agree_with_the_exact_chain():
    for N in (10, 20):
        v = delay.lifetimes(SNOW, 1.0, 0.0, N, 4000, seed=9)
        assert abs(v.mean() - delay.exact_lifetime(SNOW, 1.0, N)) < 4 * v.std() / np.sqrt(len(v))


def test_exact_lifetime_stays_accurate_when_it_is_huge():
    N, half = 160, 80                                    # symmetric game: fold the chain at its middle
    x = np.arange(N + 1) / N
    p = 1 / (1 + np.exp(-(1 - 2 * x)))
    meet = x * (1 - x) * N / (N - 1)
    step = 1 / meet[half]
    total = step
    for i in range(half - 1, 0, -1):
        step = (1 + meet[i] * p[i] * step) / (meet[i] * (1 - p[i]))
        total += step
    assert delay.exact_lifetime(SNOW, 1.0, N) == pytest.approx(total / N, rel=1e-10)


def test_old_news_shortens_coexistence():
    lives = [delay.lifetimes(SNOW, 1.0, tau, 20, 1000, seed=5).mean() for tau in (0.0, 4.0, 8.0)]
    assert lives[0] > 4 * lives[1] > 6 * lives[2]


# --- project C (Chapter 05) ------------------------------------------------------------------------

def test_optional_dilemma_and_control():
    A = exploration.dilemma(1.3)
    assert A.shape == (3, 3) and np.all(A[2] == 0.3) and np.all(A[:, 2] == 0.3)
    B = exploration.dilemma(1.3, third="defector")
    assert np.array_equal(B[1], B[2]) and np.array_equal(B[:, 1], B[:, 2])
    assert exploration.dilemma(1.3, third=None).shape == (2, 2)
    x = np.array([0.2, 0.3, 0.5])
    assert exploration.mean_dynamics(A, 0.1)(x).sum() == pytest.approx(0, abs=1e-12)
    assert np.allclose(exploration.expected_payoffs(1.3, x), [0.2 + 0.15, 0.26 + 0.15, 0.3])


def test_freedom_helps_on_the_lattice_but_not_in_a_mixed_population():
    lattice = {k: exploration.late_mean(exploration.lattice(1.3, 0.1, third=k, L=60, sweeps=1000, seed=1))[0] for k in ("loner", "defector")}
    mixed = {k: exploration.late_mean(exploration.mixed_population(1.3, 0.1, third=k, t_end=500, points=501))[0] for k in ("loner", "defector")}
    assert lattice["loner"] > 0.15 > 0.06 > lattice["defector"]
    assert mixed["loner"] == pytest.approx(mixed["defector"], abs=0.02)


def test_freedom_helps_on_a_ring():
    N = 3000
    ring = (np.arange(0, 2 * N + 1, 2), np.array([[(i + 1) % N, (i - 1) % N] for i in range(N)]).ravel())
    share = {k: exploration.late_mean(exploration.lattice(1.3, 0.01, third=k, graph=ring, sweeps=1500, seed=1))[0] for k in ("loner", "defector")}
    assert share["loner"] > 0.2 > 0.02 > share["defector"]


def test_mixed_population_without_exploration_ends_with_loners():
    assert exploration.mixed_population(1.3, 0.0)[-1, 2] > 0.99
