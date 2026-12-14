"""Two-strategy symmetric games written with the payoffs R, S, T, P.

Row player payoffs::

            C   D
        C   R   S
        D   T   P

The fraction of cooperators is ``x``. Under the replicator equation

    dx/dt = x (1 - x) [f_C(x) - f_D(x)],

with ``f_C = R x + S (1 - x)`` and ``f_D = T x + P (1 - x)``.

Dilemma strengths follow Wang et al. (2015) and Ito & Tanimoto (2018):
``Dg = T - R`` (gamble-intending dilemma, "greed") and ``Dr = P - S``
(risk-averting dilemma, "fear"), scaled by ``R - P``.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Game2x2:
    """A symmetric two-strategy game with payoffs R, S, T, P."""

    R: float
    S: float
    T: float
    P: float

    def matrix(self) -> np.ndarray:
        """Payoff matrix of the row player, strategies ordered (C, D)."""
        return np.array([[self.R, self.S], [self.T, self.P]], dtype=float)

    # ------------------------------------------------------------------
    # Dilemma strengths
    # ------------------------------------------------------------------
    @property
    def dg(self) -> float:
        """Gamble-intending dilemma (greed), T - R."""
        return self.T - self.R

    @property
    def dr(self) -> float:
        """Risk-averting dilemma (fear), P - S."""
        return self.P - self.S

    def scaled_dilemmas(self) -> tuple[float, float]:
        """Universal scaling parameters (Dg', Dr') = (T - R, P - S) / (R - P).

        Requires R > P, so that mutual cooperation is better than mutual
        defection.
        """
        scale = self.R - self.P
        if scale <= 0:
            raise ValueError("scaled dilemma strengths need R > P")
        return self.dg / scale, self.dr / scale

    # ------------------------------------------------------------------
    # Replicator flow on the unit interval
    # ------------------------------------------------------------------
    def payoff_difference(self, x):
        """f_C(x) - f_D(x) = -Dg x - Dr (1 - x)."""
        x = np.asarray(x, dtype=float)
        return (self.R - self.T) * x + (self.S - self.P) * (1.0 - x)

    def replicator(self, x):
        """Right-hand side of the two-strategy replicator equation."""
        x = np.asarray(x, dtype=float)
        return x * (1.0 - x) * self.payoff_difference(x)

    def interior_equilibrium(self) -> float | None:
        """Interior rest point x* = (P - S) / (R - S - T + P), if it lies in (0, 1)."""
        denom = self.R - self.S - self.T + self.P
        if denom == 0:
            return None
        x_star = (self.P - self.S) / denom
        if 0.0 < x_star < 1.0:
            return float(x_star)
        return None

    def classify(self) -> str:
        """Game class from the signs of Dg and Dr."""
        dg, dr = self.dg, self.dr
        if dg > 0 and dr > 0:
            return "Prisoner's Dilemma"
        if dg > 0 and dr < 0:
            return "Chicken (Snowdrift)"
        if dg < 0 and dr > 0:
            return "Stag Hunt"
        if dg < 0 and dr < 0:
            return "Harmony"
        return "boundary case"

    def stable_states(self) -> list[float]:
        """Asymptotically stable rest points of the replicator equation."""
        stable = []
        if self.dr > 0:  # all defectors resist invasion
            stable.append(0.0)
        if self.dg < 0:  # all cooperators resist invasion
            stable.append(1.0)
        x_star = self.interior_equilibrium()
        if x_star is not None and self.dg > self.dr:
            stable.append(x_star)
        return sorted(stable)

    # ------------------------------------------------------------------
    # Delay
    # ------------------------------------------------------------------
    def delayed_feedback_gain(self) -> float | None:
        """Gain k of the linearised delayed replicator at the interior rest point.

        For dx/dt = x(t)(1 - x(t)) h(x(t - tau)) the perturbation u obeys
        du/dt = -k u(t - tau) with k = -x*(1 - x*) h'(x*).
        """
        x_star = self.interior_equilibrium()
        if x_star is None:
            return None
        slope = (self.R - self.T) - (self.S - self.P)  # h'(x), constant
        return float(-x_star * (1.0 - x_star) * slope)

    def critical_delay(self) -> float | None:
        """Delay at which the interior rest point loses stability (Hopf point).

        Only defined when the interior rest point is stable without delay
        (Chicken / Snowdrift class). Equals pi / (2 k), which simplifies to
        (pi / 2) (1 / Dg + 1 / |Dr|).
        """
        k = self.delayed_feedback_gain()
        if k is None or k <= 0:
            return None
        return float(np.pi / (2.0 * k))


#: Example games used across the notes, figures and tests.
EXAMPLES = {
    "prisoners_dilemma": Game2x2(R=1.0, S=-0.3, T=1.4, P=0.0),
    "chicken": Game2x2(R=1.0, S=0.3, T=1.4, P=0.0),
    "stag_hunt": Game2x2(R=1.0, S=-0.3, T=0.6, P=0.0),
    "harmony": Game2x2(R=1.0, S=0.3, T=0.6, P=0.0),
}
