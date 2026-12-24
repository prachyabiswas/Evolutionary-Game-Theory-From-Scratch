"""Selection and mutation together: the replicator-mutator equation, without and with delay.

    dx_i/dt = sum_j x_j f_j Q_ji - x_i fbar - mu (n x_i - 1)

``Q`` (rows sum to 1) describes errors at birth, ``mu`` random switching of adults.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp

from foundations.dde import solve_dde


def uniform_errors(n: int, q: float) -> np.ndarray:
    """Copying matrix: correct with probability q, otherwise any other strategy."""
    Q = np.full((n, n), (1.0 - q) / (n - 1))
    np.fill_diagonal(Q, q)
    return Q


def velocity(x, A, Q=None, mu: float = 0.0) -> np.ndarray:
    """Right-hand side of the replicator-mutator equation for the payoff matrix A."""
    x = np.asarray(x, dtype=float)
    f = np.asarray(A, dtype=float) @ x
    born = x * f if Q is None else (x * f) @ np.asarray(Q, dtype=float)
    return born - x * (x @ f) - mu * (len(x) * x - 1.0)


def trajectory(A, x0, t_end: float, Q=None, mu: float = 0.0, points: int = 400):
    """Times and states of the replicator-mutator equation, starting from x0.

    Shares are rescaled to sum 1 inside the right-hand side. Without this step rounding errors grow
    whenever the mean payoff is negative.
    """
    t = np.linspace(0.0, t_end, points)
    sol = solve_ivp(lambda _t, x: velocity(x / x.sum(), A, Q, mu), (0.0, t_end), np.asarray(x0, dtype=float),
                    t_eval=t, rtol=1e-9, atol=1e-12, method="LSODA")
    return t, sol.y.T


def two_strategy_polynomial(A, q: float = 1.0, mu: float = 0.0) -> np.ndarray:
    """Coefficients (highest power first) of dx/dt as a cubic in the share x of strategy 1."""
    (a, b), (c, d) = np.asarray(A, dtype=float)
    return np.array([-(a - b - c + d),
                     q * (a - b + c - d) - 2 * c + 3 * d - b,
                     q * (b - c + 2 * d) + c - 3 * d - 2 * mu,
                     d * (1 - q) + mu])


def two_strategy_rest_points(A, q: float = 1.0, mu: float = 0.0) -> list[tuple[float, bool]]:
    """Rest points in [0, 1] of the two-strategy equation as pairs (x, stable)."""
    p = two_strategy_polynomial(A, q, mu)
    slope = np.polyder(p)
    roots = [r.real for r in np.roots(np.trim_zeros(p, "f"))
             if abs(r.imag) < 1e-9 and -1e-9 <= r.real <= 1 + 1e-9]
    return [(float(np.clip(r, 0, 1)), bool(np.polyval(slope, r) < 0)) for r in sorted(roots)]


def rare_level(A, resident: int, Q=None, mu: float = 0.0) -> np.ndarray:
    """First-order shares of all other strategies near the strict equilibrium ``resident``.

    Inflow divided by disadvantage: (Q_rj a_rr + mu) / (a_rr - a_jr).
    """
    A = np.asarray(A, dtype=float)
    gap = A[resident, resident] - A[:, resident]
    inflow = np.full(len(A), mu) + (0.0 if Q is None else np.asarray(Q)[resident] * A[resident, resident])
    level = np.divide(inflow, gap, out=np.zeros(len(A)), where=gap > 0)
    level[resident] = 1.0 - level.sum()
    return level


def potential(x, A, mu: float) -> float:
    """V = x.Ax / 2 + mu sum log x_i: grows along every solution when A is symmetric and Q = 1."""
    x = np.asarray(x, dtype=float)
    return float(0.5 * x @ np.asarray(A) @ x + mu * np.log(x).sum())


def cyclic_threshold(win: float, loss: float) -> float:
    """Switching rate above which Rock-Paper-Scissors with losses > wins comes to rest: (loss - win)/18."""
    return max(0.0, (loss - win) / 18.0)


def delay_coefficients(A, x: float, q: float = 1.0, mu: float = 0.0,
                       delayed: tuple[bool, bool] = (True, True)) -> tuple[float, float]:
    """(alpha, beta) of the characteristic equation lambda + alpha exp(-lambda tau) = beta.

    ``delayed`` says whether the payoff of strategy 1 and of strategy 2 is computed from old shares.
    """
    (a, b), (c, d) = np.asarray(A, dtype=float)
    f1, f2 = a * x + b * (1 - x), c * x + d * (1 - x)
    now = q * f1 - (1 - q) * f2 - (2 * x * f1 + (1 - 2 * x) * f2) - 2 * mu
    parts = [(a - b) * (q * x - x * x), (c - d) * ((1 - q) * (1 - x) - x * (1 - x))]
    old = sum(p for p, late in zip(parts, delayed) if late)
    now += sum(p for p, late in zip(parts, delayed) if not late)
    return -old, now


def hopf_delay(alpha: float, beta: float) -> float:
    """Smallest delay at which lambda + alpha exp(-lambda tau) = beta has a root on the imaginary axis."""
    if not (alpha > max(0.0, beta) and alpha + beta > 0):
        return float("inf")
    return float(np.arccos(beta / alpha) / np.sqrt(alpha**2 - beta**2))


def delayed_trajectory(A, x0: float, tau: float, t_end: float, q: float = 1.0, mu: float = 0.0,
                       delayed: tuple[bool, bool] = (True, True), dt: float = 0.02):
    """Two strategies whose payoffs are computed from shares that are tau time units old."""
    (a, b), (c, d) = np.asarray(A, dtype=float)

    def rhs(_t, x, old):
        x, old = float(np.ravel(x)[0]), float(np.ravel(old)[0])
        x1, x2 = (old if delayed[0] else x), (old if delayed[1] else x)
        f1, f2 = a * x1 + b * (1 - x1), c * x2 + d * (1 - x2)
        born = q * x * f1 + (1 - q) * (1 - x) * f2
        return np.array([born - x * (x * f1 + (1 - x) * f2) - mu * (2 * x - 1)])

    t, x = solve_dde(rhs, lambda _t: np.array([x0]), tau, t_end, dt)
    return t, np.asarray(x).reshape(len(t), -1)[:, 0]
