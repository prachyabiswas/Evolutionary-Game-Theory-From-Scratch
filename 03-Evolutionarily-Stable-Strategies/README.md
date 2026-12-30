
# 03 Evolutionarily Stable Strategies

The shift from rational players to populations, and the stability concept that replaces Nash equilibrium. This module defines evolutionary stability in three equivalent ways, turns it into an exact test that a computer can run, applies it to animal contests, and extends it to strategies that vary continuously.

![Adaptive dynamics of the continuous Snowdrift game](figures/fig04_adaptive_dynamics.png)

**Being stable and being reached are different things.** Both populations start with the same small investment and climb to the same value. In (b) they stay there. In (d) that value is an evolutionary branching point, and the population splits into high investors and free riders (Chapter 06).

## Learning outcomes

After this module you can:

- explain what changes when a strategy is carried by a type instead of chosen by a player;
- test a strategy for evolutionary stability and compute the largest invasion it can repel;
- solve the Hawk–Dove game, explain how ownership settles conflicts, and derive the exponential law of the war of attrition;
- order strict equilibria, ESS, neutrally stable strategies and Nash equilibria, with a counterexample for every reverse implication;
- find all ESS of a small matrix game, also when unused strategies are tied;
- find and classify singular strategies of a continuous trait, and predict evolutionary branching.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-from-players-to-populations.md) | From players to populations | Population states, fitness, sex ratio, why Nash is not enough |
| [02](notes/02-evolutionary-stability.md) | Evolutionary stability | Two conditions, invasion barrier, local superiority, neutral stability |
| [03](notes/03-contests.md) | Contests | Hawk–Dove, Bourgeois, war of attrition |
| [04](notes/04-ess-and-nash.md) | ESS and Nash equilibrium | Hierarchy, support theorem, asymmetric and repeated games |
| [05](notes/05-finding-every-ess.md) | Finding every ESS | Quadratic-form test, copositivity, ESS in random games |
| [06](notes/06-adaptive-dynamics.md) | Continuous strategies | Invasion fitness, convergence stability, evolutionary branching |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] From traditional to evolutionary game theory
- [x] ESS conditions and invasion by mutants
- [x] The Hawk-Dove game and mixed ESS
- [x] The relation between ESS and Nash equilibrium
- [x] Neutral stability and uniform invasion barriers
- [x] An exact algorithm for all ESS of a matrix game
- [x] Adaptive dynamics and evolutionary branching

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 3 Szolnoki et al. (2014) | cyclic dominance when no strategy is stable | 4.7 |
| 5 Perc et al. (2017), 39 Du et al. (2014) | types as learned behaviour | 1.5 |
| 7 Traulsen & Glynatsi (2023) | history and spread of the field | 1.5 |
| 17 McAvoy & Hauert (2015) | sources of asymmetry | 3.5 |
| 24 Stewart & Plotkin (2013), 26 Hilbe et al. (2018), 34 Hauser et al. (2019) | stability in repeated games | 4.5 |
| 31 Gokhale & Traulsen (2014) | equilibria of random games | 5.5 |
| 35 Shen et al. (2021) | cycles created by exit options | 4.7 |
| 36 Weitz et al. (2016), 38 Tilman et al. (2020) | invasion in a changing environment | 6.7 |
| 40 Bloembergen et al. (2015), 45 Tuyls et al. (2018) | ESS of measured games | 5.5 |
| 48 Akata et al. (2025) | conventions and language models | 3.5 |

## Figures

| | |
|---|---|
| ![](figures/fig01_invasion.png) | ![](figures/fig02_contests.png) |
| Invasion barrier and the Hawk–Dove ESS (Ch. 02–03) | Ownership; war of attrition (Ch. 03) |
| ![](figures/fig03_random_games.png) | |
| ESS in random games (Ch. 05) | |

## Code

```
03-Evolutionarily-Stable-Strategies/
├── notes/                 theory, derivations and worked examples (Chapters 01-06)
├── src/ess/               reusable Python package
│   ├── stability.py       Nash and ESS tests, invasion barriers, all ESS of a game
│   ├── hawkdove.py        Hawk-Dove, Bourgeois, war of attrition
│   ├── adaptive.py        continuous Snowdrift game, singular strategies, simulation
│   └── randomgames.py     ESS statistics of random games
├── tests/                 24 checks of the claims made in the notes
├── scripts/make_figures.py
├── figures/
├── exercises.md           8 problems with full solutions
└── references.md          sources with DOIs
```

Run from this folder:

```bash
python -m pytest                    # verify every analytical claim
python scripts/make_figures.py      # regenerate all figures (about half a minute)
```

Example (after `pip install -e ..`, or with `src` on the path):

```python
import numpy as np
from ess.stability import find_all_ess, invasion_barrier, is_ess
from ess.hawkdove import hawk_dove, hawk_dove_bourgeois

find_all_ess(hawk_dove(V=2, C=3))             # [0.667, 0.333]: Hawk with probability V/C
find_all_ess(hawk_dove_bourgeois(V=2, C=3))   # [0, 0, 1]: ownership wins
invasion_barrier([[4, 0], [3, 2]], [1, 0], [0, 1])   # 1/3 in the Stag Hunt
```

Status: complete
