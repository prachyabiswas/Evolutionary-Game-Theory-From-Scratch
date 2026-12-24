"""Published results, recomputed with the code of this repository.

    python -m projects.reproduce            # prints the table and writes data/reproductions.csv

Every entry names its source, the published value, and a function that computes ours. ``exact`` entries
solve equations or Markov chains, ``simulation`` entries run in seconds, ``stored`` entries read the
results of longer runs from the ``data/`` folders. Agreement means: within the tolerance stated.
"""

from __future__ import annotations

import csv
import pathlib
from dataclasses import dataclass
from typing import Callable

import numpy as np
from scipy.optimize import brentq

ROOT = pathlib.Path(__file__).resolve().parents[3]


@dataclass
class Entry:
    source: str                   # "paper N" or author and year
    short: str                    # label in the figure
    claim: str
    published: float
    tolerance: float              # relative; absolute if the published value is 0
    kind: str
    compute: Callable[[], float]
    note: str = ""

    def run(self) -> tuple[float, bool]:
        value = float(self.compute())
        scale = abs(self.published) if self.published else 1.0
        return value, abs(value - self.published) <= self.tolerance * scale + 1e-12


ENTRIES: list[Entry] = []


def entry(source, short, claim, published, tolerance, kind="exact", note=""):
    """Register a function that returns our value."""
    def wrap(f):
        ENTRIES.append(Entry(source, short, claim, published, tolerance, kind, f, note))
        return f
    return wrap


def bisect(test, low: float, high: float, steps: int = 40) -> float:
    """Boundary between low (test false) and high (test true)."""
    for _ in range(steps):
        mid = 0.5 * (low + high)
        low, high = (low, mid) if test(mid) else (mid, high)
    return 0.5 * (low + high)


# --- replicator dynamics, mutation, delay ----------------------------------------------------------

@entry("paper 3", "cyclic competition with mutation",
       "critical mutation rate of cyclic competition, p = q = 1", 1 / 24, 1e-3)
def _():
    from replicator.cyclic import coexistence_density, may_leonard

    def growth(mu):
        f, s, h = may_leonard(1.0, 1.0, 0.0, mu), np.full(3, coexistence_density(1.0, 1.0)), 1e-6
        J = np.array([(np.asarray(f(s + h * e)) - np.asarray(f(s - h * e))) / (2 * h) for e in np.eye(3)]).T
        return max(v.real for v in np.linalg.eigvals(J) if abs(v.imag) > 1e-6)
    return brentq(growth, 0.01, 0.1)


@entry("paper 50", "Stag Hunt, one state left",
       "copying accuracy below which only one state is left, Stag Hunt", np.sqrt(3) / 2, 1e-4)
def _():
    from learners.mutation import two_strategy_rest_points
    return bisect(lambda q: len(two_strategy_rest_points([[3, 0], [2, 1]], q)) == 3, 0.8, 0.874)


@entry("paper 50", "Stag Hunt, mixed state",
       "copying accuracy at which the mixed state changes stability", 7 / 8, 1e-4)
def _():
    from learners.mutation import two_strategy_polynomial
    return brentq(lambda q: np.polyval(np.polyder(two_strategy_polynomial([[3, 0], [2, 1]], q)), 0.5), 0.8, 0.95)


# --- finite populations, aspiration ----------------------------------------------------------------

@entry("paper 39", "aspiration, threshold game",
       "critical multiplier under aspiration, threshold game, d = 10, m = 5", 2.889, 5e-3,
       note="published condition against our exact chain, N = 100")
def _():
    from updating.aspiration import finite_stationary, threshold_public_goods

    def excess(r):
        w = finite_stationary(*threshold_public_goods(10, 5, r), 100, 1.0, 1e-3)
        return w @ np.arange(101) / 100 - 0.5
    return brentq(excess, 2.0, 4.0)


@entry("Taylor et al. 2004", "one-third law",
       "one-third law: advantage of A in a coordination game at x* = 1/3", 1 / 3, 1e-2,
       note="exact fixation probability, N = 2000")
def _():
    from finite.fixation import fixation_pair
    return brentq(lambda x: fixation_pair(((1.0, 0.0), (x, x)), 2000, 1e-6)[0] * 2000 - 1, 0.2, 0.5)


# --- reciprocity -----------------------------------------------------------------------------------

@entry("paper 11", "deficit, greed 0.3",
       "social efficiency deficit, Chicken with greed 0.3", 0.35, 1e-3)
def _():
    from reciprocity.deficit import deficit
    return deficit(0.3, -0.3)


@entry("paper 11", "deficit, greed 0.8",
       "social efficiency deficit, Chicken with greed 0.8", 1 / 6.4, 1e-3)
def _():
    from reciprocity.deficit import deficit
    return deficit(0.8, -0.8)


@entry("paper 23", "zero-determinant relation",
       "error of the payoff relation enforced by a ZD strategy", 0.0, 1e-9)
def _():
    from foundations.games import Game2x2
    from foundations.markov import memory_one_payoffs, zd_strategy
    g, rng = Game2x2(3, 0, 5, 1), np.random.default_rng(0)
    p, worst = zd_strategy(g, 3.0, 1.0), 0.0
    for _ in range(20):
        u, v = memory_one_payoffs(p, rng.random(4), g, error=0.0)[:2]
        worst = max(worst, abs((u - 1.0) - 3.0 * (v - 1.0)))
    return worst


@entry("paper 25", "stochastic game, WSLS",
       "benefit at which WSLS resists all deviations, b2 = 1.2, c = 1", 1.6, 2e-3)
def _():
    from reciprocity.memory import donation, long_run_payoffs, pure_strategies
    two = pure_strategies(states=2, error=1e-6)
    me = [k for k, s in enumerate(two) if tuple(np.round(s).astype(int).ravel()) == (1, 0, 0, 1) * 2][0]
    Q = np.array([[0, 0, 1.0], [0, 0, 1.0]])

    def resists(b1):
        pay = np.array([donation(b1, 1), donation(1.2, 1)])
        u, _ = long_run_payoffs(two, np.repeat(two[me][None], len(two), axis=0), pay, Q)
        return u.max() <= u[me] + 1e-4
    return bisect(resists, 1.3, 1.9, 14)


@entry("Ohtsuki & Iwasa 2004", "leading eight",
       "number of successful norm and rule pairs among 4096", 8, 0.0)
def _():
    from reciprocity.norms import search
    return len(search())


# --- networks --------------------------------------------------------------------------------------

@entry("paper 18", "cube",
       "critical b/c on the cube, 8 nodes with 3 neighbours", 9.0, 2e-3, note="formula against exact chain")
def _():
    import networkx as nx
    from spatial import exact
    W = nx.to_numpy_array(nx.hypercube_graph(3))

    def slope(b, c):
        s = exact._states(8)
        d, B, C = 1e-4, b * W / 3, c * np.ones(8)
        other = 1 + d * ((1 - s) @ B - (1 - s) * C)
        return exact.mean_fixation(W, exact.donation_fitness(B, C, d), "db") - exact.mean_fixation(W, other, "db")
    return -slope(0, 1) / slope(1, 0)


@entry("paper 13", "cube with mutation",
       "critical b/c on the cube with mutation 0.1", 10.0, 1e-3, note="published theory against exact chain")
def _():
    import networkx as nx
    from spatial import exact
    W = nx.to_numpy_array(nx.hypercube_graph(3))

    def slope(b, c):
        return exact.stationary_share(W, exact.donation_fitness(b * W / 3, c * np.ones(8), 1e-4), 0.1) - 0.5
    return -slope(0, 1) / slope(1, 0)


@entry("paper 19", "game transitions",
       "critical benefit with game transitions, k = 100, difference 1", 50.5, 1e-6)
def _():
    from spatial import pair
    return pair.critical_benefit_with_transitions(100, 1.0)


@entry("paper 20", "rich club",
       "critical b/c of fixed goods on a rich club, m = 2, large n", 24.0, 0.02, note="n = 800")
def _():
    from spatial import weak
    m, n = 2, 800
    W = np.zeros((m + n, m + n))
    W[:m, :] = W[:, :m] = 1
    np.fill_diagonal(W, 0)
    return weak.critical_ratio(W / W.sum(axis=1, keepdims=True), *weak.social_good(W, "ff"))


@entry("paper 21", "one ring",
       "critical b/c on one ring of ten", 8 / 3, 1e-6)
def _():
    from foundations.graphs import cycle_graph
    from spatial import weak
    ring, e = cycle_graph(10), np.eye(10)
    q = weak.two_layer_condition(ring, ring, e[0], e[1])
    return q["y1"] / q["x1"]


@entry("paper 21", "two coupled rings",
       "the same ring coupled to a second one with b2 = 10", 1.74, 5e-3)
def _():
    from foundations.graphs import cycle_graph
    from spatial import weak
    ring, e = cycle_graph(10), np.eye(10)
    return weak.critical_ratio_with_second_layer(ring, ring, e[0], e[1], b2=10)


@entry("paper 22", "one-way network",
       "critical b/c on one-way networks, k = 6, downstream", 5.0, 0.02,
       note="published by pair approximation; our exact limit for large graphs is higher")
def _():
    from spatial import weak
    return weak.one_way_limits(3)[0]


@entry("Nowak & May 1992", "chaotic lattice",
       "share of cooperators in the chaotic regime", 0.318, 0.02, "simulation")
def _():
    from spatial.lattice import nowak_may
    run = nowak_may(np.random.default_rng(0).random((200, 200)) < 0.6, 1.85, 300)
    return np.mean([s.mean() for s in run[150:]])


@entry("Szabó & Tőke 1998", "lattice, critical temptation",
       "critical temptation on the square lattice, K = 0.1", 1.0358, 5e-3, "stored",
       note="middle of the interval between survival and extinction in our scan")
def _():
    level = np.load(ROOT / "08-Evolutionary-Graph-Theory-and-Spatial-Games/data/lattice_temptation.npz")["cooperation"][1]
    T = 1 + 0.004 * np.arange(len(level))
    last = int(np.nonzero(level > 0)[0][-1])
    return 0.5 * (T[last] + T[last + 1])


# --- groups ----------------------------------------------------------------------------------------

@entry("paper 29", "collective risk",
       "largest possible cost-to-risk ratio, N = 6, M = 3", 0.3456, 1e-3)
def _():
    from groups import gain
    c = 0.1
    risk = bisect(lambda r: len(gain.rest_points(gain.collective_risk(6, 3, r, c), 4001)) == 2, 0.2, 0.5, 20)
    return c / risk


@entry("paper 28", "antisocial punishment",
       "time share of the most frequent strategy (C-NPN), 24 strategies", 0.221, 0.02,
       note="selection strength is not stated in the paper; 0.7 reproduces the figure")
def _():
    from groups import punishment
    S = punishment.strategies("full")
    share, _ = punishment.rare_mutation_shares(punishment.Game(), S, w=0.7)
    return dict(zip([s.name for s in S], share))["C-NPN"]


@entry("paper 30", "small penalties",
       "smallest penalty that ends free riding when nobody has to play, r = 3, n = 5", 0.2, 0.05,
       note="full cooperation in the small-mutation chain")
def _():
    from groups import optional, punishment

    def works(incentive):
        group = optional.institution_group(3.0, 1.0, 0.5, incentive, "penalty")

        def payoff_of(s, same, t, different):
            others = [0, 0, 0]
            others[s] += same
            others[t] += different
            return group(s, others)
        return punishment.rare_mutations(payoff_of, 3, 5, 100, 1.0)[0][0] > 0.5
    return bisect(works, 0.05, 0.5, 9)


@entry("paper 5", "lattice, groups of five",
       "synergy factor at which cooperators survive on the lattice, groups of five, K = 0.5", 3.74, 0.02,
       "simulation", note="60 x 60 sites; the published value comes from much larger systems")
def _():
    from groups import lattice

    def alive(r):
        path, _ = lattice.spatial_public_goods(60, [0, 1], float(r), K=0.5, sweeps=3000, seed=2)
        return path[-1, 0] > 0
    return bisect(alive, 3.5, 4.1, 6)


@entry("paper 34", "unequal partners",
       "best ratio of endowments for productivities 1.9 and 1.3", 2.19, 5e-3,
       note="published condition, minimised numerically")
def _():
    from scipy.optimize import minimize_scalar
    from groups import repeated
    v = minimize_scalar(lambda v: repeated.critical_discount([v, 1 - v], [1.9, 1.3]), bounds=(0.55, 0.85), method="bounded").x
    return v / (1 - v)


# --- learning --------------------------------------------------------------------------------------

@entry("paper 40", "critical temperature",
       "critical temperature of the Battle of the Sexes", 0.729, 1e-3)
def _():
    x = brentq(lambda x: np.log(x / (1 - x)) - (2 - 3 * x) / (3 * x * (1 - x)), 0.55, 0.65)
    return 3 * x * (1 - x)


@entry("paper 45", "confidence, AlphaGo table",
       "confidence for the AlphaGo table with 63, 65 and 133 games", 0.78, 0.01)
def _():
    return np.prod([1 - 2 * np.exp(-2 * 0.15**2 * n) for n in (63, 65, 133)])


@entry("paper 45", "sample size, poker table",
       "games per entry needed for the poker table", 886_000, 1e-3)
def _():
    from foundations.learning import hoeffding_samples
    return hoeffding_samples(0.05 / 26, 0.05, 18)


@entry("paper 47", "Q-learners, time to rest",
       "steps until Q-learners rest in two-state Matching Pennies", 600, 0.05)
def _():
    from learners import temporal
    X0 = temporal.policies([[0.01, 0.3], [0.99, 0.4]])
    return len(temporal.learn(temporal.two_state_matching_pennies(), X0, 3000, 0.02, 5.0, 0.1, "q", 1e-6)) - 1


@entry("paper 47", "periodic orbit of learners",
       "points of the periodic orbit at the high learning rate", 4, 0.0)
def _():
    from learners import temporal
    X0 = temporal.policies([[0.01, 0.3], [0.99, 0.4]])
    path = temporal.learn(temporal.two_state_matching_pennies(), X0, 5000, 0.8, 5.0, 0.1, "sarsa")
    return len(np.unique(path[-400:, 0, 0, 0].round(6)))


@entry("Barfuss & Meylahn 2023", "WSLS without noise",
       "share of WSLS learned without sampling noise (published: at most 40 to 50%)", 0.45, 0.15,
       "simulation", note="250 random starts, learning rate 0.1, exploration 0.03")
def _():
    from learners import social
    return social.memory_one_limit(1, -0.25, 1.25, 0, 0.1, 0.99, 0.03, 400, 250, 3)[2]


@entry("Barfuss & Meylahn 2023", "WSLS with noise",
       "share of WSLS learned with 4096 rounds per update (published: over 80%)", 0.9, 0.12, "stored")
def _():
    d = np.load(ROOT / "10-Learning-Dynamics-and-AI-Agents/data/memory_one_learners.npz")
    return d["noisy"][-1, 2]


@entry("Guo et al. 2023", "bots, Snowdrift",
       "defecting bots per person that make all cooperate, Snowdrift", 0.4, 1e-3)
def _():
    from foundations.games import Game2x2
    from learners import hybrid
    g = Game2x2(R=1, S=0.5, T=1.2, P=0)
    z = bisect(lambda z: hybrid.rest_points(g, z, 0.0, 5.0, copied=False, grid=4001)[-1] == (1.0, True), 0.1, 0.5, 16)
    return z / (1 - z)


# ----------------------------------------------------------------------

def table(kinds=("exact", "simulation", "stored")) -> list[dict]:
    """Run all entries of the given kinds."""
    rows = []
    for e in ENTRIES:
        if e.kind in kinds:
            value, ok = e.run()
            rows.append({"source": e.source, "short": e.short, "claim": e.claim, "published_value": e.published,
                         "our_value": value, "tolerance": e.tolerance, "agrees": ok, "kind": e.kind, "note": e.note})
    return rows


def main() -> None:
    rows = table()
    for r in rows:
        print(f"| {r['source']} | {r['claim']} | {r['published_value']:.4g} | {r['our_value']:.4g} | {'yes' if r['agrees'] else 'NO'} |")
    path = ROOT / "11-Research-Projects" / "data" / "reproductions.csv"
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{sum(r['agrees'] for r in rows)} of {len(rows)} results agree; written to {path.name}")


if __name__ == "__main__":
    main()
