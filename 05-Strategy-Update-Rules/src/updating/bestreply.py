"""Best-response dynamics, fictitious play and smoothed best responses."""

from __future__ import annotations

import numpy as np


def best_response_path(A, x0, t_end: float, max_switches: int = 10000):
    """Exact solution of dx/dt = BR(x) - x between ties (Gilboa & Matsui 1991).

    While strategy i is the best reply the state moves in a straight line towards
    corner i. An interior equilibrium with infinitely many switches is reached in
    finite time; the state then stays there. Returns the switching times and the states at those times, starting
    with (0, x0) and ending at t_end.
    """
    A = np.asarray(A, dtype=float)
    x = np.asarray(x0, dtype=float)
    t, times, states = 0.0, [0.0], [x.copy()]
    i = int(np.argmax(A @ x))
    for _ in range(max_switches):
        f = A @ x
        if np.ptp(f) < 1e-10:                    # all payoffs tie: the mixed equilibrium has been reached
            times.append(t_end)
            states.append(x.copy())
            break
        # payoff lead of i over j after the contraction s = exp(-dt): lead(s) = (1 - s) D_j + s d_j
        D, d = A[i, i] - A[:, i], f[i] - f
        with np.errstate(divide="ignore", invalid="ignore"):
            s = np.where(np.arange(len(x)) == i, 0.0, D / (D - d))
        s = np.where(np.isfinite(s) & (s > 0) & (s < 1 - 1e-12) & (D < 0), s, 0.0)
        j = int(np.argmax(s))
        dt = -np.log(s[j]) if s[j] > 0 else np.inf
        if t + dt >= t_end:
            q = np.exp(-(t_end - t))
            times.append(t_end)
            states.append((1 - q) * np.eye(len(x))[i] + q * x)
            break
        x = (1 - s[j]) * np.eye(len(x))[i] + s[j] * x
        t += dt
        times.append(t)
        states.append(x.copy())
        i = j
    return np.array(times), np.array(states)


def fictitious_play(A, steps: int, first: int = 0) -> np.ndarray:
    """Empirical frequencies of one population that always best-replies to its own history."""
    A = np.asarray(A, dtype=float)
    counts = np.zeros(A.shape[0])
    counts[first] = 1
    out = np.empty((steps, len(counts)))
    for t in range(steps):
        out[t] = counts / counts.sum()
        counts[int(np.argmax(A @ counts))] += 1
    return out


def shapley_triangle(win: float, loss: float) -> np.ndarray:
    """Corners of the attracting triangle of best-response dynamics in RPS with loss > win.

    They are the cyclic shifts of (b^2, a^2, a b) / (a^2 + a b + b^2) for win a and loss b
    (Gaunersdorfer & Hofbauer 1995).
    """
    a, b = win, loss
    v = np.array([b * b, a * a, a * b]) / (a * a + a * b + b * b)
    return np.array([np.roll(v, k) for k in range(3)])


def logit_equilibria(game, beta: float) -> list[float]:
    """Shares x of cooperators with x = 1 / (1 + exp(-beta h(x))) in a two-strategy game."""
    from scipy.optimize import brentq

    def g(x):
        return 1 / (1 + np.exp(-beta * game.payoff_difference(x))) - x

    grid = np.linspace(0, 1, 4000)               # an even number of points, so that x = 1/2 is not one of them
    v = np.array([g(x) for x in grid])
    return [brentq(g, grid[i], grid[i + 1]) for i in np.nonzero(v[:-1] * v[1:] < 0)[0]]
