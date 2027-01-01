# 04 Replicator Dynamics


The central equation of evolutionary game theory: *a strategy grows at a rate equal to its advantage over the average*. This module derives it in four ways, connects it with equilibrium concepts, solves all two-strategy games in closed form, and follows it into cycles, two-population games and delayed feedback.

![Six phase portraits on the simplex](figures/fig02_portraits.png)

**What three strategies can do.** Dominance, bistability, an attractor that is not an ESS, and the three faces of Rock–Paper–Scissors. Filled circles are stable rest points, open circles unstable ones, the grey circle is a centre (Chapters 02, 03 and 05).

## Learning outcomes

After this module you can:

- derive the replicator equation from births, from imitation and from learning, and say which assumptions each story needs;
- simplify a payoff matrix without changing the dynamics, and translate it into a Lotka–Volterra system;
- state and prove the folk theorem, and explain why an attractor need not be an ESS;
- solve every symmetric $2 \times 2$ game completely in terms of greed and fear;
- decide whether a cyclic game converges, cycles or runs to the boundary, and compute the onset of oscillations;
- explain why mixed equilibria lose their stability when players have roles;
- compute the critical delay of any interior equilibrium from its eigenvalues.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-deriving-the-replicator-equation.md) | Deriving the equation | Four derivations, log-ratio rule, formal solution, mean payoff |
| [02](notes/02-simplex-and-transformations.md) | The simplex and payoff transformations | Phase portraits, recentring, Lotka–Volterra equivalence |
| [03](notes/03-rest-points-and-the-folk-theorem.md) | Rest points and the folk theorem | Proofs, relative entropy, a counterexample, time averages |
| [04](notes/04-two-strategies-in-closed-form.md) | Two strategies in closed form | Eigenvalues in $D_g$ and $D_r$, exact solution, phase diagram |
| [05](notes/05-cycles.md) | Rock–Paper–Scissors and cycles | Determinant criterion, heteroclinic visits, Hopf point with mutation |
| [06](notes/06-two-populations.md) | Two populations and asymmetry | Saddles and centres, conserved entropy, ecological asymmetry |
| [07](notes/07-delay.md) | Replicator dynamics with delay | Critical delay for any number of strategies |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Derivation of the replicator equation
- [x] Invariance of the simplex and payoff transformations
- [x] Folk theorem of evolutionary game theory
- [x] Full analysis of 2x2 games: Prisoner's Dilemma, Chicken, Stag Hunt, Trivial
- [x] Dilemma strength parameters Dg and Dr
- [x] Three strategies: Rock-Paper-Scissors and cycles
- [x] Replicator dynamics with time delay
- [x] Two-population dynamics and asymmetric games

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 3 Szolnoki et al. (2014) | cyclic dominance with empty sites and mutation | 5.5, 5.6 |
| 7 Traulsen & Glynatsi (2023) | history and hidden assumptions | 1.8 |
| 9 Wang et al. (2015), 10 Ito & Tanimoto (2018), 11 Arefin et al. (2020) | dilemma strengths and the phase plane | 2.3, 4.6 |
| 17 McAvoy & Hauert (2015) | ecological and genotypic asymmetry | 6.6 |
| 36 Weitz et al. (2016) | limit cycles outside the pure replicator equation | 2.5 |
| 41 Mertikopoulos & Sandholm (2016), 44 Mertikopoulos et al. (2018) | learning by scores, recurrence in zero-sum games | 1.4, 3.6, 6.4 |
| 49 Wesson & Rand (2015), 50 Mittal et al. (2020) | delay | 2.5, 7.6 |

## Figures

| | |
|---|---|
| ![](figures/fig01_two_strategies.png) | ![](figures/fig03_cycles.png) |
| All two-strategy games (Ch. 04) | Heteroclinic cycle and mutation (Ch. 05) |
| ![](figures/fig04_two_populations.png) | ![](figures/fig05_delay.png) |
| Two populations (Ch. 06) | Delay in Rock–Paper–Scissors (Ch. 07) |

## Code

```
04-Replicator-Dynamics/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/replicator/        reusable Python package
│   ├── core.py            vector field, log-coordinate solver, rest points, eigenvalues
│   ├── transforms.py      payoff transformations, recentring, Lotka-Volterra equivalence
│   ├── twostrategy.py     closed-form results for 2x2 games
│   ├── cyclic.py          Rock-Paper-Scissors, heteroclinic visits, May-Leonard model
│   ├── bimatrix.py        two-population dynamics
│   └── delay.py           critical delays and delayed trajectories
├── tests/                 31 checks of the claims made in the notes
├── scripts/make_figures.py
├── figures/
├── exercises.md           9 problems with full solutions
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
from replicator.core import rest_points
from replicator.cyclic import rps
from replicator.delay import rps_critical_delay

for r in rest_points(rps(win=2, loss=1)):
    print(np.round(r.x, 3), r.stability, np.round(r.eigenvalues, 3))
print("critical delay", rps_critical_delay(2, 1))     # 0.2156
```

Status: complete
