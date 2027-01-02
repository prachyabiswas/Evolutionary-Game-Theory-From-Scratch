# 06 Finite Populations


Real populations are finite, and in finite populations chance plays a role alongside selection. This module replaces the question "which strategy is stable?" by "how likely is a strategy to take over, how long does it take, and how much time does the population spend with it?"

![Evolutionary cycles of cooperation and defection](figures/fig04_cycle.png)

**Chance can favour cooperation.** In a repeated Prisoner's Dilemma with a small cost for Tit-for-Tat, permanent defection is the only strict equilibrium. A population of 100 with rare mutations nevertheless spends more than half of its time at Tit-for-Tat (Chapter 05).

## Learning outcomes

After this module you can:

- derive the fixation probability of any birth–death process and apply it to the Moran and Fermi processes;
- explain the one-third law and risk dominance as weighted averages of the payoff difference, also for groups;
- compute fixation times and the lifetime of a mixed equilibrium, and judge when that equilibrium is a sensible prediction;
- say in numbers whether selection is weak or strong;
- decide which strategy is more abundant under mutation, and use the rare-mutation limit for many strategies;
- derive the Langevin equation and the deterministic limit, and choose the right level of description.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-moran-process.md) | The Moran process | Fixation formula, neutral level $1/N$ |
| [02](notes/02-games-in-finite-populations.md) | Games in finite populations | One-third law, risk dominance, finite-population ESS |
| [03](notes/03-fixation-times.md) | Fixation times | Four scaling laws, lifetime of coexistence |
| [04](notes/04-pairwise-comparison.md) | Pairwise comparison | Closed form, meaning of weak selection |
| [05](notes/05-mutation-and-selection.md) | Mutation and selection | Abundance theorem, structure coefficient, rare mutations, cycles |
| [06](notes/06-from-finite-to-infinite.md) | From finite to infinite | Langevin equation, diffusion approximation, which description when |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] The Moran process
- [x] Fixation probability and fixation time
- [x] Weak and strong selection
- [x] Stochastic evolutionary game dynamics
- [x] From finite populations to the replicator equation
- [x] Mutation-selection balance and the limit of rare mutations
- [x] Lifetime of coexistence

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 3 Szolnoki et al. (2014), 5 Perc et al. (2017) | finite-size effects in simulations | 3.4 |
| 6 Jusup et al. (2022) | stochastic models in social physics | 6.5 |
| 7 Traulsen & Glynatsi (2023) | finite populations as an extension of the field; caution about rare mutations | 1.5, 5.7 |
| 13 Allen et al. (2012) | structure coefficient with mutation | 5.3 |
| 16 Hindersin & Traulsen (2015) | amplifiers compared with the Moran process | 1.5 |
| 18 Allen et al. (2017), 39 Du et al. (2014) | finite graphs, aspiration dynamics | 6.5 |
| 24 Stewart & Plotkin (2013) | evolutionary robustness | 2.7 |
| 25, 26 Hilbe et al. (2018), 28 Rand & Nowak (2011) | use of the rare-mutation limit | 5.4 |
| 31 Gokhale & Traulsen (2014) | multi-player conditions, fixation times, intermediate selection | 2.5, 3.1, 4.4 |

## Figures

| | |
|---|---|
| ![](figures/fig01_fixation.png) | ![](figures/fig02_times.png) |
| Fixation probabilities (Ch. 01, 02, 04) | Fixation times (Ch. 03) |
| ![](figures/fig03_mutation.png) | ![](figures/fig05_diffusion.png) |
| Mutation-selection balance (Ch. 05) | Diffusion approximation (Ch. 06) |

## Code

```
06-Finite-Populations/
├── notes/                 theory, derivations and worked examples (Chapters 01-06)
├── src/finite/            reusable Python package
│   ├── chains.py          transition probabilities of the Moran and Fermi processes
│   ├── fixation.py        fixation probabilities and times, weak-selection rules
│   ├── mutation.py        stationary distributions, rare mutations, exact three-strategy chain
│   ├── diffusion.py       Langevin equation, Kimura formula, lifetime exponents
│   └── simulate.py        fast individual-based simulation for any number of strategies
├── tests/                 20 checks of the claims made in the notes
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
from finite.fixation import fixation_pair
from finite.mutation import rare_mutation_distribution, repeated_pd_with_cost

stag_hunt = ((4, 0), (3, 2))
print("one cooperator, one defector:", fixation_pair(stag_hunt, N=100, beta=0.1))

A = repeated_pd_with_cost(rounds=10)                  # ALLC, ALLD, TFT
print("shares of time:", rare_mutation_distribution(A, N=100, beta=0.01).round(3))
```

Status: complete
