# 05 Strategy Update Rules


A payoff matrix says what people earn, not what they do about it. This module makes the second half of the model explicit. It describes individual behaviour by revision protocols, derives the population dynamics of every common rule, and shows which conclusions depend on the rule.

![One game under six update rules](figures/fig02_same_game.png)

**One game, six rules.** Rock–Paper–Scissors with win 1 and loss 2, started near the centre. Imitation runs to the boundary, best responses run into the Shapley triangle, logit, Smith and BNN dynamics cycle, and aspiration comes to rest (Chapters 02 to 05).

## Learning outcomes

After this module you can:

- write any behavioural rule as a revision protocol and derive its mean dynamic;
- derive the dynamics of the Fermi rule and say what its noise parameter changes and what it does not;
- predict which strategy aspiration dynamics favours, and construct games in which imitation and aspiration disagree;
- solve best-response dynamics exactly and compute the corners of the Shapley triangle;
- find the critical noise of logit choice in coordination and cyclic games;
- explain why innovative dynamics can sustain strictly dominated strategies;
- simulate a finite population under any protocol, and choose and report an update rule.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-revision-protocols.md) | Revision protocols | One formula for all rules, imitation versus innovation |
| [02](notes/02-imitation-and-the-fermi-rule.md) | Imitation and the Fermi rule | tanh dynamics, weak and strong selection, closed orbits by symmetry |
| [03](notes/03-aspiration.md) | Aspiration | Weak-selection criterion, conflict with imitation, lock-in of two learners |
| [04](notes/04-best-response-and-logit.md) | Best response and logit | Exact paths, Shapley triangle, critical noise |
| [05](notes/05-innovation-and-dominated-strategies.md) | Innovative dynamics | Smith, BNN, survival of dominated strategies |
| [06](notes/06-from-rules-to-populations.md) | From rules to populations | Agent-based simulation, human updating, checklist |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Imitation dynamics and pairwise proportional imitation
- [x] The pairwise Fermi rule and selection strength
- [x] From the Fermi rule to the replicator equation
- [x] Aspiration dynamics
- [x] Best-response dynamics and fictitious play
- [x] Bounded rationality in population models
- [x] Logit, Smith and Brown-von Neumann-Nash dynamics
- [x] Finite populations of agents and the mean dynamic

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 1, 4, 15, 33 (spatial models), 13, 18, 19, 21, 22 (graph theory) | strong versus weak selection in practice | 2.6 |
| 5 Perc et al. (2017) | Fermi rule and logit rule in public goods games | 1.6, 2.6, 4.4 |
| 7 Traulsen & Glynatsi (2023) | hidden assumptions, distance between models and human behaviour | 1.6, 6.3 |
| 12 Rand et al. (2011), 14 Gracia-Lázaro et al. (2012) | human behaviour on networks | 6.3 |
| 31 Gokhale & Traulsen (2014) | imitation in multi-player games | 3.3 |
| 35 Shen et al. (2021) | strong selection in spatial simulations | 2.6 |
| 39 Du et al. (2014) | aspiration dynamics: rule, criterion, threshold public goods | 1.5, 3.1–3.5 |

## Figures

| | |
|---|---|
| ![](figures/fig01_rules.png) | ![](figures/fig03_aspiration.png) |
| Imitation rules and outcomes (Ch. 02) | Aspiration (Ch. 03) |
| ![](figures/fig04_dominated.png) | ![](figures/fig05_agents.png) |
| A dominated strategy survives (Ch. 05) | Agents, mean dynamic, noise (Ch. 04, 06) |

## Code

```
05-Strategy-Update-Rules/
├── notes/                 theory, derivations and worked examples (Chapters 01-06)
├── src/updating/          reusable Python package
│   ├── protocols.py       nine revision protocols and their mean dynamics
│   ├── fermi.py           two-strategy results for the Fermi rule
│   ├── aspiration.py      aspiration dynamics, exact finite populations, two learners
│   ├── bestreply.py       exact best-response paths, fictitious play, Shapley triangle, logit
│   └── agents.py          simulation of a finite population under any protocol
├── tests/                 23 checks of the claims made in the notes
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
from replicator.cyclic import rps
from updating import protocols as pr

A = rps(win=1, loss=2)
for name, rule in [("Fermi", pr.fermi(2.0)), ("Smith", pr.smith), ("logit", pr.logit(5.0))]:
    t, X = pr.solve(rule, A, [0.4, 0.33, 0.27], 200, points=2000, max_step=0.1)
    print(name, "smallest share in the long run:", X[-500:].min().round(3))
```

Status: complete
