"""Mathematical foundations for evolutionary game theory.

Small, dependency-light building blocks used throughout this repository:

- ``games``     two-strategy games, dilemma strengths and replicator flows
- ``odes``      fixed-step integrators (Euler, Heun, RK4)
- ``stability`` Jacobians, eigenvalue classification, Routh-Hurwitz test
- ``dde``       solver for delay differential equations (method of steps)
- ``maps``      discrete-time dynamics: discrete replicator, multiplicative weights
- ``markov``    Markov chains, fixation probabilities, Fermi and aspiration rules,
                memory-one and zero-determinant strategies
- ``learning``  softmax choice, entropy, learning dynamics and payoff transforms
- ``multiplayer`` d-player gain functions, interior equilibria, random games
- ``feedback``  games coupled to a changing environment (Weitz; Tilman et al.)
- ``graphs``    random walks, coalescence times and (b/c)* on graphs
"""

__all__ = ["games", "odes", "stability", "dde", "maps", "markov", "learning",
           "multiplayer", "feedback", "graphs"]
