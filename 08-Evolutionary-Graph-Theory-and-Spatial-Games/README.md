# 08 Evolutionary Graph Theory and Spatial Games

Who meets whom, and who copies whom? This module puts games on graphs. It proves the isothermal theorem, derives the rules $b/c \gt k$ and $b/c \gt k+2$ from one table, solves weak selection on any network exactly, follows clusters on lattices, and compares the models with experiments on more than two thousand people.

![Cooperation in the plane of dilemma strengths](figures/fig05_dilemma_plane.png)

**One plane, five populations.** Long-run cooperation for all $2\times2$ games with $R=1$ and $P=0$. The number above each panel is the average over the plane; without structure it is one half (Chapter 04).

## Learning outcomes

After this module you can:

- decide whether a graph amplifies or suppresses selection, and explain why the answer depends on the update rule;
- derive the critical benefit-to-cost ratio for birth-death, death-birth and imitation updating;
- compute the critical ratio for any network, any kind of social good, one-way relationships and mutation;
- simulate spatial games correctly and read their time courses;
- explain when hubs, coupled layers, changing links or changing games support cooperation;
- judge what experiments say about network reciprocity.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-selection-on-graphs.md) | Selection on graphs | Isothermal theorem, star with $r^2$ and with $r/N$, all graphs up to seven nodes |
| [02](notes/02-games-on-regular-graphs.md) | Games on regular graphs | Three rules from one table, structure coefficient, replicator equation on graphs |
| [03](notes/03-any-structure-any-good.md) | Any structure, any good | General condition, hubs and inequality, one-way edges, mutation |
| [04](notes/04-spatial-games.md) | Lattices | Thresholds by counting, noise, Snowdrift, plane of dilemmas, simulation checklist |
| [05](notes/05-networks-and-experiments.md) | Networks and experiments | Hubs, active linking, two large experiments |
| [06](notes/06-coupled-layers-and-changing-games.md) | Coupled layers, changing games | Interdependent networks, exact two-layer result, game transitions |
| [07](notes/07-cyclic-dominance-in-space.md) | Cyclic dominance | Extinction, law of the weakest, shortcuts and mobility |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Evolutionary graph theory
- [x] Spatial games on lattices
- [x] Network reciprocity
- [x] Games on random, regular and scale-free networks
- [x] Noise and errors in structured populations
- [x] Multi-agent simulation methods
- [x] Social goods and inequality on heterogeneous networks
- [x] Directed, dynamic and multilayer networks
- [x] Game transitions and cyclic dominance in space
- [x] Experiments with human subjects

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 1 Perc et al. (2013) | lattices, triangles and group interactions | 4.2, 6.4 |
| 3 Szolnoki et al. (2014) | cyclic dominance in space | 7 |
| 4 Wang et al. (2015) | multilayer networks | 6.1 |
| 5 Perc et al. (2017), 6 Jusup et al. (2022) | simulation methods, social physics | 4.6 |
| 8 Wang et al. (2013), abstract only | enduring and expanding periods | 4.3 |
| 12 Rand et al. (2011) | experiment with dynamic networks | 5.4 |
| 13 Allen et al. (2012) | mutation on graphs | 3.5 |
| 14 Gracia-Lázaro et al. (2012) | experiment on lattice and network | 5.5 |
| 15 Wang et al. (2013) | interdependent network reciprocity | 6.1 |
| 16 Hindersin & Traulsen (2015) | amplifiers and suppressors | 1.1, 1.5 |
| 17 McAvoy & Hauert (2015) | unequal players | 2.7 |
| 18 Allen et al. (2017) | any population structure | 2.1, 2.4, 3.1 |
| 19 Su et al. (2019) | game transitions | 6.3 |
| 20 McAvoy et al. (2020) | social goods in heterogeneous societies | 3.1, 3.2 |
| 21 Su et al. (2022) | multilayer populations, exact result | 6.2 |
| 22 Su et al. (2022) | one-way relationships | 3.1, 3.4 |

## Figures

| | |
|---|---|
| ![](figures/fig01_amplifiers.png) | ![](figures/fig02_regular_graphs.png) |
| Amplifiers and suppressors (Ch. 01) | Critical ratios (Ch. 02, 03) |
| ![](figures/fig03_social_goods.png) | ![](figures/fig04_lattices.png) |
| Social goods and hubs (Ch. 03) | Lattices (Ch. 04) |
| ![](figures/fig06_layers_and_cycles.png) | |
| Coupled layers and cycles (Ch. 06, 07) | |

## Code

```
08-Evolutionary-Graph-Theory-and-Spatial-Games/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/spatial/           reusable Python package
│   ├── networks.py        graph builders, neighbour lists, all small graphs
│   ├── exact.py           fixation and stationary states on all 2^N states, stars of any size
│   ├── weak.py            weak selection on any network, social goods, one-way edges, mutation, two layers
│   ├── pair.py            structure coefficients, replicator equation on graphs, transitions, active linking
│   ├── lattice.py         deterministic imitation (Nowak and May)
│   └── simulate.py        fast simulations on any network (Numba)
├── tests/                 26 checks of the claims made in the notes
├── scripts/make_figures.py
├── data/                  stored results of the long simulations
├── figures/
├── exercises.md           10 problems with full solutions
└── references.md
```

Run everything from this folder:

```
pip install -r ../requirements.txt
python -m pytest
python scripts/make_figures.py
```

A first example:

```python
import numpy as np
from foundations import graphs
from spatial import exact, networks, simulate, weak

star = graphs.star_graph(7)
print("star, Bd:", exact.classify_graph(star, "bd"), "| star, dB:", exact.classify_graph(star, "db"))

W = graphs.double_star(10)
P = W / W.sum(axis=1, keepdims=True)
for kind in ("pp", "ff", "pf"):
    print(kind, "good, critical b/c on two joined stars:", round(weak.critical_ratio(P, *weak.social_good(W, kind)), 3))

start = (np.random.default_rng(0).random(10_000) < 0.5).astype(int)          # 0 = cooperator
path, state = simulate.imitation(networks.square_lattice(100), [[1, 0], [1.02, 0]], start, K=0.1, sweeps=2000)
print("cooperation on a lattice:", path[-500:, 0].mean().round(2))
```

Status: complete
