# 02 Classical Game Theory

The language of games: players, strategies, payoffs and equilibria. This module treats the classical theory as a toolbox for evolutionary game theory (EGT). It keeps the parts that survive when rational players are replaced by populations, writes every result in terms of greed $D_g'$ and fear $D_r'$, and shows where pure reasoning stops being a good model of behaviour.

![Welfare and efficiency loss](figures/fig02_welfare.png)

**Two numbers describe every symmetric 2x2 dilemma.** Dots in (a) mark where evolution stops, and (b) shows how much welfare is lost there. In the Chicken class the loss has the closed form $D_g'(1 + D_r')/(D_g' - D_r')$, derived in Chapter 04.

## Learning outcomes

After this module you can:

- write a game in strategic form and tell which changes of its payoffs matter;
- find dominated strategies, also those dominated only by mixtures, and eliminate them iteratively;
- compute all Nash equilibria of a small game with the indifference principle and support enumeration, and solve zero-sum games by linear programming;
- compute the social optimum, the efficiency loss and the risk-dominant equilibrium of any symmetric $2\times2$ game;
- recognise a social dilemma with two or many players, equal or unequal;
- compute how patient players must be for Grim, Tit-for-Tat and Win-Stay Lose-Shift to sustain cooperation;
- explain where full rationality fails and compute logit equilibria.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-games-strategies-payoffs.md) | Games, strategies and payoffs | Bimatrix games, mixed strategies, which numbers matter |
| [02](notes/02-dominance-and-best-replies.md) | Dominance and best replies | Dominance by mixtures, iterated elimination, limited reasoning |
| [03](notes/03-nash-equilibrium.md) | Nash equilibrium | Indifference principle, existence, support enumeration, minimax, estimated games |
| [04](notes/04-symmetric-2x2-games.md) | Symmetric 2x2 games | Welfare, efficiency loss, payoff versus risk dominance |
| [05](notes/05-social-dilemmas.md) | Social dilemmas | Definitions, public goods, cooperation among unequals |
| [06](notes/06-repeated-games.md) | Repeated games | Critical discount factors in terms of greed and fear, folk theorem, known last round |
| [07](notes/07-bounded-rationality.md) | Bounded rationality | Level-k, logit equilibrium, from reasoning to selection |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Strategic-form games and payoff matrices
- [x] Dominance and best replies
- [x] Nash equilibrium
- [x] Mixed strategies and expected payoffs
- [x] Symmetric 2x2 games and the Prisoner's Dilemma
- [x] Social dilemmas
- [x] Repeated games and discounting
- [x] Bounded rationality and logit equilibrium

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 7 Traulsen & Glynatsi (2023) | outlook of the field | 7.5 |
| 10 Ito & Tanimoto (2018), 11 Arefin et al. (2020) | dilemma strength, social efficiency deficit | 4.3, 4.5 |
| 17 McAvoy & Hauert (2015), 20 McAvoy, Allen & Nowak (2020) | asymmetric games, kinds of social goods | 1.6, 5.6 |
| 25 Hilbe et al. (2018), 32 Hilbe et al. (2014) | stochastic games, definition of multiplayer dilemmas | 6.6, 5.2 |
| 34 Hauser et al. (2019) | cooperation among unequals | 5.4, 6.6 |
| 40 Bloembergen et al. (2015), 41 Mertikopoulos & Sandholm (2016) | logit rest points, dominated strategies under learning | 7.5, 2.6 |
| 42 Leibo et al. (2017), 45 Tuyls et al. (2018) | social-dilemma inequalities, equilibria of estimated games | 5.1, 3.6 |
| 46 Hughes et al. (2018) | social preferences | 7.3 |
| 48 Akata et al. (2025) | language models in $2\times2$ games | 1.6, 6.5, 7.1 |

## Figures

| | |
|---|---|
| ![](figures/fig01_best_replies.png) | ![](figures/fig03_repeated_games.png) |
| Best replies and equilibria (Ch. 03) | Critical discount factors; unequal players (Ch. 05–06) |
| ![](figures/fig04_bounded_rationality.png) | |
| Logit equilibria and level-k reasoning (Ch. 07) | |

## Code

```
02-Classical-Game-Theory/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/classical/         reusable Python package
│   ├── bimatrix.py        two-player games, best replies, regret, Pareto efficiency
│   ├── dominance.py       dominance by linear programming, iterated elimination
│   ├── nash.py            support enumeration, 2x2 formulas, zero-sum games
│   ├── symmetric.py       welfare, social optimum, efficiency loss, risk dominance
│   ├── repeated.py        discounted repeated games, critical discount factors
│   ├── bounded.py         level-k reasoning, logit equilibria
│   └── publicgoods.py     linear public goods among equal and unequal players
├── tests/                 37 checks of the claims made in the notes
├── scripts/make_figures.py
├── figures/
├── exercises.md           9 problems with full solutions
└── references.md          sources with DOIs
```

Run from this folder:

```bash
python -m pytest                    # verify every analytical claim
python scripts/make_figures.py      # regenerate all figures
```

Example (after `pip install -e ..`, or with `src` and the `src` folder of Module 01 on the path):

```python
from classical.bimatrix import EXAMPLES
from classical.nash import support_enumeration
from classical.repeated import grim_threshold, tft_threshold, wsls_threshold
from foundations.games import Game2x2

support_enumeration(EXAMPLES["battle_of_the_sexes"])   # two pure equilibria and a mixed one

pd = Game2x2(R=3, S=0, T=5, P=1)
grim_threshold(pd), tft_threshold(pd), wsls_threshold(pd)   # 0.5, 0.667, 1.0
```

Status: complete
