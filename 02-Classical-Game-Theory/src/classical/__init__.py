"""Classical (non-evolutionary) game theory, written from scratch.

- ``bimatrix``    two-player games: expected payoffs, best replies, Nash tests
- ``dominance``   strict dominance by linear programming, iterated elimination
- ``nash``        support enumeration, zero-sum games, 2x2 indifference formulas
- ``symmetric``   welfare, risk dominance and price of anarchy of 2x2 dilemmas
- ``repeated``    discounted repeated games and critical discount factors
- ``bounded``     level-k reasoning and logit (quantal response) equilibria
- ``publicgoods`` social dilemmas with n players, equal or unequal
"""

__all__ = ["bimatrix", "dominance", "nash", "symmetric", "repeated", "bounded", "publicgoods"]
