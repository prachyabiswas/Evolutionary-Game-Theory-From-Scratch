"""Stochastic evolutionary dynamics in finite populations.

- ``chains``      transition probabilities of the Moran and Fermi processes, with and without mutation
- ``fixation``    fixation probabilities, fixation times, weak-selection rules, ESS in finite populations
- ``mutation``    mutation-selection balance and the limit of rare mutations for any number of strategies
- ``diffusion``   drift, noise, the diffusion approximation and lifetimes of coexistence
- ``simulate``    individual-based simulation for any number of strategies
"""

__all__ = ["chains", "fixation", "mutation", "diffusion", "simulate"]
