"""Continuous strategies: adaptive dynamics of one trait in a large population."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq


@dataclass(frozen=True)
class ContinuousSnowdrift:
    """Continuous Snowdrift game (Doebeli, Hauert & Killingback 2004).

    Investing x against y pays B(x + y) - C(x) with B(s) = b1 s + b2 s^2 and
    C(x) = c1 x + c2 x^2 on the interval [0, 1].
    """

    b1: float
    b2: float
    c1: float
    c2: float

    def payoff(self, own, other):
        own, other = np.asarray(own, dtype=float), np.asarray(other, dtype=float)
        s = own + other
        return self.b1 * s + self.b2 * s**2 - self.c1 * own - self.c2 * own**2

    def invasion_fitness(self, mutant, resident):
        """s_x(y) = P(y, x) - P(x, x): growth rate of a rare mutant y among residents x."""
        return self.payoff(mutant, resident) - self.payoff(resident, resident)

    def gradient(self, x):
        """Selection gradient D(x) = B'(2x) - C'(x)."""
        return self.b1 + 4 * self.b2 * np.asarray(x, dtype=float) - self.c1 - 2 * self.c2 * np.asarray(x, dtype=float)

    def singular(self) -> float | None:
        """Singular strategy x* with D(x*) = 0, if it lies inside (0, 1)."""
        slope = 4 * self.b2 - 2 * self.c2
        if slope == 0:
            return None
        x = (self.c1 - self.b1) / slope
        return float(x) if 0 < x < 1 else None

    def classify(self) -> str:
        return classify_singular(2 * self.b2 - 2 * self.c2, 4 * self.b2 - 2 * self.c2)


def classify_singular(curvature: float, slope: float) -> str:
    """Type of a singular strategy.

    ``curvature`` is the second derivative of the invasion fitness in the mutant
    trait (negative: no neighbour can invade). ``slope`` is the derivative of the
    selection gradient (negative: neighbours evolve towards it).
    """
    if slope < 0:
        return "continuously stable strategy" if curvature < 0 else "evolutionary branching point"
    return "Garden of Eden" if curvature < 0 else "repeller"


def singular_strategies(invasion_fitness, grid, h: float = 1e-4):
    """Singular strategies of any one-trait model, found numerically.

    ``invasion_fitness(y, x)`` is the growth rate of a mutant y among residents x.
    Returns a list of (x*, type).
    """
    def D(x):
        return (invasion_fitness(x + h, x) - invasion_fitness(x - h, x)) / (2 * h)

    values = [D(x) for x in grid]
    out = []
    for a, b, fa, fb in zip(grid[:-1], grid[1:], values[:-1], values[1:]):
        if fa == 0 or fa * fb < 0:
            x = a if fa == 0 else brentq(D, a, b, xtol=1e-12)
            curvature = (invasion_fitness(x + h, x) - 2 * invasion_fitness(x, x) + invasion_fitness(x - h, x)) / h**2
            slope = (D(x + 10 * h) - D(x - 10 * h)) / (20 * h)
            out.append((float(x), classify_singular(curvature, slope)))
    return out


def simulate_traits(game: ContinuousSnowdrift, x0: float, population: int = 2000, generations: int = 20000,
                    mutation_rate: float = 0.01, mutation_size: float = 0.005, record_every: int = 100, rng=None):
    """Individual-based evolution of investments under proportional imitation.

    In every generation each player compares its mean payoff in the whole
    population with that of one random other player and copies its trait with
    probability proportional to the payoff difference; copies mutate rarely and
    slightly. Returns (times, traits) with one row of traits per record.
    """
    rng = np.random.default_rng(rng)
    x = np.full(population, float(x0))
    times, history = [], []
    # upper bound on payoff differences, used to turn them into probabilities
    corner = game.payoff(np.array([[0.0], [1.0], [0.5]]), np.array([[0.0, 0.5, 1.0]]))
    scale = float(corner.max() - corner.min())
    for t in range(generations + 1):
        if t % record_every == 0:
            times.append(t)
            history.append(np.sort(x))
        m1, m2 = x.mean(), np.mean(x**2)
        pay = game.b1 * (x + m1) + game.b2 * (x**2 + 2 * x * m1 + m2) - game.c1 * x - game.c2 * x**2
        model = rng.integers(population, size=population)
        copy = rng.random(population) < (pay[model] - pay) / scale
        x = np.where(copy, x[model], x)
        mutate = rng.random(population) < mutation_rate
        x = np.where(mutate, np.clip(x + mutation_size * rng.standard_normal(population), 0.0, 1.0), x)
    return np.array(times), np.array(history)
