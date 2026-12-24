"""Evolution and games on graphs.

- ``networks``   graph builders and a compact neighbour-list format for fast simulation
- ``exact``      exact fixation probabilities and stationary states on small graphs (2^N states)
- ``weak``       weak-selection theory: any graph, directed graphs, social goods, mutation
- ``pair``       structure coefficients, replicator equation on graphs, game transitions, link reciprocity
- ``simulate``   individual-based simulation: imitation on any graph, coupled layers, conditional cooperators
- ``lattice``    deterministic imitation on lattices (Nowak & May 1992)
"""

__all__ = ["networks", "exact", "weak", "pair", "simulate", "lattice"]
