"""Fast individual-based simulations on neighbour lists (see ``networks``)."""

from __future__ import annotations

import numpy as np

try:
    from numba import njit
except ImportError:                      # the code also runs, more slowly, without numba
    def njit(*args, **kwargs):
        if args and callable(args[0]):
            return args[0]
        return lambda f: f


@njit(cache=True)
def _payoff(x, state, ptr, nbr, A, average):
    total = 0.0
    s = state[x]
    for e in range(ptr[x], ptr[x + 1]):
        total += A[s, state[nbr[e]]]
    return total / (ptr[x + 1] - ptr[x]) if average else total


@njit(cache=True)
def _imitation(ptr, nbr, A, state, K, sweeps, average, mutation, seed):
    np.random.seed(seed)
    N, n = len(state), len(A)
    counts = np.zeros(n)
    for x in range(N):
        counts[state[x]] += 1
    path = np.empty((sweeps + 1, n))
    path[0] = counts / N
    for t in range(1, sweeps + 1):
        for _ in range(N):
            x = np.random.randint(0, N)
            old = state[x]
            if mutation > 0 and np.random.random() < mutation:
                new = np.random.randint(0, n)
            else:
                y = nbr[np.random.randint(ptr[x], ptr[x + 1])]
                new = state[y]
                if new != old:
                    gap = _payoff(y, state, ptr, nbr, A, average) - _payoff(x, state, ptr, nbr, A, average)
                    if np.random.random() >= 1.0 / (1.0 + np.exp(-gap / K)):
                        new = old
            if new != old:
                state[x] = new
                counts[old] -= 1
                counts[new] += 1
        path[t] = counts / N
    return path


def imitation(graph, A, state, K: float = 0.1, sweeps: int = 1000, average: bool = False, mutation: float = 0.0,
              seed: int = 0):
    """Asynchronous imitation with the Fermi rule for any number of strategies.

    One sweep (Monte Carlo step) is N elementary steps. ``average=True`` divides payoffs by
    the number of neighbours. Returns (shares after every sweep, final state).
    """
    s = np.asarray(state, dtype=np.int64).copy()
    path = _imitation(graph[0], graph[1], np.asarray(A, dtype=float), s, float(K), int(sweeps), bool(average),
                      float(mutation), int(seed))
    return path, s


@njit(cache=True)
def _coupled(ptr, nbr, A, s1, s2, K, alpha, sweeps, shuffle, seed):
    np.random.seed(seed)
    N = len(s1)
    partner = np.arange(N)
    path = np.empty((sweeps + 1, 2))
    c1, c2 = (s1 == 0).sum(), (s2 == 0).sum()
    path[0, 0], path[0, 1] = c1 / N, c2 / N
    back = np.arange(N)
    for t in range(1, sweeps + 1):
        if shuffle:
            partner = np.random.permutation(N)
            back[partner] = np.arange(N)
        for _ in range(2 * N):
            layer = np.random.randint(0, 2)
            own, other = (s1, s2) if layer == 0 else (s2, s1)
            link = partner if layer == 0 else back
            x = np.random.randint(0, N)
            y = nbr[np.random.randint(ptr[x], ptr[x + 1])]
            if own[x] == own[y]:
                continue
            ux = (1 - alpha) * _payoff(x, own, ptr, nbr, A, False) + alpha * _payoff(link[x], other, ptr, nbr, A, False)
            uy = (1 - alpha) * _payoff(y, own, ptr, nbr, A, False) + alpha * _payoff(link[y], other, ptr, nbr, A, False)
            if np.random.random() < 1.0 / (1.0 + np.exp(-(uy - ux) / K)):
                gain = 1 if own[y] == 0 else -1
                own[x] = own[y]
                if layer == 0:
                    c1 += gain
                else:
                    c2 += gain
        path[t, 0], path[t, 1] = c1 / N, c2 / N
    return path


def coupled_layers(graph, A, s1, s2, alpha: float, K: float = 0.1, sweeps: int = 1000, shuffle: bool = False,
                   seed: int = 0):
    """Two copies of a network; success = (1 - alpha) * own payoff + alpha * payoff of the partner node.

    Strategy 0 is cooperation. With ``shuffle=True`` the partners are drawn anew before every sweep, which
    keeps the coupling but destroys the coordination of clusters. Returns (cooperation in both layers after
    every sweep, s1, s2).
    """
    a, b = np.asarray(s1, dtype=np.int64).copy(), np.asarray(s2, dtype=np.int64).copy()
    path = _coupled(graph[0], graph[1], np.asarray(A, dtype=float), a, b, float(K), float(alpha), int(sweeps),
                    bool(shuffle), int(seed))
    return path, a, b


@njit(cache=True)
def _conditional(ptr, nbr, after_c, after_d, state, rounds, seed):
    np.random.seed(seed)
    N = len(state)
    path = np.empty(rounds + 1)
    path[0] = state.mean()
    new = state.copy()
    for t in range(1, rounds + 1):
        for x in range(N):
            coop = 0
            for e in range(ptr[x], ptr[x + 1]):
                coop += state[nbr[e]]
            f = coop / (ptr[x + 1] - ptr[x])
            p = after_c[0] + after_c[1] * f if state[x] == 1 else after_d[0] + after_d[1] * f
            new[x] = 1 if np.random.random() < p else 0
        state[:] = new
        path[t] = state.mean()
    return path


def moody_conditional_cooperators(graph, after_c, after_d, start: float = 0.6, rounds: int = 50, seed: int = 0):
    """Players react to the share f of cooperating neighbours and to their own last move, not to payoffs.

    Probability to cooperate: after_c[0] + after_c[1] f if they cooperated, after_d[0] + after_d[1] f if not.
    """
    rng = np.random.default_rng(seed)
    state = (rng.random(len(graph[0]) - 1) < start).astype(np.int64)
    return _conditional(graph[0], graph[1], np.asarray(after_c, dtype=float), np.asarray(after_d, dtype=float), state,
                        int(rounds), int(seed))


@njit(cache=True)
def _linking(link, state, A, form, cut, K, events, updates, seed):
    np.random.seed(seed)
    N = len(state)
    coop = (state == 0).sum()
    path = np.empty(updates // N + 1)
    path[0] = coop / N
    pairs = np.zeros((2, 2))
    linked = np.zeros((2, 2))
    for t in range(1, updates + 1):
        for _ in range(events):
            i, j = np.random.randint(0, N), np.random.randint(0, N - 1)
            j += j >= i
            if link[i, j]:
                if np.random.random() < cut[state[i], state[j]]:
                    link[i, j] = link[j, i] = False
            elif np.random.random() < form:
                link[i, j] = link[j, i] = True
        x, y = np.random.randint(0, N), np.random.randint(0, N - 1)
        y += y >= x
        pairs[state[x], state[y]] += 1
        linked[state[x], state[y]] += link[x, y]
        if state[x] != state[y]:
            px = py = 0.0
            for z in range(N):
                if link[x, z]:
                    px += A[state[x], state[z]]
                if link[y, z]:
                    py += A[state[y], state[z]]
            if np.random.random() < 1.0 / (1.0 + np.exp(-(py - px) / K)):
                coop += 1 if state[y] == 0 else -1
                state[x] = state[y]
        if t % N == 0:
            path[t // N] = coop / N
    return path, pairs, linked


def active_linking(N: int, A, form: float, cut, K: float, events: int, sweeps: int, start: float = 0.5, seed: int = 0):
    """Players make and break links while they imitate (Pacheco, Traulsen & Nowak 2006).

    ``events`` random pairs reconsider their link before every strategy update: a missing link appears with
    probability ``form``, a link between types i and j is cut with probability cut[i][j] (0 = cooperator).
    A random player then compares its accumulated payoff with that of another random player (Fermi rule).
    Returns (cooperation after every sweep, observed share of linked pairs by type).
    """
    rng = np.random.default_rng(seed)
    state = np.ones(N, dtype=np.int64)
    state[rng.permutation(N)[: int(round(start * N))]] = 0
    cut = np.asarray(cut, dtype=float)
    share = form / (form + cut)[state][:, state]
    upper = np.triu(rng.random((N, N)) < share, 1)
    path, pairs, linked = _linking(upper | upper.T, state, np.asarray(A, dtype=float), float(form), cut, float(K),
                                   int(events), int(sweeps) * N, int(seed))
    with np.errstate(invalid="ignore"):
        return path, linked / pairs


@njit(cache=True)
def _cyclic(ptr, nbr, rates, state, sweeps, seed):
    np.random.seed(seed)
    N, n = len(state), len(rates)
    counts = np.zeros(n)
    for x in range(N):
        counts[state[x]] += 1
    path = np.empty((sweeps + 1, n))
    path[0] = counts / N
    for t in range(1, sweeps + 1):
        for _ in range(N):
            x = np.random.randint(0, N)
            y = nbr[np.random.randint(ptr[x], ptr[x + 1])]
            winner, loser = state[x], state[y]
            if (winner + 1) % n == loser and np.random.random() < rates[winner]:
                state[y] = winner
                counts[winner] += 1
                counts[loser] -= 1
        path[t] = counts / N
    return path


def cyclic_invasion(graph, rates, state, sweeps: int, seed: int = 0):
    """Species i replaces its prey i + 1 (modulo n) on a neighbouring node with probability rates[i]."""
    s = np.asarray(state, dtype=np.int64).copy()
    return _cyclic(graph[0], graph[1], np.asarray(rates, dtype=float), s, int(sweeps), int(seed)), s
