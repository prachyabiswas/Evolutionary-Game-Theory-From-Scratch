# 11 Research Projects

The course ends where research begins. This module recomputes published results in one place, carries out three small studies that combine the tools of the earlier modules, and shows how a question becomes a study and a study becomes a paper.

![Old information in finite populations](figures/fig04_delay.png)

**Old news destroys coexistence.** Players who react to outdated information amplify every fluctuation (b), oscillate beyond a critical delay (c), and lose one of two coexisting strategies much sooner (d). With 40 players and information at half the critical delay, the lifetime of coexistence falls from 26,000 to 870 rounds of updating (Chapter 04).

## Learning outcomes

After this module you can:

- turn a topic into a question that can fail, and write a model sheet that somebody else could program;
- decide how long, how large and how often to simulate, and give error bars that take correlations into account;
- reproduce a published number, state a tolerance, and find the reason when it does not agree;
- compare mechanisms with a fair control;
- test a program against exact solutions, from a delay equation to the Ising model;
- check whether a question is already answered, and word a claim so that the evidence can carry it.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-from-question-to-study.md) | From a question to a study | Model sheet, warm-up, correlation time, planning of runs, fair controls, checklist |
| [02](notes/02-reproducing-published-results.md) | Reproducing published results | Register of 32 claims, 31 confirmed, one approximation explained, lessons from disagreements |
| [03](notes/03-does-the-update-rule-matter.md) | Study A: update rules | Imitation, aspiration and learning on a lattice, two exact checks, map of all dilemmas |
| [04](notes/04-old-news-in-small-populations.md) | Study B: old news | Variance under delay, exact cycle, lifetime of coexistence |
| [05](notes/05-freedom-and-exploration.md) | Study C: freedom and exploration | Loners on a lattice, control with equal supply, synergy, income |
| [06](notes/06-open-questions-and-writing.md) | Open questions and writing | Ten questions with first experiments, literature check, parts of a paper, strength of claims |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Reproducing published results on social dilemmas and cooperation
- [x] Comparing update rules: imitation, aspiration and learning agents
- [x] Delayed strategy updating and the stability of mixed equilibria
- [x] Optional games with exploration in structured populations
- [x] Paper-ready figures and analyses
- [x] Planning simulations: warm-up, correlated data, confidence intervals, fair controls
- [x] Open questions and the structure of a paper

## Main results of the three studies

- **Study A.** Without strong payoff effects, players who only look at themselves ignore the network they live in; the argument holds for any graph. With weak noise, players with an aspiration level respond to a lattice much like imitators: more cooperation in Stag Hunts, less in Chicken, no gain in the Prisoner's Dilemma. Softmax learners do not respond.
- **Study B.** Delay multiplies the variance of the shares by a factor that diverges at the critical delay. Beyond it the population oscillates with a period of four delays. The lifetime of coexistence still grows exponentially with the size of the population, but at the critical delay the rate is more than four times smaller than without delay.
- **Study C.** On a lattice the right to stay away supports cooperation even if every tenth decision is random; in a mixed population it is worth almost nothing for pairwise games. A comparison without a fair control would have hidden part of the effect.

The studies are small and were made for learning. Chapter 06 lists what is missing before they could be submitted, and which published work is closest.

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 3, 5, 11, 13, 18–23, 25, 28–30, 34, 39, 40, 45, 47, 50 | 25 entries in the register of reproductions | 2.3–2.5 |
| 16, 28, 33, 35, 36, 44 | reproduction of qualitative results | 2.6 |
| 1 Perc et al. (2013), 33 Szolnoki & Perc (2017), 35 Shen et al. (2021) | group games and exit options in space | 5.1, 5.7 |
| 7 Traulsen & Glynatsi (2023) | reproducibility, choice of models, open questions | 1.9, 2.1, 3.1, 6.1, 6.7 |
| 9 Wang et al. (2015), abstract only; 10 Ito & Tanimoto (2018) | plane of dilemma strengths | 1.7, 2.5 |
| 11 Arefin et al. (2020) | welfare gap as a research question | 6.2 |
| 14 Gracia-Lázaro et al. (2012) | experiments with people on networks | 3.8 |
| 39 Du et al. (2014), 40 Bloembergen et al. (2015) | aspiration and learning rules | 3.1, 3.3 |
| 49 Wesson & Rand (2015), abstract only; 50 Mittal et al. (2020) | delay in infinite populations | 4.1 |

Where every paper of the reading list is used in the whole course is shown in [PAPER-MAP.md](../PAPER-MAP.md).

## Figures

| | |
|---|---|
| ![](figures/fig01_statistics.png) | ![](figures/fig02_reproductions.png) |
| Statistics of simulations (Ch. 01) | Published values and ours (Ch. 02) |
| ![](figures/fig03_rules.png) | ![](figures/fig05_exploration.png) |
| Three update rules (Ch. 03) | Freedom and exploration (Ch. 05) |

## Code

```
11-Research-Projects/
├── notes/                 method, reproductions, three studies, writing (Chapters 01-06)
├── src/projects/          reusable Python package
│   ├── stats.py           warm-up, correlation time, confidence intervals, exponents
│   ├── reproduce.py       register of published claims with functions that recompute them
│   ├── rules.py           Study A: three update rules, mixed and on a lattice, exact checks
│   ├── delay.py           Study B: delayed information, variance, cycle, lifetimes
│   └── exploration.py     Study C: loners with exploration and the fair control
├── tests/                 50 tests, including every exact entry of the register
├── scripts/make_figures.py  draws every figure
├── data/                  stored results of the longer simulations
├── figures/               generated figures
├── exercises.md           12 problems with solutions
└── references.md          sources with DOIs
```

Run from this folder, after `pip install -r ../requirements.txt`:

```bash
python -m pytest tests                   # check the results in the notes
python scripts/make_figures.py           # redraw all figures
```

The register can be recomputed from anywhere after `pip install -e ..`:

```bash
python -m projects.reproduce             # 31 of 32 published values agree
```

First example (run it after `pip install -e ..`):

```python
from foundations.games import Game2x2
from projects import delay, exploration

snowdrift = Game2x2(R=2, S=1, T=3, P=0)
feedback = delay.feedback(snowdrift, beta=1.0)[1]
print(delay.critical_delay(feedback))              # 6.283...: with older news an infinite population oscillates

for tau in (3.14, 6.28):                           # mean lifetime of coexistence, 40 players
    print(tau, delay.lifetimes(snowdrift, 1.0, tau, N=40, runs=100, limit=100_000).mean())   # about 870 and 100

for third in ("loner", "defector"):                # voluntary game and its fair control, 10% random decisions
    path = exploration.lattice(1.3, 0.1, third=third, sweeps=1500)
    print(third, exploration.late_mean(path)[0].round(2))                                     # 0.2 and 0.04
```

Status: complete
