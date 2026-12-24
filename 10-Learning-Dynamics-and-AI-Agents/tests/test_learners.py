"""Checks of the results stated in the Module 10 notes."""

import numpy as np
import pytest

from foundations.games import Game2x2
from foundations.learning import softmax
from learners import bandits, empirical, hedge, hybrid, mutation, social, temporal

STAG = np.array([[3.0, 0.0], [2.0, 1.0]])
SNOW = np.array([[2.0, 1.0], [3.0, 0.0]])
DONATION = np.array([[2.0, -1.0], [3.0, 0.0]])
PENNIES = np.array([[1.0, -1.0], [-1.0, 1.0]])


# --- mutation --------------------------------------------------------------------------------------

def test_cubic_equals_the_velocity_and_the_published_rest_points():
    for A in (STAG, SNOW, DONATION):
        for q, mu in ((1.0, 0.0), (0.9, 0.05), (0.7, 0.2)):
            v = mutation.velocity([0.37, 0.63], A, mutation.uniform_errors(2, q), mu)
            assert v.sum() == pytest.approx(0, abs=1e-12)
            assert v[0] == pytest.approx(np.polyval(mutation.two_strategy_polynomial(A, q, mu), 0.37))
    q, mu = 0.95, 0.02
    root = np.sqrt(4 * q * q - 4 * mu - 3)
    x = [p for p, _ in mutation.two_strategy_rest_points(STAG, q, mu)]
    assert x == pytest.approx([(2 * q - 1 - root) / 2, 0.5, (2 * q - 1 + root) / 2])
    below, above = np.sqrt(3) / 2 - 1e-3, np.sqrt(3) / 2 + 1e-3
    assert [len(mutation.two_strategy_rest_points(STAG, v)) for v in (below, above)] == [1, 3]


def test_rare_strategies_sit_at_inflow_over_disadvantage():
    for mu in (1e-4, 1e-3):
        x = mutation.two_strategy_rest_points(DONATION, 1.0, mu)[0][0]
        assert x == pytest.approx((1 + 2 * mu - np.sqrt(1 + 4 * mu * mu)) / 2)
        assert mutation.rare_level(DONATION, 1, None, mu)[0] == pytest.approx(x, rel=3 * mu)
    levels = [mutation.two_strategy_rest_points(DONATION + add, 0.99)[0][0] for add in (1, 5, 20)]
    assert levels == pytest.approx([0.0103, 0.0493, 0.1661], abs=1e-4)      # errors at birth: the zero of payoffs matters


def test_cyclic_competition_settles_above_the_threshold():
    win, loss = 1.0, 1.9
    A = np.array([[0, -loss, win], [win, 0, -loss], [-loss, win, 0]])
    mu = mutation.cyclic_threshold(win, loss)
    assert mu == pytest.approx(0.05)
    x, h = np.full(3, 1 / 3), 1e-6
    J = np.array([(mutation.velocity(x + h * e, A, None, mu) - mutation.velocity(x - h * e, A, None, mu)) / (2 * h)
                  for e in np.eye(3)]).T
    complex_pair = [v for v in np.linalg.eigvals(J) if abs(v.imag) > 1e-6]
    assert [v.real for v in complex_pair] == pytest.approx([0, 0], abs=1e-8)
    spans = [np.ptp(mutation.trajectory(A, [0.4, 0.3, 0.3], 400, None, m)[1][-100:, 0]) for m in (0.8 * mu, 1.2 * mu)]
    assert spans[0] > 0.2 and spans[1] < 1e-3


def test_potentials_grow_with_mutation():
    rng = np.random.default_rng(0)
    M = rng.random((4, 4))
    A, mu = M + M.T, 0.03
    _, X = mutation.trajectory(A, [0.7, 0.1, 0.1, 0.1], 30, None, mu)
    assert np.all(np.diff([mutation.potential(x, A, mu) for x in X]) > -1e-9)
    rps = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], dtype=float)
    _, X = mutation.trajectory(rps, [0.8, 0.1, 0.1], 60, None, mu)
    assert np.all(np.diff(np.log(X).sum(axis=1)) > -1e-9)


def test_delay_needs_mutation_in_the_stag_hunt():
    late = (False, True)
    assert np.isinf(mutation.hopf_delay(*mutation.delay_coefficients(STAG, 0.5, 1.0, 0.0, late)))
    q = 0.85
    alpha, beta = mutation.delay_coefficients(STAG, 0.5, q, 0.0, late)
    assert (alpha, beta) == pytest.approx(((2 * q - 1) / 4, 4.5 * q - 3.75))
    tau = mutation.hopf_delay(alpha, beta)
    assert tau == pytest.approx(7.133, abs=1e-3)
    spans = [np.ptp(mutation.delayed_trajectory(STAG, 0.45, t, 1200, q, 0.0, late, 0.05)[1][-6000:]) for t in (6, 8)]
    assert spans[0] < 1e-3 < 0.2 < spans[1]


# --- Hedge -----------------------------------------------------------------------------------------

def test_regret_stays_below_the_bound():
    rng = np.random.default_rng(1)
    for rounds in (100, 1000):
        U = (rng.random((rounds, 5)) + np.linspace(0, 0.2, 5)).clip(0, 1)
        eta = hedge.best_rate(rounds, 5)
        assert hedge.regret(U, hedge.play(U, eta))[-1] <= hedge.regret_bound(rounds, 5, eta)
        assert hedge.regret_bound(rounds, 5, eta) == pytest.approx(np.sqrt(rounds * np.log(5) / 2))


def test_distance_to_equilibrium_never_shrinks_in_zero_sum_games():
    rng, p = np.random.default_rng(2), np.full(2, 0.5)
    for eta in (0.05, 0.3):
        X, Y = hedge.self_play(PENNIES, -PENNIES, [0.6, 0.4], [0.5, 0.5], eta, 500)
        D = np.array([hedge.kl(p, x) + hedge.kl(p, y) for x, y in zip(X, Y)])
        t = rng.integers(400)
        gain = (hedge.spread(X[t], PENNIES @ Y[t], eta) + hedge.spread(Y[t], -PENNIES.T @ X[t], eta))
        assert np.all(np.diff(D) >= 0) and D[t + 1] - D[t] == pytest.approx(gain, rel=1e-6)


def test_average_play_approaches_equilibrium_at_the_rate_of_regret():
    rounds, eta = 2000, 0.05
    X, Y = hedge.self_play(PENNIES, -PENNIES, [0.9, 0.1], [0.3, 0.7], eta, rounds)
    r = [(PENNIES @ Y.T).T, (-PENNIES.T @ X.T).T]
    total = hedge.regret(r[0], X)[-1] + hedge.regret(r[1], Y)[-1]
    assert hedge.duality_gap(PENNIES, X.mean(axis=0), Y.mean(axis=0)) == pytest.approx(total / rounds, abs=1e-9)
    assert total / rounds < 0.05 < hedge.duality_gap(PENNIES, X[-1], Y[-1])


def test_large_rates_make_a_population_oscillate_around_the_same_mean():
    G = np.array([[1.0, 0.6], [2.2, 0.0]])
    assert hedge.largest_stable_rate(G) == pytest.approx(5.0)
    settled, cycling, wild = (hedge.attractor(G, eta) for eta in (4.5, 6.0, 8.0))
    assert np.ptp(settled) < 1e-9
    assert len(np.unique(cycling.round(6))) == 2 and len(np.unique(wild.round(6))) > 50
    for orbit in (settled, cycling):
        assert orbit.mean() == pytest.approx(1 / 3, abs=1e-6)


def test_choice_maps_and_the_end_of_dominated_strategies():
    assert hedge.project([0.2, 0.9, 1.5]) == pytest.approx([0, 0.2, 0.8])
    gap = 0.5
    for t in (1.0, 1.9, 2.1, 5.0):
        assert hedge.project([gap * t, 0])[1] == pytest.approx(max(0.0, (1 - gap * t) / 2))
        assert softmax([gap * t, 0])[1] == pytest.approx(1 / (1 + np.exp(gap * t)))


def test_no_regret_play_need_not_be_a_nash_equilibrium():
    A = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=float)
    B = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=float)
    X, Y = hedge.self_play(A, B, [0.5, 0.3, 0.2], [0.2, 0.5, 0.3], 0.1, 20_000)
    assert max(hedge.coarse_gap(A, B, X, Y)) < 2e-3
    x, y = X[-1], Y[-1]
    assert (A @ y).max() - x @ A @ y + (x @ B).max() - x @ B @ y > 0.05


# --- own payoffs only ------------------------------------------------------------------------------

def test_cross_learning_locks_in_like_a_small_population():
    for alpha in (0.1, 0.3, 0.5):
        x = bandits.cross_runs(0.6, 0.4, alpha, runs=4000, seed=3)
        assert (x > 0.5).mean() == pytest.approx(bandits.cross_lock_in(0.6, 0.4, alpha), abs=0.03)
    assert bandits.cross_lock_in(0.6, 0.4, 0.3) == pytest.approx((1 - (5 / 6) ** (23 / 3)) / (1 - (2 / 3) ** (23 / 3)))


def test_q_learners_end_at_a_logit_equilibrium():
    tau = 0.4
    X, Y = bandits.q_learning(PENNIES, -PENNIES, 0.002, tau, 60_000, [0.8, 0.2], [0.5, 0.5], seed=1)
    assert np.abs(X[-100:, 0].mean() - 0.5) < 0.05 and np.abs(Y[-100:, 0].mean() - 0.5) < 0.05
    for x, _ in bandits.logit_equilibria([[2, 0], [0, 1]], 0.3):
        assert np.log(x / (1 - x)) == pytest.approx((3 * x - 1) / 0.3, abs=1e-3)
    assert [len(bandits.logit_equilibria([[2, 0], [0, 1]], t)) for t in (0.3, 0.4)] == [3, 1]


def test_exp3_regret_and_drift():
    rates, rounds, gamma = [0.7, 0.5, 0.4], 20_000, 0.05
    total, last = 0.0, []
    for seed in range(5):
        P, pay = bandits.exp3(rates, rounds, gamma, seed)
        total += (0.7 * rounds - pay.sum()) / 5
        last.append(P[1500:2500, 0].mean())
    assert 0 < total < bandits.exp3_bound(rounds, 3)
    assert np.mean(last) == pytest.approx(bandits.exp3_mean_path(rates, rounds, gamma)[1500:2500, 0].mean(), abs=0.08)


def test_lenient_learners_accept_more_risk():
    for k, x in ((1, 0.5), (2, 0.29289), (5, 0.12945)):
        assert bandits.lenient_threshold(4, 0, 3, 1, k) == pytest.approx(x, abs=1e-5)
        u = bandits.lenient_payoffs([[4, 0], [3, 1]], [x, 1 - x], k)
        assert u[0] == pytest.approx(u[1], abs=1e-3)


def test_gradient_learners_in_matching_pennies():
    orbit = bandits.gradient_path(PENNIES, -PENNIES, 0.8, 0.5, "iga", t_end=20)
    assert np.hypot(*(orbit - 0.5).T) == pytest.approx(np.full(len(orbit), 0.3), abs=1e-6)
    slow, fast = 0.5, 1.0
    z = bandits.gradient_path(PENNIES, -PENNIES, 0.8, 0.5, "wolf", slow, fast, dt=0.001, t_end=6) - 0.5
    crossings = [i for i in range(1, len(z)) if z[i, 1] * z[i - 1, 1] <= 0 and i > 1]
    radius = np.abs(z[crossings, 0])
    assert radius[1] / radius[0] == pytest.approx(slow / fast, abs=5e-3)       # half a turn: two quarter turns
    assert np.hypot(*(bandits.gradient_path(PENNIES, -PENNIES, 0.8, 0.5, "wpl")[-1] - 0.5)) < 0.05


# --- environments with states ----------------------------------------------------------------------

def test_one_state_limits_are_hedge_and_logit():
    game = temporal.one_state(DONATION, DONATION.T)
    X0 = temporal.policies([[0.6], [0.3]])
    alpha, beta, gamma = 0.1, 4.0, 0.5
    path = temporal.learn(game, X0, 50, alpha, beta, gamma, "actor-critic")
    X, Y = hedge.self_play(DONATION, DONATION.T, [0.6, 0.4], [0.3, 0.7], alpha * beta * (1 - gamma), 51)
    assert path[:, 0, 0] == pytest.approx(X) and path[:, 1, 0] == pytest.approx(Y)
    end = temporal.learn(game, X0, 2000, alpha, beta, gamma, "sarsa")[-1]
    assert end[0, 0, 0] == pytest.approx(1 / (1 + np.exp(beta * (1 - gamma))))


def test_regimes_of_two_state_matching_pennies():
    game = temporal.two_state_matching_pennies()
    X0 = temporal.policies([[0.01, 0.3], [0.99, 0.4]])
    slow = temporal.learn(game, X0, 3000, 0.02, 5.0, 0.1, "sarsa", 1e-6)
    assert 500 < len(slow) < 700 and slow[-1] == pytest.approx(np.full((2, 2, 2), 0.5), abs=1e-3)
    fast = temporal.learn(game, X0, 2000, 0.8, 5.0, 0.1, "sarsa")
    assert np.ptp(fast[-100:, 0, 0, 0]) > 0.5
    stop = temporal.learn(game, X0, 3000, 0.8, 5.0, 0.1, "actor-critic", 1e-6)[-1]
    assert game.mean_rewards(stop) == pytest.approx([1, 0], abs=1e-3)                  # looks like a rest point ...
    on = temporal.learn(game, X0, 6000, 0.8, 5.0, 0.1, "actor-critic")
    r = np.array([game.mean_rewards(X)[0] for X in on[1000:]])
    assert r.min() < 0.01 and r.max() > 0.99 and r.mean() == pytest.approx(0.5, abs=0.05)   # ... but is left again
    rates = [temporal.separation_rate(game, X0, 1500, 0.8, 5.0, 0.1, k, 1000) for k in temporal.KINDS]
    assert rates[0] < -0.05 and rates[1] < -0.05 and rates[2] > 0


def test_large_batches_follow_the_limit():
    game = temporal.two_state_matching_pennies()
    X0 = temporal.policies([[0.3, 0.3], [0.7, 0.4]])
    limit = temporal.learn(game, X0, 150, 0.2, 5.0, 0.9, "sarsa")
    error = [np.sqrt(np.mean([(temporal.batch_learners(game, X0, 150, K, 0.2, 5.0, 0.9, "sarsa", s) - limit)[80:] ** 2
                              for s in range(3)])) for K in (30, 480)]
    assert error[0] / error[1] == pytest.approx(4, rel=0.35)


# --- social dilemmas -------------------------------------------------------------------------------

def test_tipping_thresholds():
    assert social.tipping_thresholds() == pytest.approx((1 / 1.29, 1 / 1.04))
    for envy, guilt in ((0.0, 0.0), (0.05, 0.0), (0.0, 0.2)):
        game = social.inequity_averse(social.tipping_game(), envy, guilt)
        keep, leave = social.tipping_thresholds(envy=envy, guilt=guilt)
        for gamma in (keep - 1e-3, keep + 1e-3):
            R, _, T, _ = social.discounted_payoffs(game, gamma)
            assert (T > R) == (gamma < keep)
        if leave < 1:
            for gamma in (leave - 1e-3, leave + 1e-3):
                _, S, _, P = social.discounted_payoffs(game, gamma)
                assert (P > S) == (gamma < leave)
    five = social.tipping_game(5, impact=-20)
    keep, _ = social.tipping_thresholds(5, impact=-20)
    for gamma in (keep - 2e-3, keep + 2e-3):
        c, d = social.schelling(five, gamma)
        assert (c[-1] > d[-1]) == (gamma > keep)


def test_learners_obey_the_thresholds():
    game = social.tipping_game()
    keep, leave = social.tipping_thresholds()
    share = {}
    for gamma in (keep - 0.05, 0.5 * (keep + leave), 0.5 * (leave + 1)):
        for start in (0.02, 0.98):
            X0 = temporal.policies(np.full((2, 2), start))
            end = temporal.learn(game, X0, 20_000, 0.2, 5.0, gamma, "actor-critic", 1e-10)[-1]
            share[round(gamma, 3), start] = end[0, 0, 0]
    values = list(share.values())
    assert values == pytest.approx([0, 0, 0, 1, 1, 1], abs=0.01)


def test_noise_helps_learners_to_cooperate():
    assert social.equilibrium_discount(3, -1, 4, 0) == pytest.approx((1 / 4, 1 / 3))
    calm = social.memory_one_limit(1, -0.25, 1.25, 0, 0.3, 0.99, 0.1, 150, 40, 1)
    noisy = social.memory_one_learners(1, -0.25, 1.25, 0, 0.3, 0.99, 0.1, 2048, 120, 40, 1)[-1]
    assert calm.sum() == pytest.approx(1) and calm[2] < 0.65 < 0.8 < noisy[2]
    assert social.equality([1, 1, 1]) == 1 and social.equality([0, 0, 3]) == pytest.approx(1 / 3)


# --- people and machines ---------------------------------------------------------------------------

def test_committed_cooperators():
    game, gap = Game2x2(R=2, S=-1, T=3, P=0), 1.0
    for beta in (0.1, 1.0):
        z = hybrid.critical_zealots(beta, gap)
        assert z == pytest.approx(1 - np.exp(-beta))
        inner = [x for x, stable in hybrid.rest_points(game, 0.8 * z, 1.0, beta) if stable]
        assert inner == pytest.approx([hybrid.zealot_level(0.8 * z, beta, gap)], abs=1e-4)
        assert hybrid.rest_points(game, 1.02 * z, 1.0, beta) == [(1.0, True)]


def test_time_until_everybody_cooperates():
    N, Z, beta, gap = 30, 12, 1.0, 1.0
    M, i = N - Z, np.arange(N - Z)
    up = (M - i) / M * (i + Z) / (N - 1) / (1 + np.e)
    down = i / M * (M - i) / (N - 1) / (1 + 1 / np.e)
    Q = np.diag(1 - up - down) + np.diag(up[:-1], 1) + np.diag(down[1:], -1)
    exact = np.linalg.solve(np.eye(M) - Q, np.ones(M))[0] / N
    assert hybrid.absorption_time(N, Z, beta, gap) == pytest.approx(exact)


def test_bots_that_are_met_but_not_copied():
    snow, stag = Game2x2(R=1, S=0.5, T=1.2, P=0), Game2x2(R=1, S=-0.2, T=0.6, P=0)
    phi, z = hybrid.bots_for_full_cooperation(snow)
    assert phi == 0 and z / (1 - z) == pytest.approx((1.2 - 1) / 0.5)                # (T - R) / (S - P)
    assert hybrid.bots_for_full_cooperation(stag) == pytest.approx((1.0, 1 / 3))
    for share, expected in ((0.9 * z, (5 / 7) / (1 - 0.9 * z)), (1.1 * z, 1.0)):
        stable = [x for x, s in hybrid.rest_points(snow, share, 0.0, 5.0, copied=False) if s]
        assert stable == pytest.approx([expected], abs=1e-4)
    assert [x for x, s in hybrid.rest_points(snow, 0.8, 1.0, 5.0, copied=False) if s] == [0.0]   # crowded out


# --- measuring agents ------------------------------------------------------------------------------

def test_payoff_tables_for_groups():
    x = np.array([0.5, 0.5])
    counts = empirical.compositions(2, 2)
    table = np.array([[0, 0], [0, 0], [0, 0]], dtype=float)
    for row, c in enumerate(counts):
        for i in np.nonzero(c)[0]:
            rest = c.copy()
            rest[i] -= 1
            table[row, i] = SNOW[i, np.nonzero(rest)[0][0]]
    assert empirical.focal_payoffs(counts, table, x) == pytest.approx(SNOW @ x)
    assert empirical.expected_payoffs(counts, table, x) == pytest.approx([4 / 3, 2])
    y = (10 - np.sqrt(52)) / 12
    group = empirical.expected_payoffs(counts, table, [y, 1 - y])
    assert group[0] == pytest.approx(group[1])
    assert len(empirical.compositions(3, 6)) == 28


def test_asymmetric_games_split_into_two_symmetric_ones():
    A, B = np.array([[3, 0], [0, 2]], dtype=float), np.array([[2, 0], [0, 3]], dtype=float)
    first, second = empirical.counterparts(A, B)
    y, x = np.array([2, 3]) / 5, np.array([3, 2]) / 5
    assert (first @ y)[0] == pytest.approx((first @ y)[1]) and (second @ x)[0] == pytest.approx((second @ x)[1])
    assert np.allclose(x @ B, (x @ B)[0]) and np.allclose(A @ y, (A @ y)[0])


def test_strategies_can_be_read_from_transcripts():
    truth, partner = np.array([0.95, 0.1, 0.2, 0.05]), [0.9, 0.3, 0.9, 0.3]
    hits = 0
    for seed in range(20):
        play = empirical.transcript(truth, partner, 2000, 0.0, seed)
        mean, low, high, visits = empirical.estimate_memory_one(play[:, 0], play[:, 1])
        assert visits.sum() == 1999
        hits += int(np.sum((low <= truth) & (truth <= high)))
    assert hits / 80 > 0.88
    draws = empirical.posterior_cooperation(play[:, 0], play[:, 1], partner, 0.0, 400)
    assert abs(draws.mean() - empirical.long_run_cooperation(truth, partner)) < 0.05
    grim, wsls = [1, 0, 0, 0], [1, 0, 0, 1]
    assert empirical.long_run_cooperation(grim, grim, 0.01) < 0.02 < 0.96 < empirical.long_run_cooperation(wsls, wsls, 0.01)


def test_how_many_games_are_needed():
    few, many = (empirical.chance_of_right_replies([[3, 0], [5, 1]], 2.0, n, 1000) for n in (5, 100))
    assert few < 0.85 and many > 0.99
