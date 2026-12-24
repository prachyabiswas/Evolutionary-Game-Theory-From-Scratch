"""Strategy update rules and the population dynamics they generate.

- ``protocols``    revision protocols and their mean dynamics
- ``fermi``        two-strategy results for the Fermi rule
- ``aspiration``   aspiration dynamics, comparison with imitation, reinforcement of two learners
- ``bestreply``    best-response dynamics, fictitious play, Shapley triangle, logit equilibria
- ``agents``       stochastic simulation of a finite population that follows a protocol
"""

__all__ = ["protocols", "fermi", "aspiration", "bestreply", "agents"]
