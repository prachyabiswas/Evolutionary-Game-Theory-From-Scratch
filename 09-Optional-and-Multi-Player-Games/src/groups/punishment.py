"""Optional public goods games with punishment, analysed in the limit of rare mutations.

A strategy is an action (0 = cooperate, 1 = defect, 2 = loner) and the set of actions it
punishes. Rand & Nowak (2011) write C-NPN for a cooperator that punishes defectors.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product

import numpy as np
from scipy.special import comb

ACTIONS = "CDL"


@dataclass(frozen=True)
class Strategy:
    action: int
    punishes: tuple[bool, bool, bool] = (False, False, False)

    @property
    def name(self) -> str:
        return ACTIONS[self.action] + "-" + "".join("NP"[int(p)] for p in self.punishes)


def strategies(kind: str) -> list[Strategy]:
    """"none": C, D, L; "limited": plus cooperators that punish defectors; "full": all 24."""
    plain = [Strategy(a) for a in range(3)]
    if kind == "none":
        return plain
    if kind == "limited":
        return plain + [Strategy(0, (False, True, False))]
    if kind == "full":
        return [Strategy(a, p) for a in range(3) for p in product((False, True), repeat=3)]
    raise ValueError(kind)


@dataclass(frozen=True)
class Game:
    n: int = 5                 # group size
    r: float = 3.0             # multiplication factor
    c: float = 1.0             # contribution
    sigma: float = 1.0         # payoff of a loner
    cost: float = 0.3          # paid by the punisher per punished player
    fine: float = 1.0          # paid by the punished player per punisher


def payoff(game: Game, me: Strategy, same: int, other: Strategy, different: int) -> float:
    """Payoff of ``me`` in a group with ``same`` further players like me and ``different`` players of the other type."""
    members = [(me, same), (other, different)]
    joined = (me.action < 2) + sum(k for s, k in members if s.action < 2)
    givers = (me.action == 0) + sum(k for s, k in members if s.action == 0)
    if me.action == 2 or joined < 2:
        value = game.sigma
    else:
        value = game.r * game.c * givers / joined - game.c * (me.action == 0)
    for s, k in members:
        value -= game.cost * k * me.punishes[s.action] + game.fine * k * s.punishes[me.action]
    return value


def pair_payoffs(group_payoff, n: int, N: int) -> tuple[np.ndarray, np.ndarray]:
    """Expected payoffs of two types for i = 1..N-1 players of the first type (groups without replacement).

    ``group_payoff(who, same, different)`` is the payoff of type ``who`` (0 or 1) in a group with ``same``
    further players of its own type and ``different`` players of the other type.
    """
    j = np.arange(n)
    first = np.array([group_payoff(0, k, n - 1 - k) for k in j])
    second = np.array([group_payoff(1, n - 1 - k, k) for k in j])
    i = np.arange(1, N)[:, None]
    total = comb(N - 1, n - 1)
    return ((comb(i - 1, j) * comb(N - i, n - 1 - j)) @ first / total,
            (comb(i, j) * comb(N - 1 - i, n - 1 - j)) @ second / total)


def fixation(group_payoff, n: int, N: int, w: float) -> float:
    """Probability that one player of type 0 takes over (Moran process, fitness exp(w * payoff))."""
    mutant, resident = pair_payoffs(group_payoff, n, N)
    log = np.cumsum(-w * (mutant - resident))
    top = max(0.0, log.max())
    return float(np.exp(-top) / (np.exp(-top) + np.exp(log - top).sum()))


def rare_mutations(payoff_of, m: int, n: int, N: int, w: float) -> tuple[np.ndarray, np.ndarray]:
    """Long-run shares of m strategies when mutations are so rare that at most two compete at a time.

    ``payoff_of(s, same, t, different)`` is the payoff of strategy s in a group with ``same`` further
    s-players and ``different`` t-players. Returns (shares, matrix N * rho[resident, mutant]).
    """
    rho = np.zeros((m, m))
    for resident in range(m):
        for mutant in range(m):
            if mutant != resident:
                pair = (mutant, resident)
                rho[resident, mutant] = fixation(
                    lambda who, same, diff: payoff_of(pair[who], same, pair[1 - who], diff), n, N, w)
    A = rho / (m - 1)
    np.fill_diagonal(A, 1 - A.sum(axis=1))
    M = np.vstack([A.T - np.eye(m), np.ones(m)])
    share = np.linalg.lstsq(M, np.r_[np.zeros(m), 1.0], rcond=None)[0]
    return share, N * rho


def rare_mutation_shares(game: Game, S: list[Strategy], N: int = 100, w: float = 0.7) -> tuple[np.ndarray, np.ndarray]:
    return rare_mutations(lambda s, same, t, diff: payoff(game, S[s], same, S[t], diff), len(S), game.n, N, w)


def cooperation(share: np.ndarray, S: list[Strategy]) -> float:
    return float(sum(p for p, s in zip(share, S) if s.action == 0))


# ----------------------------------------------------------------------
# Peer punishment in large populations (cooperators, defectors, punishers)
# ----------------------------------------------------------------------
def peer_payoffs(x, n: int, r: float, cost: float, fine: float, c: float = 1.0) -> np.ndarray:
    """Compulsory public goods game; punishers contribute and fine every defector in their group."""
    xc, xd, xp = np.asarray(x, dtype=float)
    pool = r * c * (n - 1) / n * (xc + xp)
    own = r * c / n - c
    return np.array([pool + own, pool - fine * (n - 1) * xp, pool + own - cost * (n - 1) * xd])


def punisher_threshold(n: int, r: float, fine: float, c: float = 1.0) -> float:
    """Share of punishers above which defectors earn less than cooperators."""
    return c * (1 - r / n) / (fine * (n - 1))
