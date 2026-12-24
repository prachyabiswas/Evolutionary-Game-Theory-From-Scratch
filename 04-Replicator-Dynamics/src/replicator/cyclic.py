"""Rock-Paper-Scissors and other forms of cyclic dominance."""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def rps(win: float, loss: float) -> np.ndarray:
    """Symmetric Rock-Paper-Scissors: +win for beating, -loss for being beaten, 0 for a draw."""
    a, b = win, loss
    return np.array([[0, -b, a], [a, 0, -b], [-b, a, 0]], dtype=float)


def general_rps(wins, losses) -> np.ndarray:
    """RPS with different stakes, [[0, -l2, w3], [w1, 0, -l3], [-l1, w2, 0]].

    Column j is the opponent: the strategy that beats j wins w_j against it, and the
    strategy that j beats loses l_j against it.
    """
    w1, w2, w3 = wins
    l1, l2, l3 = losses
    return np.array([[0, -l2, w3], [w1, 0, -l3], [-l1, w2, 0]], dtype=float)


def rps_verdict(wins, losses) -> str:
    """Fate of interior orbits, from the sign of det A = w1 w2 w3 - l1 l2 l3 (Zeeman 1980)."""
    d = np.prod(wins) - np.prod(losses)
    if abs(d) < 1e-12:
        return "closed orbits"
    return "converge to the mixture" if d > 0 else "approach the heteroclinic cycle"


def sojourn_times(win: float, loss: float, x0=(0.4, 0.35, 0.25), visits: int = 14, t_end: float = 1e5):
    """Durations of successive visits near the corners of a heteroclinic RPS cycle (loss > win).

    A visit lasts as long as one strategy has the largest share. For loss > win the
    ratio of successive durations tends to loss / win; their increments grow by this
    factor much earlier, because the durations are c (loss / win)^n plus a constant.
    """
    if loss <= win:
        raise ValueError("needs loss > win")
    A = rps(win, loss)

    def shares(y):
        z = np.exp(y - y.max())
        return z / z.sum()

    def rhs(t, y):
        f = A @ shares(y)
        return f - f.mean()

    events = []
    for i in range(3):
        def tie(t, y, i=i):          # strategy i+1 overtakes strategy i
            return y[(i + 1) % 3] - y[i]
        tie.direction = 1
        events.append(tie)
    sol = solve_ivp(rhs, (0, t_end), np.log(np.asarray(x0, dtype=float)), events=events, method="DOP853",
                    rtol=1e-10, atol=1e-12)
    switches = []
    for i, (times, states) in enumerate(zip(sol.t_events, sol.y_events)):
        for t, y in zip(times, states):
            if y[(i + 1) % 3] >= y.max() - 1e-6:      # a change of leader, not a tie further down
                switches.append(t)
    switches = np.sort(switches)[: visits + 1]
    return np.diff(switches)


# ----------------------------------------------------------------------
# Cyclic dominance with empty space and mutation (Szolnoki et al. 2014, Eq. 5)
# ----------------------------------------------------------------------
def may_leonard(p: float, q: float, z: float, mu: float):
    """Rate equations for the densities (a, b, c) of three cyclically competing species.

    p: removal of the dominated species, q: reproduction into empty space,
    z: direct replacement, mu: mutation into each of the other species.
    """
    def field(s):
        a, b, c = s
        empty = 1 - a - b - c
        total = a + b + c
        return np.array([
            a * (q * empty + z * (b - c) - p * c) + mu * (total - 3 * a),
            b * (q * empty + z * (c - a) - p * a) + mu * (total - 3 * b),
            c * (q * empty + z * (a - b) - p * b) + mu * (total - 3 * c),
        ])
    return field


def coexistence_density(p: float, q: float) -> float:
    """Common density of the three species at the coexistence state, q / (p + 3 q)."""
    return q / (p + 3 * q)


def mutation_hopf_point(p: float, q: float) -> float:
    """Mutation rate below which coexistence oscillates: mu_H = p q / (6 (p + 3 q))."""
    return p * q / (6 * (p + 3 * q))
