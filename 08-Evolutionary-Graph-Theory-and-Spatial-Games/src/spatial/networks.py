"""Graphs as neighbour lists: node i has the neighbours nbr[ptr[i]:ptr[i + 1]]."""

from __future__ import annotations

import networkx as nx
import numpy as np


def neighbour_lists(G):
    """(ptr, nbr) of a networkx graph with nodes 0..N-1 or of an adjacency matrix."""
    if not isinstance(G, nx.Graph):
        G = nx.from_numpy_array(np.asarray(G))
    lists = [sorted(G.neighbors(i)) for i in range(G.number_of_nodes())]
    ptr = np.concatenate([[0], np.cumsum([len(v) for v in lists])]).astype(np.int64)
    return ptr, np.array([j for v in lists for j in v], dtype=np.int64)


def square_lattice(L: int, moore: bool = False):
    """L x L lattice with periodic boundaries, 4 (von Neumann) or 8 (Moore) neighbours."""
    steps = [(-1, 0), (1, 0), (0, -1), (0, 1)] + ([(-1, -1), (-1, 1), (1, -1), (1, 1)] if moore else [])
    r, c = np.divmod(np.arange(L * L), L)
    nbr = np.stack([((r + a) % L) * L + (c + b) % L for a, b in steps], axis=1)
    return np.arange(0, L * L * len(steps) + 1, len(steps), dtype=np.int64), nbr.reshape(-1).astype(np.int64)


def random_regular(N: int, k: int, seed: int = 0):
    return neighbour_lists(nx.convert_node_labels_to_integers(nx.random_regular_graph(k, N, seed=seed)))


def scale_free(N: int, k: int, seed: int = 0):
    """Barabasi-Albert network with mean degree k (even)."""
    return neighbour_lists(nx.barabasi_albert_graph(N, k // 2, seed=seed))


def connected_graphs(n: int) -> list[np.ndarray]:
    """Adjacency matrices of all connected graphs with n <= 7 nodes, up to isomorphism."""
    from networkx.generators.atlas import graph_atlas_g
    return [nx.to_numpy_array(G) for G in graph_atlas_g() if G.number_of_nodes() == n and nx.is_connected(G)]
