"""A common resource that is harvested by law-abiding and violating users (Chen & Szolnoki 2018).

x is the share of cooperators (law-abiding), y the amount of the resource:

    x' = x (1 - x) (p beta - alpha b_m y / R_m)
    y' = r y (1 - y / R_m) - N b_m (y / R_m) [1 + (1 - x) alpha]
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp


@dataclass(frozen=True)
class Commons:
    r: float = 0.6             # growth rate
    N: float = 1000            # users
    Rm: float = 1000           # carrying capacity
    p: float = 0.5             # detection probability
    beta: float = 0.5          # fine
    alpha: float = 0.5         # severity of a violation
    bm: float = 0.5            # legal harvest at full capacity

    @property
    def e_c(self) -> float:
        """Harvest rate if all users cooperate."""
        return self.N * self.bm / self.Rm

    @property
    def e_d(self) -> float:
        """Harvest rate if all users violate the rule."""
        return self.e_c * (1 + self.alpha)

    def field(self, t, state):
        x, y = state
        return [x * (1 - x) * (self.p * self.beta - self.alpha * self.bm * y / self.Rm),
                self.r * y * (1 - y / self.Rm) - self.N * self.bm * y / self.Rm * (1 + (1 - x) * self.alpha)]

    def fixed_points(self) -> dict[str, tuple[float, float]]:
        """All fixed points with a non-negative resource."""
        out = {"empty, D": (0.0, 0.0), "empty, C": (1.0, 0.0)}
        if self.r > self.e_d:
            out["D"] = (0.0, self.Rm * (1 - self.e_d / self.r))
        if self.r > self.e_c:
            out["C"] = (1.0, self.Rm * (1 - self.e_c / self.r))
        y = self.p * self.beta * self.Rm / (self.alpha * self.bm)
        x = 1 + 1 / self.alpha - self.r * (1 - y / self.Rm) / (self.e_c * self.alpha)
        if 0 < x < 1 and 0 < y < self.Rm:
            out["mixed"] = (x, y)
        return out

    def is_stable(self, point) -> bool:
        x, y = point
        J = np.array([
            [(1 - 2 * x) * (self.p * self.beta - self.alpha * self.bm * y / self.Rm), -x * (1 - x) * self.alpha * self.bm / self.Rm],
            [self.e_c * self.alpha * y, self.r * (1 - 2 * y / self.Rm) - self.e_c * (1 + (1 - x) * self.alpha)]])
        return bool(np.linalg.eigvals(J).real.max() < 0)

    def trajectory(self, x0: float, y0: float, t_end: float = 200.0, points: int = 2000) -> np.ndarray:
        sol = solve_ivp(self.field, (0, t_end), [x0, y0], t_eval=np.linspace(0, t_end, points), rtol=1e-9, atol=1e-9)
        return sol.y.T
