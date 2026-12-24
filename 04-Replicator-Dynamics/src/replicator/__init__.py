"""The replicator equation and its relatives, written from scratch.

- ``core``       the vector field, trajectories in log coordinates, rest points and their stability
- ``transforms`` payoff transformations, Lotka-Volterra equivalence, moving a rest point to the centre
- ``twostrategy`` two strategies in closed form: eigenvalues, exact solution, basins
- ``cyclic``     Rock-Paper-Scissors, heteroclinic cycles, cyclic dominance with mutation
- ``bimatrix``   two populations playing an asymmetric game
- ``delay``      critical delays of interior rest points and delayed trajectories
"""

__all__ = ["core", "transforms", "twostrategy", "cyclic", "bimatrix", "delay"]
