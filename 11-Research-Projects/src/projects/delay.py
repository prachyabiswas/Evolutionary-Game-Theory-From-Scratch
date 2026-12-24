"""Project B: old news in a finite population.

N players use pairwise comparison (Fermi rule, intensity beta) in a 2x2 game with a stable mixed state.
Payoffs are computed from the composition that was valid ``tau`` sweeps ago. One sweep is N updates.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from foundations.games import Game2x2

try:
    from numba import njit
except ImportError:                      # the code also runs, more slowly, without numba
    def njit(*args, **kwargs):
        if args and callable(args[0]):
            return args[0]
        return lambda f: f


def feedback(game: Game2x2, beta: float, mu: float = 0.0) -> tuple[float, float, float]:
    """(x*, a, b): mixed state, strength of the delayed feedback and of the immediate damping by mutation.

    Near x* the share of cooperators obeys dxi/dt = -a xi(t - tau) - b xi(t). With probability mu an
    update is a random strategy instead of a comparison.
    """
    x = game.interior_equilibrium()
    slope = game.R - game.S - game.T + game.P
    if x is None or slope >= 0:
        raise ValueError("needs a game with a stable mixed equilibrium")
    if mu > 0 and abs(x - 0.5) > 1e-12:
        raise ValueError("with mutation the formula is implemented for x* = 1/2 only")
    return x, (1 - mu) * x * (1 - x) * beta * -slope / 2, mu


def critical_delay(a: float, b: float = 0.0) -> float:
    """Delay at which the mixed state starts to oscillate."""
    if a <= abs(b):
        return float("inf")
    return float(np.arccos(-b / a) / np.sqrt(a * a - b * b))


def noise_gain(a: float, tau: float, b: float = 0.0) -> float:
    """Variance of dxi = (-a xi(t - tau) - b xi) dt + s dW, divided by s^2 / 2."""
    if tau >= critical_delay(a, b):
        return float("inf")
    if a > abs(b):
        w = np.sqrt(a * a - b * b)
        return float((1 + a * np.sin(w * tau) / w) / (b + a * np.cos(w * tau)))
    if a == b:
        return float((1 + a * tau) / (2 * a))
    w = np.sqrt(b * b - a * a)
    return float((1 + a * np.sinh(w * tau) / w) / (b + a * np.cosh(w * tau)))


def predicted_variance(game: Game2x2, beta: float, tau: float, N: int, mu: float = 0.0) -> float:
    """Variance of the share of cooperators around x* for large N."""
    x, a, b = feedback(game, beta, mu)
    noise = ((1 - mu) * x * (1 - x) + mu / 2) / N
    return 0.5 * noise * noise_gain(a, tau, b)


def cycle(game: Game2x2, beta: float, tau: float, points: int = 401) -> tuple[np.ndarray, np.ndarray]:
    """(times, shares of cooperators) over one period of an infinite population; needs x* = 1/2, no mutation.

    With y = ln(x / (1 - x)) the delayed dynamics is dy/dt = -f(y(t - tau)) with an odd function f. Its cycle
    of period 4 tau is an orbit of the planar system u' = -f(v), v' = f(u) (Kaplan and Yorke 1974); the orbit
    is found from the condition that a quarter turn takes the time tau.
    """
    x, a, _ = feedback(game, beta)
    if abs(x - 0.5) > 1e-12:
        raise ValueError("the construction needs x* = 1/2")
    times = np.linspace(0, 4 * tau, points)
    if tau <= critical_delay(a):
        return times, np.full(points, 0.5)

    def f(y):
        return np.tanh(2 * a * np.tanh(y / 2))

    def turn(top, **kwargs):
        return solve_ivp(lambda _t, z: (-f(z[1]), f(z[0])), (0, 100 * tau), (top, 0.0), rtol=1e-9, atol=1e-11, **kwargs)

    def quarter(top):
        def arrived(_t, z):
            return z[0]
        arrived.terminal = True
        return float(turn(top, events=arrived).t_events[0][0])

    high = 1.0
    while quarter(high) < tau:
        high *= 1.5
    top = brentq(lambda h: quarter(h) - tau, 1e-3, high, xtol=1e-9)
    return times, 1 / (1 + np.exp(-turn(top, t_eval=times).y[0]))


@njit(cache=True)
def _run(R, S, T, P, beta, mu, N, lag, updates, record, start, seed):
    np.random.seed(seed)
    old = np.full(lag + 1, start)
    i, k = start, 0
    out = np.empty(updates // record + 1)
    out[0] = i / N
    for t in range(1, updates + 1):
        seen = old[t % (lag + 1)]                          # composition lag updates ago
        first = np.random.random() < i / N                 # the player who may change
        if np.random.random() < mu:
            new = np.random.random() < 0.5
            i += int(new) - int(first)
        else:
            others = i - (1 if first else 0)
            role = np.random.random() < others / (N - 1)
            if role != first:
                x = seen / N
                gain = (R - T) * x + (S - P) * (1 - x)     # cooperation minus defection
                if not role:
                    gain = -gain
                if np.random.random() < 1 / (1 + np.exp(-beta * gain)):
                    i += 1 if role else -1
        old[t % (lag + 1)] = i
        if t % record == 0:
            k += 1
            out[k] = i / N
        if mu == 0 and (i == 0 or i == N):
            return out[: k + 1], t
    return out[: k + 1], -1


def population(game: Game2x2, beta: float, tau: float, N: int, sweeps: int, mu: float = 0.0, start: float | None = None,
               per_sweep: int = 1, seed: int = 0) -> tuple[np.ndarray, float]:
    """Share of cooperators, ``per_sweep`` values per sweep, and the time of absorption in sweeps (inf if none)."""
    x = game.interior_equilibrium() if start is None else start
    lag = int(round(tau * N))
    path, t = _run(game.R, game.S, game.T, game.P, beta, mu, N, lag, sweeps * N, N // per_sweep, int(round(x * N)), seed)
    return path, (t / N if t > 0 else float("inf"))


def lifetimes(game: Game2x2, beta: float, tau: float, N: int, runs: int, limit: int = 10**8, seed: int = 0) -> np.ndarray:
    """Sweeps until one strategy is lost, in independent runs without mutation, cut at ``limit`` sweeps."""
    start, lag, updates = int(round(game.interior_equilibrium() * N)), int(round(tau * N)), limit * N
    out = np.empty(runs)
    for r in range(runs):
        t = _run(game.R, game.S, game.T, game.P, beta, 0.0, N, lag, updates, updates, start, seed + r)[1]
        out[r] = t / N if t > 0 else limit
    return out


def exact_lifetime(game: Game2x2, beta: float, N: int) -> float:
    """Mean time (sweeps) until one strategy is lost without delay, from the exact birth-death chain.

    The mean times obey t_i = a_i + (1 - c_i) t_{i+1}. The recursion for a_i and c_i contains only sums and
    products of positive numbers; a general linear solver loses all digits when the times exceed 1e15.
    """
    i = np.arange(1, N)
    x = i / N
    p = 1 / (1 + np.exp(-beta * ((game.R - game.T) * x + (game.S - game.P) * (1 - x))))
    meet = x * (N - i) / (N - 1)
    a, c, steps = 0.0, 1.0, []
    for up, down in zip(meet * p, meet * (1 - p)):
        total = up + down * c
        a, c = (1 + down * a) / total, down * c / total
        steps.append((a, up / total))
    t = 0.0
    times = np.empty(N - 1)
    for k in range(N - 2, -1, -1):
        t = steps[k][0] + steps[k][1] * t
        times[k] = t
    return float(times[int(round(game.interior_equilibrium() * N)) - 1] / N)
