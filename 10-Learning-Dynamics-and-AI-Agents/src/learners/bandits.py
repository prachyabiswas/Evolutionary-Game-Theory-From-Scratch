"""Learning from one's own payoffs only: Cross learning, Q-learning, EXP3, lenient and gradient learners."""

from __future__ import annotations

import numpy as np

from foundations.learning import softmax


# --- Cross learning -------------------------------------------------------------------------------

def cross_step(p, action: int, reward: float, alpha: float) -> np.ndarray:
    """Move the mixed strategy p towards the action just used, in proportion to its reward in [0, 1]."""
    p = (1.0 - alpha * reward) * np.asarray(p, dtype=float)
    p[action] += alpha * reward
    return p


def cross_lock_in(r1: float, r2: float, alpha: float, x0: float = 0.5) -> float:
    """Probability that Cross learning ends at action 1 (success rates r1, r2): diffusion formula."""
    k = 2.0 / alpha + 1.0
    if np.isclose(r1, r2):
        return float(x0)
    here = (r1 - (r1 - r2) * x0) / r1
    return float((1.0 - here**k) / (1.0 - (r2 / r1) ** k))


def cross_runs(r1: float, r2: float, alpha: float, x0: float = 0.5, runs: int = 2000,
               steps: int = 200_000, seed: int = 0) -> np.ndarray:
    """Final probability of action 1 for many independent Cross learners facing two success rates."""
    rng = np.random.default_rng(seed)
    x = np.full(runs, float(x0))
    for _ in range(steps):
        first = rng.random(runs) < x
        paid = rng.random(runs) < np.where(first, r1, r2)
        x = np.where(paid, np.where(first, x + alpha * (1 - x), x - alpha * x), x)
        if np.all((x < 1e-6) | (x > 1 - 1e-6)):
            break
    return x


# --- Q-learning -----------------------------------------------------------------------------------

def q_learning(A, B, alpha: float, tau: float, steps: int, x0=None, y0=None,
               adjusted: bool = True, seed: int = 0, record: int = 100) -> tuple[np.ndarray, np.ndarray]:
    """Two stateless Boltzmann Q-learners in the game (A, B); every ``record`` steps their policies are kept.

    With ``adjusted`` the learning rate is divided by the probability of the action (capped at 1).
    """
    rng = np.random.default_rng(seed)
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    q = [np.zeros(A.shape[0]) if x0 is None else tau * np.log(x0),
         np.zeros(A.shape[1]) if y0 is None else tau * np.log(y0)]
    keep_x, keep_y = [], []
    for t in range(steps):
        x, y = softmax(q[0], 1 / tau), softmax(q[1], 1 / tau)
        if t % record == 0:
            keep_x.append(x)
            keep_y.append(y)
        i, j = rng.choice(len(x), p=x), rng.choice(len(y), p=y)
        for table, policy, act, r in ((q[0], x, i, A[i, j]), (q[1], y, j, B[i, j])):
            rate = min(alpha / policy[act], 1.0) if adjusted else alpha
            table[act] += rate * (r - table[act])
    return np.array(keep_x), np.array(keep_y)


def logit_equilibria(A, tau: float, grid: int = 4001) -> list[tuple[float, bool]]:
    """Symmetric logit equilibria (x, stable) of a symmetric 2x2 game at temperature tau."""
    (a, b), (c, d) = np.asarray(A, dtype=float)
    z = np.linspace(-40, 40, grid)
    x = 1.0 / (1.0 + np.exp(-z))
    f = (a * x + b * (1 - x) - c * x - d * (1 - x)) / tau - z
    out = []
    for i in np.nonzero(np.sign(f[:-1]) != np.sign(f[1:]))[0]:
        s = f[i] / (f[i] - f[i + 1])
        zi = z[i] + s * (z[i + 1] - z[i])
        out.append((float(1 / (1 + np.exp(-zi))), bool(f[i] > 0)))
    return out


# --- EXP3 -----------------------------------------------------------------------------------------

def exp3(success, rounds: int, gamma: float, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """EXP3 on a bandit with the given success rates: choice probabilities and payoffs of every round."""
    rng = np.random.default_rng(seed)
    success = np.asarray(success, dtype=float)
    n = len(success)
    log_w = np.zeros(n)
    P, pay = np.empty((rounds, n)), np.empty(rounds)
    for t in range(rounds):
        p = (1 - gamma) * softmax(log_w) + gamma / n
        i = rng.choice(n, p=p)
        r = float(rng.random() < success[i])
        log_w[i] += gamma * r / (n * p[i])
        P[t], pay[t] = p, r
    return P, pay


def exp3_mean_path(success, rounds: int, gamma: float) -> np.ndarray:
    """Replicator dynamics with step gamma/n plus uniform exploration: the drift of EXP3."""
    success = np.asarray(success, dtype=float)
    n = len(success)
    t = np.arange(rounds)[:, None]
    s = softmax_rows(gamma / n * t * success)
    return (1 - gamma) * s + gamma / n


def softmax_rows(z) -> np.ndarray:
    """Softmax of every row."""
    z = np.asarray(z, dtype=float)
    w = np.exp(z - z.max(axis=1, keepdims=True))
    return w / w.sum(axis=1, keepdims=True)


def exp3_bound(rounds: int, n: int) -> float:
    """Expected regret of EXP3 with its best gamma is at most 2 sqrt(e - 1) sqrt(T n ln n)."""
    return float(2 * np.sqrt(np.e - 1) * np.sqrt(rounds * n * np.log(n)))


# --- lenient learning -----------------------------------------------------------------------------

def lenient_payoffs(A, y, kappa: int) -> np.ndarray:
    """Expected best of kappa payoffs for every row, when the co-players are drawn from y."""
    A, y = np.asarray(A, dtype=float), np.asarray(y, dtype=float)
    out = np.empty(len(A))
    for i, row in enumerate(A):
        out[i] = sum(v * (y[row <= v].sum() ** kappa - y[row < v].sum() ** kappa) for v in np.unique(row))
    return out


def lenient_threshold(R: float, S: float, T: float, P: float, kappa: int) -> float:
    """Share of cooperators above which lenient learners cooperate in a Stag Hunt (R > T >= P > S)."""
    return float(1.0 - ((R - T) / ((R - T) + (P - S))) ** (1.0 / kappa))


# --- gradient learners ----------------------------------------------------------------------------

def gradient_path(A, B, x0: float, y0: float, rule: str = "iga", slow: float = 0.25, fast: float = 1.0,
                  dt: float = 0.01, t_end: float = 40.0) -> np.ndarray:
    """Probability of the first action of both players under a gradient learner in a 2x2 game.

    iga: constant rate; wolf: slow when winning and fast when losing; wpl: rate x or 1 - x.
    Winning means earning more than the equilibrium strategy would against the same co-player.
    """
    games = (np.asarray(A, dtype=float), np.asarray(B, dtype=float).T)
    mix = (_mixed(games[1]), _mixed(games[0]))

    def field(z):
        dz = np.empty(2)
        for k, M in enumerate(games):
            own, other = z[k], np.array([z[1 - k], 1 - z[1 - k]])
            grad = float((M[0] - M[1]) @ other)
            if rule == "iga":
                rate = fast
            elif rule == "wolf":
                rate = slow if grad * (own - mix[k]) > 0 else fast
            elif rule == "wpl":
                rate = fast * (own if grad < 0 else 1 - own)
            else:
                raise ValueError("rule must be iga, wolf or wpl")
            dz[k] = rate * grad
        return dz

    z = np.array([x0, y0], dtype=float)
    out = [z]
    for _ in range(int(round(t_end / dt))):
        k1 = field(z)
        k2 = field(z + 0.5 * dt * k1)
        k3 = field(z + 0.5 * dt * k2)
        k4 = field(z + dt * k3)
        z = np.clip(z + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6, 0.0, 1.0)
        out.append(z)
    return np.array(out)


def _mixed(M) -> float:
    """Probability of the first column that makes the row player of M indifferent."""
    top = M[1, 1] - M[0, 1]
    return float(top / (M[0, 0] - M[0, 1] - M[1, 0] + M[1, 1]))
