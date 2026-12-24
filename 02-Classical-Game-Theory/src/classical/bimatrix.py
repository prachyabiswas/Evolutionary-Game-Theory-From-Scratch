"""Two-player games in strategic form."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass(frozen=True)
class BimatrixGame:
    """Row player earns ``A[i, j]`` and column player ``B[i, j]`` when they play (i, j)."""

    A: np.ndarray
    B: np.ndarray
    rows: tuple = field(default=())
    cols: tuple = field(default=())

    def __post_init__(self):
        A, B = np.asarray(self.A, dtype=float), np.asarray(self.B, dtype=float)
        if A.ndim != 2 or A.shape != B.shape:
            raise ValueError("A and B must be matrices of the same shape")
        object.__setattr__(self, "A", A)
        object.__setattr__(self, "B", B)
        object.__setattr__(self, "rows", tuple(self.rows) or tuple(range(A.shape[0])))
        object.__setattr__(self, "cols", tuple(self.cols) or tuple(range(A.shape[1])))

    @classmethod
    def symmetric(cls, A, names=()):
        """Symmetric game: both players have the same strategies and B = A^T."""
        A = np.asarray(A, dtype=float)
        return cls(A, A.T, tuple(names), tuple(names))

    @classmethod
    def zero_sum(cls, A):
        A = np.asarray(A, dtype=float)
        return cls(A, -A)

    # ------------------------------------------------------------------
    def payoffs(self, x, y) -> tuple[float, float]:
        """Expected payoffs x^T A y and x^T B y of the mixed profile (x, y)."""
        x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
        return float(x @ self.A @ y), float(x @ self.B @ y)

    def row_best_replies(self, y, tol: float = 1e-9) -> list[int]:
        """Pure strategies of the row player that maximise (A y)_i."""
        u = self.A @ np.asarray(y, dtype=float)
        return [int(i) for i in np.flatnonzero(u >= u.max() - tol)]

    def column_best_replies(self, x, tol: float = 1e-9) -> list[int]:
        """Pure strategies of the column player that maximise (B^T x)_j."""
        u = np.asarray(x, dtype=float) @ self.B
        return [int(j) for j in np.flatnonzero(u >= u.max() - tol)]

    def regret(self, x, y) -> float:
        """Largest gain any player can get by deviating alone.

        Zero exactly at Nash equilibria. A profile with regret at most epsilon
        is called an epsilon-Nash equilibrium.
        """
        x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
        u, v = self.payoffs(x, y)
        return float(max((self.A @ y).max() - u, (x @ self.B).max() - v))

    def is_nash(self, x, y, tol: float = 1e-9) -> bool:
        return self.regret(x, y) <= tol

    def pure_nash(self) -> list[tuple[int, int]]:
        """All pure profiles from which nobody gains by deviating alone."""
        best_row = self.A >= self.A.max(axis=0, keepdims=True) - 1e-12
        best_col = self.B >= self.B.max(axis=1, keepdims=True) - 1e-12
        return [(int(i), int(j)) for i, j in np.argwhere(best_row & best_col)]

    def pareto_efficient(self) -> list[tuple[int, int]]:
        """Pure profiles that no other pure profile weakly improves for both players."""
        points = [(i, j) for i in range(self.A.shape[0]) for j in range(self.A.shape[1])]

        def beaten(p):
            a, b = self.A[p], self.B[p]
            return any(self.A[q] >= a and self.B[q] >= b and (self.A[q] > a or self.B[q] > b)
                       for q in points)

        return [p for p in points if not beaten(p)]


#: Example games used in the notes.
EXAMPLES = {
    "prisoners_dilemma": BimatrixGame.symmetric([[3, 0], [5, 1]], ("C", "D")),
    "stag_hunt": BimatrixGame.symmetric([[4, 0], [3, 2]], ("Stag", "Hare")),
    "chicken": BimatrixGame.symmetric([[3, 1], [4, 0]], ("Swerve", "Straight")),
    "battle_of_the_sexes": BimatrixGame([[2, 0], [0, 1]], [[1, 0], [0, 2]], ("Opera", "Match"), ("Opera", "Match")),
    "matching_pennies": BimatrixGame.zero_sum([[1, -1], [-1, 1]]),
    "rock_paper_scissors": BimatrixGame.zero_sum([[0, -1, 1], [1, 0, -1], [-1, 1, 0]]),
}
