"""Temporal-difference learners in environments with states: the deterministic limit and finite batches.

The limit follows Barfuss, Donges & Kurths (2019). A policy profile X has shape (players, states, actions).
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product

import numpy as np

KINDS = ("q", "sarsa", "actor-critic")


@dataclass
class MarkovGame:
    """Transition table T[state, joint action, next state] and rewards R[player, state, joint action].

    Joint actions are numbered as in ``itertools.product(range(actions), repeat=players)``.
    """

    T: np.ndarray
    R: np.ndarray
    actions: int = 2

    def __post_init__(self):
        self.T, self.R = np.asarray(self.T, dtype=float), np.asarray(self.R, dtype=float)
        self.players, self.states = self.R.shape[:2]
        self.joint = np.array(list(product(range(self.actions), repeat=self.players)))
        if self.R.shape[2] != len(self.joint) or self.T.shape != (self.states, len(self.joint), self.states):
            raise ValueError("shapes of T and R do not fit the numbers of players and actions")
        if not np.allclose(self.T.sum(axis=2), 1.0):
            raise ValueError("every row of T must sum to 1")

    def joint_probability(self, X, without: int | None = None) -> np.ndarray:
        """Probability of every joint action in every state; the action of ``without`` is taken as given."""
        P = np.ones((self.states, len(self.joint)))
        for i in range(self.players):
            if i != without:
                P *= X[i][:, self.joint[:, i]]
        return P

    def averages(self, X, player: int) -> tuple[np.ndarray, np.ndarray]:
        """Mean reward (states, actions) and next-state distribution (states, actions, states) of a player."""
        P = self.joint_probability(X, without=player)
        r = np.empty((self.states, self.actions))
        n = np.empty((self.states, self.actions, self.states))
        for a in range(self.actions):
            mask = self.joint[:, player] == a
            r[:, a] = (P[:, mask] * self.R[player][:, mask]).sum(axis=1)
            n[:, a] = np.einsum("sj,sjk->sk", P[:, mask], self.T[:, mask])
        return r, n

    def stationary(self, X) -> np.ndarray:
        """Long-run distribution over states under the policies X."""
        M = np.einsum("sj,sjk->sk", self.joint_probability(X), self.T)
        lhs = np.vstack([M.T - np.eye(self.states), np.ones(self.states)])
        return np.linalg.lstsq(lhs, np.r_[np.zeros(self.states), 1.0], rcond=None)[0].clip(0)

    def mean_rewards(self, X) -> np.ndarray:
        """Long-run average reward of every player."""
        P = self.joint_probability(X)
        return self.stationary(X) @ np.einsum("sj,isj->si", P, self.R)

    def values(self, X, player: int, gamma: float):
        """Normalised state values V(s) and state-action values Q(s, a) of a player."""
        r, n = self.averages(X, player)
        reward = (X[player] * r).sum(axis=1)
        move = np.einsum("sa,sak->sk", X[player], n)
        V = np.linalg.solve(np.eye(self.states) - gamma * move, (1 - gamma) * reward)
        return V, (1 - gamma) * r + gamma * n @ V


def _normalised(z) -> np.ndarray:
    """Logarithms of the softmax over actions, exact also for probabilities below machine precision."""
    z = z - z.max(axis=2, keepdims=True)
    return z - np.log(np.exp(z).sum(axis=2, keepdims=True))


def td_error(game: MarkovGame, X, gamma: float, beta: float, kind: str = "sarsa", log_X=None) -> np.ndarray:
    """Expected temporal-difference error of all players for infinitely long batches."""
    X = np.asarray(X, dtype=float)
    out = np.empty_like(X)
    for i in range(game.players):
        r, n = game.averages(X, i)
        V, Q = game.values(X, i, gamma)
        if kind == "q":
            ahead = n @ Q.max(axis=1)
        elif kind in ("sarsa", "actor-critic"):
            ahead = n @ V
        else:
            raise ValueError(f"kind must be one of {KINDS}")
        out[i] = (1 - gamma) * r + gamma * ahead
    if kind != "actor-critic":
        out -= (np.log(X) if log_X is None else log_X) / beta
    return out


def learn(game: MarkovGame, X0, steps: int, alpha: float, beta: float, gamma: float, kind: str = "sarsa",
          tolerance: float = 0.0) -> np.ndarray:
    """Policies visited by the learning map X' proportional to X exp(alpha beta TD).

    Logarithms of the policies are iterated, so no action is ever lost to rounding. The run stops
    early once a step changes every probability by less than ``tolerance``.
    """
    z = _normalised(np.log(np.asarray(X0, dtype=float)))
    path = [np.exp(z)]
    for _ in range(steps):
        z = _normalised(z + alpha * beta * td_error(game, path[-1], gamma, beta, kind, z))
        path.append(np.exp(z))
        if np.abs(path[-1] - path[-2]).max() < tolerance:
            break
    return np.array(path)


def separation_rate(game: MarkovGame, X0, steps: int, alpha: float, beta: float, gamma: float,
                    kind: str = "sarsa", transient: int = 1000, seed: int = 0) -> float:
    """Largest Lyapunov exponent per step: mean logarithmic growth of a tiny difference between two learners."""
    def step(z):
        return _normalised(z + alpha * beta * td_error(game, np.exp(z), gamma, beta, kind, z))

    def odds(z):
        return z[:, :, 0] - z[:, :, 1:].max(axis=2)

    if game.actions != 2:
        raise ValueError("implemented for two actions")
    z = _normalised(np.log(np.asarray(X0, dtype=float)))
    for _ in range(transient):
        z = step(z)
    size = 1e-7
    d = np.random.default_rng(seed).normal(size=z.shape[:2])
    d *= size / np.linalg.norm(d)
    total = 0.0
    for _ in range(steps):
        near = z.copy()
        near[:, :, 0] += d
        z, near = step(z), step(_normalised(near))
        d = odds(near) - odds(z)
        norm = np.linalg.norm(d)
        total += np.log(norm / size)
        d *= size / norm
    return total / steps


def batch_learners(game: MarkovGame, X0, updates: int, batch: int, alpha: float, beta: float, gamma: float,
                   kind: str = "sarsa", seed: int = 0) -> np.ndarray:
    """Agents that act ``batch`` times with fixed policies, average what they saw, and then update.

    Expected next values come from the current policies, so sampling noise in rewards and
    transitions is the only difference from ``learn``. Unvisited state-action pairs keep their weight.
    """
    rng = np.random.default_rng(seed)
    z, s = _normalised(np.log(np.asarray(X0, dtype=float))), 0
    path = [np.exp(z)]
    cum_T = game.T.cumsum(axis=2)
    for _ in range(updates):
        X = path[-1]
        cum_P = game.joint_probability(X).cumsum(axis=1)
        ahead = []
        for i in range(game.players):
            V, Q = game.values(X, i, gamma)
            ahead.append(Q.max(axis=1) if kind == "q" else V)
        total, count = np.zeros_like(X), np.zeros_like(X)
        for u, v in rng.random((batch, 2)):
            j = min(int(np.searchsorted(cum_P[s], u)), len(game.joint) - 1)
            k = min(int(np.searchsorted(cum_T[s, j], v)), game.states - 1)
            for i, a in enumerate(game.joint[j]):
                total[i, s, a] += (1 - gamma) * game.R[i, s, j] + gamma * ahead[i][k]
                count[i, s, a] += 1
            s = k
        error = total / np.maximum(count, 1)
        if kind != "actor-critic":
            error = np.where(count > 0, error - z / beta, 0.0)
        z = _normalised(z + alpha * beta * error)
        path.append(np.exp(z))
    return np.array(path)


# --- environments ---------------------------------------------------------------------------------

def policies(first_action) -> np.ndarray:
    """Policy profile from the probabilities of action 0, one row of states per player."""
    p = np.atleast_2d(np.asarray(first_action, dtype=float))
    return np.stack([p, 1 - p], axis=2)


def one_state(A, B) -> MarkovGame:
    """A bimatrix game (A, B) as an environment with a single state."""
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    return MarkovGame(np.ones((1, A.size, 1)), np.array([[A.ravel()], [B.ravel()]]), A.shape[0])


def two_state_matching_pennies() -> MarkovGame:
    """Keeper and kicker who change roles; only the first player moves the state (paper 47, Fig. 2)."""
    first = np.array([[1, 0, 0, 1], [0, 1, 1, 0]], dtype=float)
    T = np.zeros((2, 4, 2))
    T[0, [0, 1], 1] = 1
    T[0, [2, 3], 0] = 1
    T[1, [0, 1], 1] = 1
    T[1, [2, 3], 0] = 1
    return MarkovGame(T, np.array([first, 1 - first]))


def two_state_prisoners_dilemma() -> MarkovGame:
    """Two dilemmas; unequal actions change the state with probability 0.9, equal ones with 0.1 (paper 47, Fig. 7)."""
    first = np.array([[3, 0, 10, 2], [4, 0, 10, 1]], dtype=float)
    second = np.array([[3, 10, 0, 2], [4, 10, 0, 1]], dtype=float)
    leave = np.array([0.1, 0.9, 0.9, 0.1])
    T = np.zeros((2, 4, 2))
    T[0, :, 1], T[0, :, 0] = leave, 1 - leave
    T[1, :, 0], T[1, :, 1] = leave, 1 - leave
    return MarkovGame(T, np.array([first, second]))


def repeated_game(R: float, S: float, T: float, P: float) -> MarkovGame:
    """A repeated 2x2 game whose state is the last outcome CC, CD, DC, DD (first player first)."""
    move = np.repeat(np.eye(4)[None], 4, axis=0)
    first, second = np.array([R, S, T, P], dtype=float), np.array([R, T, S, P], dtype=float)
    return MarkovGame(move, np.array([np.tile(first, (4, 1)), np.tile(second, (4, 1))]))
