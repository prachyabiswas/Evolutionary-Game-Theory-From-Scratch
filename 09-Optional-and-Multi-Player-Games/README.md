# 09 Optional and Multi-Player Games

What changes when more than two people play, and when nobody has to? This module develops group games from a single sequence of numbers, applies them to climate risk, voluntary participation, punishment, inequality and common resources, and ends with groups on a lattice.

![Voluntary participation and institutions](figures/fig03_optional.png)

**Freedom helps the stick, not the carrot.** (a) Without institutions cooperators, defectors and loners chase each other in closed cycles. (b, c) With voluntary participation a small penalty is enough for full cooperation, while rewards gain nothing from it (Chapter 04).

## Learning outcomes

After this module you can:

- write any symmetric group game with two strategies as a sequence of gains and count its equilibria with the rule of signs;
- solve public goods games with synergy, thresholds, shared work and collective risk;
- decide which strategy selection favours in finite populations of groups;
- explain why voluntary participation creates cycles and why it makes small penalties effective;
- analyse punishment, second-order free riding and antisocial punishment;
- construct strategies that control the payoffs in a repeated group game, and divide endowments among unequal players;
- simulate group games in space and avoid wrong conclusions from random initial states.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-group-games.md) | Games in groups | Gain function, rule of signs with proof, when groups are more than pairs |
| [02](notes/02-nonlinear-public-goods.md) | Nonlinear benefits | Synergy and discounting, volunteers, collective risk |
| [03](notes/03-groups-in-finite-populations.md) | Finite populations | One-third law for groups, crossing barriers, group size |
| [04](notes/04-voluntary-participation.md) | Voluntary participation | Loners, exit, rewards and penalties |
| [05](notes/05-punishment.md) | Punishment | Second-order free riders, all 24 strategies |
| [06](notes/06-control-inequality-commons.md) | Control, inequality, commons | Group ZD strategies, unequal players, renewable resource |
| [07](notes/07-group-games-in-space.md) | Groups in space | Loners and exit on a lattice, the shield of defectors |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Multi-player games and nonlinear payoffs
- [x] The public goods game
- [x] Multi-player Snowdrift and other group dilemmas
- [x] Optional participation and the loner strategy
- [x] Optional games in well-mixed and structured populations
- [x] Collective risk and climate agreements
- [x] Peer punishment, institutions and antisocial punishment
- [x] Repeated group games and unequal players
- [x] Common resources with inspection

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 1 Perc et al. (2013) | group interactions on lattices | 7.1 |
| 5 Perc et al. (2017) | statistical physics of group games | 7.6 |
| 28 Rand & Nowak (2011) | antisocial punishment, 24 strategies | 5.4 |
| 29 Santos & Pacheco (2011) | collective-risk dilemma | 2.4, 3.2–3.4 |
| 30 Sasaki et al. (2012) | institutions with voluntary participation | 4.5 |
| 31 Gokhale & Traulsen (2014) | theory of multi-player games | 1.1, 1.3, 1.6, 3.2 |
| 32 Hilbe et al. (2014) | control in repeated group games | 6.1 |
| 33 Szolnoki & Perc (2017) | second-order free riding on antisocial punishment | 5.5, 7.2, 7.5 |
| 34 Hauser et al. (2019) | unequal players | 6.2 |
| 35 Shen et al. (2021) | exit option | 4.4, 7.4 |
| 37 Chen & Szolnoki (2018) | common resource with inspection | 6.3 |

## Figures

| | |
|---|---|
| ![](figures/fig01_group_games.png) | ![](figures/fig02_collective_risk.png) |
| Gain functions (Ch. 02) | Collective risk (Ch. 02, 03) |
| ![](figures/fig04_punishment.png) | ![](figures/fig05_control_and_commons.png) |
| Punishment (Ch. 05) | Control, inequality, commons (Ch. 06) |
| ![](figures/fig06_spatial_groups.png) | |
| Groups on a lattice (Ch. 07) | |

## Code

```
09-Optional-and-Multi-Player-Games/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/groups/            reusable Python package
│   ├── gain.py            group games as sequences, rest points, finite populations
│   ├── optional.py        loners, institutions, payoffs by enumeration of all groups
│   ├── punishment.py      peer punishment, 24 strategies, rare-mutation chains
│   ├── repeated.py        zero-determinant strategies in groups, unequal players
│   ├── commons.py         renewable resource with inspection
│   └── lattice.py         public goods game with five strategies on a lattice (Numba)
├── tests/                 18 checks of the claims made in the notes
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
from groups import gain, lattice, punishment

risky = gain.collective_risk(n=6, m=3, risk=1.0, c=0.1)
print("sign changes:", gain.sign_changes(risky))
print("rest points (position, stable):", gain.rest_points(risky))

for kind in ("none", "limited", "full"):
    S = punishment.strategies(kind)
    share, _ = punishment.rare_mutation_shares(punishment.Game(), S)
    print(f"{kind:8s} {len(S):2d} strategies, cooperation {punishment.cooperation(share, S):.2f}")

path, _ = lattice.spatial_public_goods(60, [0, 1, 2], r=3.0, K=0.1, sweeps=1000)     # cooperators, defectors, loners
print("on a lattice:", path[-200:, :3].mean(axis=0).round(2))
```

Status: complete
