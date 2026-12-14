"""Games whose payoffs depend on an environment that the strategies change.

Both models use a payoff matrix that interpolates between a poor (n = 0) and
a rich (n = 1) environment,

    A(n) = (1 - n) [[R0, S0], [T0, P0]] + n [[R1, S1], [T1, P1]],

with x the frequency of the first strategy (cooperator, or low-impact player)
and the replicator equation x' = x (1 - x) g(x, n).

- Weitz et al. (2016): n' = n (1 - n) [theta x - (1 - x)], strategies on a
  fast time scale 1/eps. The symmetric case has a constant of motion; the
  asymmetric case has a heteroclinic cycle or a stable interior point.
- Tilman, Plotkin & Akcay (2020), decaying resource: n' = eps (x - n). The
  interior point loses stability at eps_crit through a Hopf bifurcation.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.special import expit


@dataclass(frozen=True)
class EnvironmentalGame:
    """Linear eco-evolutionary game with poor (0) and rich (1) payoff matrices."""

    R0: float
    S0: float
    T0: float
    P0: float
    R1: float
    S1: float
    T1: float
    P1: float

    @classmethod
    def weitz_symmetric(cls, R, S, T, P):
        """Weitz et al. Eq. 11: the poor matrix is the rich one with T, P and R, S swapped."""
        return cls(R0=T, S0=P, T0=R, P0=S, R1=R, S1=S, T1=T, P1=P)

    def matrix(self, n: float) -> np.ndarray:
        A0 = np.array([[self.R0, self.S0], [self.T0, self.P0]])
        A1 = np.array([[self.R1, self.S1], [self.T1, self.P1]])
        return (1 - n) * A0 + n * A1

    def payoff_difference(self, x: float, n: float) -> float:
        """g(x, n) = pi_1 - pi_2, the gain from playing strategy 1."""
        A = self.matrix(n)
        return float(x * (A[0, 0] - A[1, 0]) + (1 - x) * (A[0, 1] - A[1, 1]))

    def incentives(self) -> dict:
        """Tilman et al. Eqs. 11-14: incentives to lead or follow a change of strategy."""
        return {
            "Delta1_L": self.T1 - self.R1,  # lead a gold rush (rich, all low-impact)
            "Delta1_H": self.P1 - self.S1,  # follow a gold rush (rich, all high-impact)
            "delta0_L": self.R0 - self.T0,  # follow an environmental movement (poor, all low)
            "delta0_H": self.S0 - self.P0,  # lead an environmental movement (poor, all high)
        }

    def weitz_cycle_condition(self) -> bool:
        """Weitz et al. Eq. 19: (P1 - S1)/(T1 - R1) > (S0 - P0)/(R0 - T0).

        True: the interior point is unstable and orbits approach the heteroclinic
        cycle (1,1) -> (0,1) -> (0,0) -> (1,0). Assumes R0 > T0, S0 > P0, T1 > R1, P1 > S1.
        """
        return (self.P1 - self.S1) / (self.T1 - self.R1) > (self.S0 - self.P0) / (self.R0 - self.T0)


# ----------------------------------------------------------------------
# Weitz et al. (2016): environment enhanced by cooperators, degraded by defectors
# ----------------------------------------------------------------------
def weitz_rhs(game: EnvironmentalGame, theta: float, eps: float):
    """Right-hand side of eps x' = x(1-x) g(x, n), n' = n(1-n)[(1+theta) x - 1]."""

    def f(t, z):
        x, n = z
        dx = x * (1 - x) * game.payoff_difference(x, n) / eps
        dn = n * (1 - n) * ((1 + theta) * x - 1)
        return np.array([dx, dn])

    return f


def weitz_logit_rhs(game: EnvironmentalGame, theta: float, eps: float):
    """The same system in logit coordinates u = ln(x/(1-x)), v = ln(n/(1-n)).

    u' = g(x, n)/eps and v' = (1+theta) x - 1. Orbits that approach the
    boundary of the unit square run off to infinity here instead of being
    rounded onto it, so heteroclinic cycles can be followed numerically.
    """

    def f(t, w):
        x, n = expit(w[0]), expit(w[1])
        return np.array([game.payoff_difference(x, n) / eps, (1 + theta) * x - 1])

    return f


def weitz_interior(theta: float, game: EnvironmentalGame | None = None):
    """Interior fixed point. In the symmetric game it is (1/(1+theta), 1/2)."""
    x = 1.0 / (1.0 + theta)
    if game is None:
        return x, 0.5
    # g(x, n) is linear in n: solve g(x*, n) = 0
    g0, g1 = game.payoff_difference(x, 0.0), game.payoff_difference(x, 1.0)
    return x, g0 / (g0 - g1)


def weitz_invariant(R, S, T, P, theta: float, eps: float):
    """Constant of motion H(x, n) of the symmetric feedback game (R0=T, S0=P, T0=R, P0=S).

    With a = P - S > 0 and b = (T - R) - (P - S) (so a + b = T - R > 0),
    H = ln(n (1 - n)) - eps F(x), where F'(x) = [(1+theta) x - 1] / (x (1-x) (a + b x)).
    Partial fractions give F in closed form.
    """
    a = P - S
    dTR = T - R
    if a <= 0 or dTR <= 0:
        raise ValueError("needs T > R and P > S")
    b = dTR - a

    def F(x):
        if abs(b) < 1e-14:
            return (-np.log(x) - theta * np.log(1 - x)) / a
        return (-np.log(x) / a - theta / dTR * np.log(1 - x)
                + ((1 + theta) * a + b) / (a * dTR) * np.log(a + b * x))

    def H(x, n):
        return np.log(n * (1 - n)) - eps * F(x)

    return H


# ----------------------------------------------------------------------
# Tilman, Plotkin & Akcay (2020): decaying resource
# ----------------------------------------------------------------------
def tilman_rhs(game: EnvironmentalGame, eps: float):
    """x' = x(1-x) g(x, n), n' = eps (x - n)  (their Eq. 10 with the decay rate in eps)."""

    def f(t, z):
        x, n = z
        return np.array([x * (1 - x) * game.payoff_difference(x, n), eps * (x - n)])

    return f


def tilman_interior(game: EnvironmentalGame) -> list:
    """Interior equilibria x* in (0, 1): roots of G(x) = g(x, x), with n* = x*."""
    xs = np.linspace(0.0, 1.0, 3)
    G = [game.payoff_difference(x, x) for x in xs]
    coeffs = np.polyfit(xs, G, 2)  # G is exactly quadratic
    roots = np.roots(coeffs) if abs(coeffs[0]) > 1e-12 else np.roots(coeffs[1:])
    return sorted(float(r.real) for r in roots if abs(r.imag) < 1e-12 and 0 < r.real < 1)


def tilman_eps_crit(game: EnvironmentalGame, x_star: float, h: float = 1e-6) -> float:
    """eps at which the interior point (x*, x*) changes stability.

    The Jacobian is [[x(1-x) g_x, x(1-x) g_n], [eps, -eps]], so the trace
    vanishes at eps_crit = x*(1 - x*) g_x(x*, x*). The point is a candidate
    for a Hopf bifurcation when its determinant, -eps x*(1-x*) G'(x*), is positive.
    """
    g_x = (game.payoff_difference(x_star + h, x_star) - game.payoff_difference(x_star - h, x_star)) / (2 * h)
    return float(x_star * (1 - x_star) * g_x)
