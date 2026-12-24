"""Learning agents in social dilemmas: a resource that can collapse, inequity aversion, repeated games."""

from __future__ import annotations

from itertools import product

import numpy as np

from .temporal import MarkovGame, policies, repeated_game

try:
    from numba import njit
except ImportError:                      # the code also runs, more slowly, without numba
    def njit(*args, **kwargs):
        if args and callable(args[0]):
            return args[0]
        return lambda f: f


# --- a public good whose environment can collapse -------------------------------------------------

def tipping_game(players: int = 2, r: float = 1.2, c: float = 5.0, impact: float = -5.0,
                 collapse: float = 0.2, recover: float = 0.01) -> MarkovGame:
    """Public goods game in a prosperous state 0 that may tip into a degraded state 1.

    Action 0 contributes c, which is multiplied by r and shared. A round with k defectors tips the
    environment with probability collapse * k / players. In state 1 everybody gets ``impact`` until
    the environment recovers, whatever the players do.
    """
    joint = np.array(list(product(range(2), repeat=players)))
    givers = (joint == 0).sum(axis=1)
    T = np.zeros((2, len(joint), 2))
    T[0, :, 1] = collapse * (players - givers) / players
    T[0, :, 0] = 1 - T[0, :, 1]
    T[1, :, 0], T[1, :, 1] = recover, 1 - recover
    R = np.full((players, 2, len(joint)), float(impact))
    for i in range(players):
        R[i, 0] = r * c * givers / players - c * (joint[:, i] == 0)
    return MarkovGame(T, R)


def tipping_thresholds(players: int = 2, r: float = 1.2, c: float = 5.0, impact: float = -5.0,
                       collapse: float = 0.2, recover: float = 0.01, envy: float = 0.0,
                       guilt: float = 0.0) -> tuple[float, float]:
    """Discount factors above which full cooperation is an equilibrium and full defection is not.

    A value of infinity means that no discount factor below 1 is enough, 0 that every one is.
    """
    def critical(stake, cost, leave):
        if cost <= 0:
            return 0.0
        gamma = 1.0 / (collapse * stake / cost + 1.0 - leave)
        return gamma if gamma < 1.0 else float("inf")

    keep = critical(c * (r - 1) - impact, c * (players - r - players * guilt), recover)
    leave = critical(-impact, c * (players - r + players * envy), collapse + recover)
    return keep, leave


def inequity_averse(game: MarkovGame, envy: float, guilt: float) -> MarkovGame:
    """The same environment with Fehr-Schmidt utilities computed from the rewards of each round."""
    R = game.R
    gap = R[None] - R[:, None]                       # gap[i, j] = r_j - r_i
    others = max(game.players - 1, 1)
    U = R - (envy * np.maximum(gap, 0) + guilt * np.maximum(-gap, 0)).sum(axis=1) / others
    return MarkovGame(game.T, U, game.actions)


def discounted_payoffs(game: MarkovGame, gamma: float) -> tuple[float, float, float, float]:
    """(R, S, T, P) of a two-player game between always cooperating and always defecting, from state 0."""
    def value(a, b):
        X = policies([np.full(game.states, a), np.full(game.states, b)])
        return float(game.values(X, 0, gamma)[0][0])

    return value(1.0, 1.0), value(1.0, 0.0), value(0.0, 1.0), value(0.0, 0.0)


def schelling(game: MarkovGame, gamma: float) -> tuple[np.ndarray, np.ndarray]:
    """Discounted payoff of a cooperator and of a defector for 0, 1, ..., N - 1 cooperating co-players."""
    out = np.empty((2, game.players))
    for others in range(game.players):
        for a in (0, 1):
            p = np.zeros((game.players, game.states))
            p[0] = 1 - a
            p[1:1 + others] = 1
            out[a, others] = game.values(policies(p), 0, gamma)[0][0]
    return out[0], out[1]


def equality(payoffs) -> float:
    """One minus the Gini coefficient of a list of non-negative payoffs."""
    x = np.asarray(payoffs, dtype=float)
    if x.sum() == 0:
        return 1.0
    return float(1 - np.abs(x[:, None] - x[None]).sum() / (2 * len(x) * x.sum()))


# --- repeated games -------------------------------------------------------------------------------

def strategy_name(p) -> str:
    """Name of a rounded memory-one strategy (after CC, CD, DC, DD, own action first)."""
    key = "".join(str(int(v > 0.5)) for v in p)
    return {"0000": "ALLD", "1000": "GRIM", "1001": "WSLS", "1010": "TFT", "1111": "ALLC"}.get(key, key)


def equilibrium_discount(R: float, S: float, T: float, P: float) -> tuple[float, float]:
    """Discount factors above which GRIM and WSLS are equilibria of the repeated dilemma without errors."""
    return (T - R) / (T - P), (T - R) / (R - P)


@njit(cache=True)
def _batch_runs(R, S, T, P, alpha, delta, epsilon, batch, batches, runs, seed):
    np.random.seed(seed)
    pay = np.array([[R, S], [T, P]])
    low, high = min(S, P), max(T, R)
    labels = np.zeros((batches + 1, runs), np.int64)
    for run in range(runs):
        act = low + (high - low) * np.random.random((2, 4, 2))
        labels[0, run] = _label(act)
        s = np.random.randint(4)
        for b in range(batches):
            val = act.copy()
            seen = np.zeros((2, 4, 2))
            for _ in range(batch):
                own = (s, (0, 2, 1, 3)[s])
                a = [0, 0]
                for i in range(2):
                    q = act[i, own[i]]
                    a[i] = np.random.randint(2) if np.random.random() < epsilon else (0 if q[0] > q[1] else 1)
                nxt = 2 * a[0] + a[1]
                after = (nxt, (0, 2, 1, 3)[nxt])
                for i in range(2):
                    best = 0 if act[i, after[i], 0] > act[i, after[i], 1] else 1
                    ahead = ((1 - epsilon) * val[i, after[i], best]
                             + epsilon * 0.5 * (val[i, after[i], 0] + val[i, after[i], 1]))
                    target = (1 - delta) * pay[a[i], a[1 - i]] + delta * ahead
                    seen[i, own[i], a[i]] += 1
                    val[i, own[i], a[i]] += (target - val[i, own[i], a[i]]) / (seen[i, own[i], a[i]] + 1)
                s = nxt
            act += alpha * (val - act)
            labels[b + 1, run] = _label(act)
    return labels


@njit(cache=True)
def _label(q):
    """0 both ALLD, 1 both GRIM, 2 both WSLS, 3 anything else."""
    code = np.zeros(2, np.int64)
    for i in range(2):
        for s in range(4):
            code[i] = 2 * code[i] + (1 if q[i, s, 0] > q[i, s, 1] else 0)
    if code[0] != code[1]:
        return 3
    return 0 if code[0] == 0 else 1 if code[0] == 8 else 2 if code[0] == 9 else 3


def memory_one_limit(R: float, S: float, T: float, P: float, alpha: float, delta: float, epsilon: float,
                     steps: int = 400, runs: int = 200, seed: int = 0) -> np.ndarray:
    """The same learners with infinitely long batches; returns the final shares of ALLD, GRIM, WSLS, other."""
    game = repeated_game(R, S, T, P)
    rng = np.random.default_rng(seed)
    low, high = min(S, P), max(T, R)
    final = np.zeros(4)
    swap = [0, 2, 1, 3]
    for _ in range(runs):
        q = low + (high - low) * rng.random((2, 4, 2))
        for _ in range(steps):
            best = q[:, :, :1] > q[:, :, 1:]
            X = policies(np.where(best[:, :, 0], 1 - epsilon / 2, epsilon / 2))
            q = q + alpha * (np.array([game.values(X, i, delta)[1] for i in (0, 1)]) - q)
        final[_label(np.stack([q[0], q[1][swap]]))] += 1
    return final / runs


def memory_one_learners(R: float, S: float, T: float, P: float, alpha: float, delta: float, epsilon: float,
                        batch: int, batches: int, runs: int, seed: int = 0) -> np.ndarray:
    """Pairs of epsilon-greedy learners that remember the last round of a repeated game.

    Returns the shares of runs in which both players hold ALLD, GRIM, WSLS or anything else, after every
    batch (rows: 0, 1, ..., batches).
    """
    labels = _batch_runs(float(R), float(S), float(T), float(P), alpha, delta, epsilon, batch, batches, runs, seed)
    return np.stack([(labels == k).mean(axis=1) for k in range(4)], axis=1)
