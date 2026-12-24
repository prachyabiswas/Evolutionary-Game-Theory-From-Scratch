"""How often does a random symmetric game have an evolutionarily stable strategy?"""

from __future__ import annotations

import numpy as np

from .stability import find_all_ess


def probability_no_pure_ess(n: int) -> float:
    """Exact probability that no pure strategy is a strict equilibrium, (1 - 1/n)^n.

    Pure strategy i is strict when A[i, i] is the largest entry of column i. For
    independent continuous payoffs this has probability 1/n, independently for
    every column. The limit for large n is 1/e.
    """
    return (1.0 - 1.0 / n) ** n


def ess_statistics(n: int, samples: int, rng=None) -> dict:
    """Monte Carlo shares for random n x n games with standard normal payoffs."""
    rng = np.random.default_rng(rng)
    none = no_pure = several = 0
    total = 0
    for _ in range(samples):
        ess = find_all_ess(rng.standard_normal((n, n)))
        pure = [x for x in ess if np.isclose(x.max(), 1.0)]
        none += not ess
        no_pure += not pure
        several += len(ess) > 1
        total += len(ess)
    return {"no_ess": none / samples, "no_pure_ess": no_pure / samples,
            "several": several / samples, "mean_number": total / samples}
