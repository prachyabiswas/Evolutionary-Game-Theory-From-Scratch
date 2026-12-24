"""Checks of the statements made in the notes of Module 08."""

import networkx as nx
import numpy as np
import pytest

from foundations import graphs as fg
from foundations.games import Game2x2
from spatial import exact, lattice, networks, pair, simulate, weak


def moran(N, r):
    return (1 - 1 / r) / (1 - r**-N)


CUBE = nx.to_numpy_array(nx.hypercube_graph(3))


# ---------------------------------------------------------------- Chapter 01
@pytest.mark.parametrize("W", [fg.cycle_graph(6), fg.complete_graph(6), CUBE])
def test_isothermal_graphs_equal_the_moran_process(W):
    for r in (0.8, 1.3):
        assert exact.mean_fixation(W, exact.constant_fitness(len(W), r), "bd") == pytest.approx(moran(len(W), r))


def test_star_amplifies_under_bd_and_suppresses_under_db():
    star = fg.star_graph(7)
    assert exact.classify_graph(star, "bd") == "amplifier"
    assert exact.classify_graph(star, "db") == "suppressor"
    # the exact value tends to the Moran process with fitness r^2 for many leaves
    gap = [abs(exact.mean_fixation(fg.star_graph(n - 1), exact.constant_fitness(n, 1.5), "bd") - moran(n, 1.5**2))
           for n in (6, 10)]
    assert gap[1] < gap[0]


def test_most_small_graphs_amplify_under_bd_and_suppress_under_db():
    graphs = networks.connected_graphs(6)
    assert len(graphs) == 112
    bd = [exact.classify_graph(W, "bd") for W in graphs]
    db = [exact.classify_graph(W, "db") for W in graphs]
    assert (bd.count("amplifier"), bd.count("suppressor"), bd.count("equivalent")) == (100, 7, 5)
    assert (db.count("amplifier"), db.count("suppressor"), db.count("equivalent")) == (0, 107, 1)


# ---------------------------------------------------------------- Chapter 02
def slope_of_advantage(W, M, process, delta=1e-4):
    """d(rho_first - rho_second)/d(delta) for a 2x2 game."""
    (R, S), (T, P) = M
    first = exact.mean_fixation(W, exact.game_fitness(W, M, delta), process)
    second = exact.mean_fixation(W, exact.game_fitness(W, ((P, T), (S, R)), delta), process)
    return (first - second) / delta


@pytest.mark.parametrize("W, k", [(fg.cycle_graph(8), 2), (CUBE, 3)])
def test_finite_size_structure_coefficients(W, k):
    for process in ("db", "bd"):
        sigma = slope_of_advantage(W, ((1, 0), (0, 0)), process) / slope_of_advantage(W, ((0, 1), (0, 0)), process)
        assert sigma == pytest.approx(pair.structure_coefficient(k, process, N=8), abs=2e-3)


@pytest.mark.parametrize("update, rule", [("db", lambda k: k), ("im", lambda k: k + 2), ("bd", lambda k: np.inf)])
def test_replicator_equation_on_graphs_contains_the_simple_rules(update, rule):
    for k in (3, 4, 7):
        sigma = pair.structure_coefficient(k, update)
        assert pair.critical_ratio_from_sigma(sigma) == pytest.approx(rule(k))
        rng = np.random.default_rng(k)
        for _ in range(20):
            A = rng.normal(size=(2, 2))
            M = A + pair.graph_payoff_shift(A, k, update)
            lhs = M[0, 0] + M[0, 1] - M[1, 0] - M[1, 1]
            rhs = sigma * A[0, 0] + A[0, 1] - A[1, 0] - sigma * A[1, 1]
            assert np.sign(lhs) == np.sign(rhs)


# ---------------------------------------------------------------- Chapter 03
def exact_critical_ratio(W, B, C, delta=1e-4):
    N = len(W)
    s = exact._states(N)

    def slope(b, c):
        produce = exact.donation_fitness(b * B, c * C, delta)
        others = 1 + delta * ((1 - s) @ (b * B) - (1 - s) * (c * C))        # type 1 = non-producer
        return (exact.mean_fixation(W, produce, "db") - exact.mean_fixation(W, others, "db")) / delta

    return -slope(0, 1) / slope(1, 0)


def test_any_graph_agrees_with_module_01_and_with_exact_chains():
    W = nx.to_numpy_array(nx.gnp_random_graph(7, 0.45, seed=3))
    P = W / W.sum(axis=1, keepdims=True)
    averaged = W / W.sum(axis=0, keepdims=True)
    assert weak.critical_ratio(P, averaged, np.ones(7)) == pytest.approx(fg.critical_benefit_cost(W))
    for kind in ("pp", "ff", "pf"):
        B, C = weak.social_good(W, kind)
        assert weak.critical_ratio(P, B, C) == pytest.approx(exact_critical_ratio(W, B, C), rel=2e-3)


def test_directed_graph_theory_agrees_with_exact_chains():
    W = nx.to_numpy_array(nx.gnp_random_graph(7, 0.45, seed=1))
    D = weak.direct_edges(W, 0.5, np.random.default_rng(11))
    for mode, disperse in (("downstream", D.T), ("upstream", D)):
        assert weak.directed_critical_ratio(D, mode) == pytest.approx(
            exact_critical_ratio(disperse, D, D.sum(axis=1)), rel=2e-3)


def one_way(k, N, seed):
    """Orient a random k-regular graph along an Euler circuit: k/2 edges in and k/2 out at every node."""
    G = nx.DiGraph(list(nx.eulerian_circuit(nx.random_regular_graph(k, N, seed=seed))))
    return nx.to_numpy_array(G, nodelist=range(N), weight=None)


@pytest.mark.parametrize("k", [4, 6])
def test_one_way_networks_support_cooperation(k):
    D = one_way(k, 250, seed=1)
    assert set(D.sum(axis=0)) == set(D.sum(axis=1)) == {k / 2}
    down, up = weak.directed_critical_ratio(D, "downstream"), weak.directed_critical_ratio(D, "upstream")
    limit = weak.one_way_limits(k // 2)
    assert down == pytest.approx(limit[0], rel=0.06) and up == pytest.approx(limit[1], rel=0.06)
    assert k - 1 < limit[0] < k                                             # pair approximation: k - 1


def test_social_goods_on_heterogeneous_networks():
    m, n = 2, 300                                                           # rich club of McAvoy et al., Fig. 4
    W = np.zeros((m + n, m + n))
    W[:m, :] = W[:, :m] = 1
    np.fill_diagonal(W, 0)
    P = W / W.sum(axis=1, keepdims=True)
    assert weak.critical_ratio(P, *weak.social_good(W, "ff")) == pytest.approx(4 * m * (2 * m - 1) / (m - 1), rel=0.05)
    assert weak.critical_ratio(P, *weak.social_good(W, "pf")) == pytest.approx(-4 * (2 * m - 1) / (3 * (m - 1)), rel=0.05)
    assert weak.critical_ratio(P, *weak.social_good(W, "pp")) < -300

    stars = fg.double_star(10)
    P = stars / stars.sum(axis=1, keepdims=True)
    ratio = weak.critical_ratio(P, *weak.social_good(stars, "ff"))
    assert 0 < ratio < 0.5                                                  # favoured although costs exceed benefits
    pay = weak.payoffs_all_producers(stars, "ff", 1.2 * ratio, 1.0)
    assert (pay < 0).mean() > 0.9 and pay.max() > 4


@pytest.mark.parametrize("W", [fg.cycle_graph(8), CUBE])
def test_mutation_raises_the_critical_ratio(W):
    k = W[0].sum()
    values = []
    for u in (0.01, 0.1, 0.3):
        def slope(b, c):
            f = exact.donation_fitness(b * W / k, c * np.ones(8), 1e-4)
            return (exact.stationary_share(W, f, u) - 0.5) / 1e-4
        theory = weak.critical_ratio_with_mutation(W, u)
        assert theory == pytest.approx(-slope(0, 1) / slope(1, 0), rel=1e-3)
        values.append(theory)
    assert values == sorted(values)
    assert weak.critical_ratio_with_mutation(W, 1e-7) == pytest.approx(fg.transitive_benefit_cost(8, k), rel=1e-4)


def test_large_random_regular_graphs_behave_like_trees():
    W = nx.to_numpy_array(nx.random_regular_graph(3, 160, seed=4))
    q = weak.identity_by_descent(W, 0.2)
    assert q[W > 0].mean() == pytest.approx(weak.tree_identity(3, 0.2), abs=0.01)
    assert weak.critical_ratio_from_identity(weak.tree_identity(4, 1e-6), 4, 1e-6) == pytest.approx(4, abs=0.01)


# ---------------------------------------------------------------- Chapter 04
def test_nowak_may_kaleidoscope_and_frequency():
    start = np.ones((49, 49), dtype=int)
    start[24, 24] = 0
    states = lattice.nowak_may(start, 1.9, 20)
    last = states[-1]
    assert np.array_equal(last, last.T) and np.array_equal(last, last[::-1])         # the pattern stays symmetric
    rng = np.random.default_rng(0)
    run = lattice.nowak_may(rng.random((120, 120)) < 0.6, 1.85, 200)
    assert np.mean([s.mean() for s in run[120:]]) == pytest.approx(12 * np.log(2) - 8, abs=0.02)


def test_lattices_support_cooperation_that_fails_without_structure():
    A = np.array([[1.0, 0.0], [1.02, 0.0]])
    rng = np.random.default_rng(0)
    start = (rng.random(2500) < 0.5).astype(int)
    path, _ = simulate.imitation(networks.square_lattice(50), A, start, K=0.1, sweeps=1500)
    assert path[-300:, 0].mean() > 0.2
    mixed = networks.neighbour_lists(np.ones((200, 200)) - np.eye(200))
    path, _ = simulate.imitation(mixed, A, start[:200], K=0.1, sweeps=1500, average=False)
    assert path[-1, 0] < 0.05


# ---------------------------------------------------------------- Chapter 05
def test_averaging_payoffs_removes_the_advantage_of_scale_free_networks():
    graph = networks.scale_free(1500, 4, seed=1)
    A = np.array([[1.0, -0.3], [1.3, 0.0]])
    start = (np.random.default_rng(1).random(1500) < 0.5).astype(int)
    total, _ = simulate.imitation(graph, A, start, K=0.1, sweeps=1500)
    average, _ = simulate.imitation(graph, A, start, K=0.1, sweeps=1500, average=True)
    assert total[-300:, 0].mean() > average[-300:, 0].mean() + 0.3


def test_conditional_cooperators_ignore_the_network():
    rule = dict(after_c=(0.35, 0.35), after_d=(0.25, -0.05), rounds=400)
    lat = simulate.moody_conditional_cooperators(networks.square_lattice(60), seed=1, **rule)
    net = simulate.moody_conditional_cooperators(networks.scale_free(3600, 4, seed=1), seed=2, **rule)
    x = lat[100:].mean()
    assert net[100:].mean() == pytest.approx(x, abs=0.01)
    mean_field = x * (0.35 + 0.35 * x) + (1 - x) * (0.25 - 0.05 * x)
    assert mean_field == pytest.approx(x, abs=0.01)


# ---------------------------------------------------------------- Chapter 06
def test_two_coupled_rings_of_paper_21():
    ring, e = fg.cycle_graph(10), np.eye(10)
    q = weak.two_layer_condition(ring, ring, e[0], e[1])
    assert q["y1"] / q["x1"] == pytest.approx(8 / 3)
    assert weak.critical_ratio_with_second_layer(ring, ring, e[0], e[1], b2=10) == pytest.approx(1.74, abs=0.006)
    assert weak.critical_ratio_with_second_layer(ring, ring, e[0], e[5], b2=10) > 8 / 3      # coupling can also hurt


def test_game_transitions_lower_the_critical_benefit():
    for k in (3, 4, 10):
        sigma = pair.structure_coefficient(k)
        for gap in (0.0, 0.3, 1.0):
            b1 = pair.critical_benefit_with_transitions(k, gap)
            g = pair.with_game_transitions(b1, b1 - gap, 1.0)
            assert sigma * g.R + g.S == pytest.approx(g.T + sigma * g.P)


def test_fast_linking_produces_the_effective_game():
    g, form, cut = Game2x2(2.0, -1.0, 3.0, 0.0), 0.3, [[0.1, 0.7], [0.7, 0.7]]
    assert "Prisoner" in g.classify()
    effective = pair.active_linking_game(g, form, cut)
    assert effective.R > effective.T and effective.interior_equilibrium() == pytest.approx(1 / 3)
    _, share = simulate.active_linking(40, g.matrix(), form, cut, K=1e9, events=2000, sweeps=100, seed=1)
    assert np.allclose(share[0], form / (form + np.array(cut[0])), atol=0.04)
    slow, _ = simulate.active_linking(100, g.matrix(), form, cut, K=10, events=0, sweeps=300, seed=2)
    fast, _ = simulate.active_linking(100, g.matrix(), form, cut, K=10, events=500, sweeps=300, seed=2)
    assert slow[-1] < 0.05 and fast[-1] > 0.95


# ---------------------------------------------------------------- Chapter 07
def test_weakest_species_survives_and_lattices_keep_all_three():
    rates = np.array([1.0, 0.5, 0.75])                                      # species 1 invades most slowly
    full = networks.neighbour_lists(np.ones((150, 150)) - np.eye(150))
    winners = []
    for seed in range(60):
        start = np.random.default_rng(seed).integers(0, 3, 150)
        winners.append(simulate.cyclic_invasion(full, rates, start, 2500, seed=seed)[1][0])
    assert np.mean(np.array(winners) == 1) > 0.6

    start = np.random.default_rng(0).integers(0, 3, 3600)
    path, _ = simulate.cyclic_invasion(networks.square_lattice(60), rates, start, 1500, seed=1)
    rate_equation = np.roll(rates, -1) / rates.sum()                        # density of i = rate of i + 1
    assert np.allclose(path[500:].mean(axis=0), rate_equation, atol=0.04)
