# 07 Social Dilemmas and Reciprocity


Why does cooperation survive, and how strong is a social dilemma? This module derives the five classical mechanisms from one condition, turns each of them into a map of the plane of greed and fear, explains the universal scaling of dilemma strength, and follows reciprocity from repeated games through changing environments to social norms.

![Each mechanism transforms the plane of dilemma strengths](figures/fig01_maps.png)

**Mechanisms as maps.** The colour shows the class of a game after a mechanism has been applied. Reciprocity removes greed but not fear; kin selection, group selection and networks remove both; guilt helps and envy hurts (Chapter 02).

## Learning outcomes

After this module you can:

- state the single condition behind all mechanisms for cooperation and derive the five rules from it;
- write the equivalent payoff matrix of each mechanism and predict which game classes it can reach;
- prove why dilemma strengths must be divided by $R - P$, and translate between the parametrisations of the literature;
- compute the social efficiency deficit of any pairwise game;
- compute payoffs of memory-one strategies, recognise partners and rivals, and simulate their evolution;
- analyse repeated games in a changing environment;
- explain which social norms stabilise cooperation by reputation, and why image scoring does not.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-five-rules.md) | Five rules | One condition for all mechanisms, group selection from two Moran processes |
| [02](notes/02-equivalent-games.md) | Mechanisms as maps | Equivalent matrices, affine maps, guilt and envy |
| [03](notes/03-universal-scaling.md) | Universal scaling | A short proof, dictionary of parametrisations |
| [04](notes/04-social-efficiency-deficit.md) | Social efficiency deficit | General formula in the dilemma plane |
| [05](notes/05-direct-reciprocity.md) | Direct reciprocity | Sixteen strategies, partners and rivals |
| [06](notes/06-changing-games.md) | Changing games | Stochastic games, 256 strategies |
| [07](notes/07-reputation-and-norms.md) | Reputation and norms | Search over 4096 combinations, the leading eight |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] The five rules for the evolution of cooperation
- [x] Equivalent payoff matrices for each mechanism
- [x] Universal scaling of dilemma strength
- [x] Social efficiency deficit
- [x] Memory-one strategies, partners and rivals
- [x] Stochastic games
- [x] Social norms and the leading eight

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 2 Rand & Nowak (2013), abstract only | evidence for the five mechanisms | 1.9, 5.6, 7.6 |
| 6 Jusup et al. (2022) | assortment as the common feature of all mechanisms | 1.2, 3.3 |
| 9 Wang et al. (2015), abstract only | universal scaling | 3.2 |
| 10 Ito & Tanimoto (2018) | equivalent matrices and game-class changes | 2.1–2.3 |
| 11 Arefin et al. (2020) | social efficiency deficit | 3.5, 4 |
| 19 Su et al. (2019), 36 Weitz et al. (2016), 37 Chen & Szolnoki (2018), 38 Tilman et al. (2020) | other forms of feedback | 6.5 |
| 23 Press & Dyson (2012), 24 Stewart & Plotkin (2013) | extortion and generosity | 5.3 |
| 25 Hilbe et al. (2018) | stochastic games | 6 |
| 26 Hilbe et al. (2018) | partners and rivals | 5.3, 5.4 |
| 27 Santos et al. (2018), abstract only | simple norms | 7.5 |
| 34 Hauser et al. (2019) | reciprocity among unequal players | 5.5 |
| 46 Hughes et al. (2018) | inequity aversion | 2.4 |
| 48 Akata et al. (2025) | language models in repeated games | 5.6 |

## Figures

| | |
|---|---|
| ![](figures/fig02_scaling_and_deficit.png) | ![](figures/fig03_memory.png) |
| Scaling and efficiency deficit (Ch. 03, 04) | Memory-one strategies (Ch. 05) |
| ![](figures/fig04_stochastic_games.png) | ![](figures/fig05_norms.png) |
| Stochastic games (Ch. 06) | The leading eight (Ch. 07) |

## Code

```
07-Social-Dilemmas-and-Reciprocity/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/reciprocity/       reusable Python package
│   ├── scaling.py         equivalent matrices, affine maps, group selection
│   ├── deficit.py         social efficiency deficit
│   ├── memory.py          memory-one strategies in repeated and stochastic games
│   └── norms.py           reputations, social norms, search for stable norms
├── tests/                 18 checks of the claims made in the notes
├── scripts/make_figures.py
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
from foundations.games import Game2x2
from reciprocity.memory import donation, evolved_cooperation, pure_strategies
from reciprocity.norms import search
from reciprocity.scaling import affine_map

print("direct reciprocity, w = 0.6:", affine_map("direct", 1.0, 0.5, 0.6))        # Prisoner's Dilemma -> Stag Hunt

S = pure_strategies(error=0.001)
rate, share = evolved_cooperation(S, donation(3, 1), N=100, beta=1.0)
print("cooperation of 16 memory-one strategies at b/c = 3:", round(rate, 3))

print("stable cooperative norms:", len(search()))                                 # 8
```

Status: complete
