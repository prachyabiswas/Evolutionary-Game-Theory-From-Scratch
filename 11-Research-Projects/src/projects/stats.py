"""Statistics for simulation output: warm-up, correlated data, confidence intervals."""

from __future__ import annotations

import numpy as np
from scipy.stats import t as student


def autocorrelation_time(x, window: float = 6.0) -> float:
    """Integrated autocorrelation time (1 for independent data), with an automatic window."""
    x = np.asarray(x, dtype=float) - np.mean(x)
    n = len(x)
    if n < 4 or not np.any(x):
        return 1.0
    f = np.fft.rfft(x, 2 * n)
    rho = np.fft.irfft(f * np.conj(f))[:n]
    rho /= rho[0]
    tau = 2 * np.cumsum(rho) - 1
    stop = np.nonzero(np.arange(n) >= window * tau)[0]
    return float(max(1.0, tau[stop[0]] if len(stop) else tau[-1]))


def warm_up(x, blocks: int = 100) -> int:
    """Number of observations to drop at the start (marginal standard error rule).

    The cut minimises the squared standard error of the mean of what remains.
    """
    x = np.asarray(x, dtype=float)
    size = max(1, len(x) // blocks)
    y = x[: size * (len(x) // size)].reshape(-1, size).mean(axis=1)
    half = len(y) // 2
    score = [y[d:].var() / (len(y) - d) for d in range(max(1, half))]
    return int(np.argmin(score)) * size


def mean_ci(x, level: float = 0.95) -> tuple[float, float]:
    """Mean of a correlated series and the half-width of its confidence interval."""
    x = np.asarray(x, dtype=float)
    n = max(2.0, len(x) / autocorrelation_time(x))
    return float(x.mean()), float(student.ppf(0.5 + level / 2, n - 1) * x.std(ddof=1) / np.sqrt(n))


def replicate_ci(values, level: float = 0.95) -> tuple[float, float]:
    """Mean and half-width of the confidence interval from independent runs."""
    v = np.asarray(values, dtype=float)
    return float(v.mean()), float(student.ppf(0.5 + level / 2, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))


def bootstrap_ci(values, statistic=np.mean, level: float = 0.95, draws: int = 2000, seed: int = 0) -> tuple[float, float]:
    """Percentile bootstrap interval of any statistic of independent values."""
    v, rng = np.asarray(values, dtype=float), np.random.default_rng(seed)
    s = [statistic(v[rng.integers(0, len(v), len(v))]) for _ in range(draws)]
    return tuple(float(q) for q in np.quantile(s, [0.5 - level / 2, 0.5 + level / 2]))


def exponent(sizes, values) -> tuple[float, float]:
    """Slope of log(values) against log(sizes) and its standard error: the exponent of a power law."""
    x, y = np.log(np.asarray(sizes, dtype=float)), np.log(np.asarray(values, dtype=float))
    slope, start = np.polyfit(x, y, 1)
    rest = y - slope * x - start
    return float(slope), float(np.sqrt(rest @ rest / max(1, len(x) - 2) / ((x - x.mean()) ** 2).sum()))
