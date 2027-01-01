# 10 Learning Dynamics and AI Agents


What happens when individuals do not inherit or imitate strategies but learn them? This module derives the dynamics behind the standard learning algorithms, follows agents into environments that change with their actions, mixes machines with people, and ends with methods to measure agents that nobody can write down as a matrix.

![Learners in social dilemmas](figures/fig05_dilemmas.png)

**Patience changes the game.** The same environment is a Prisoner's Dilemma for impatient learners and a Stag Hunt for patient ones (b), and learners follow the thresholds computed in the notes (c). In repeated games it is the noise of learning that leads to cooperation (d) (Chapter 05).

## Learning outcomes

After this module you can:

- predict how mutation and exploration change the equilibria, cycles and delays of a game;
- prove the regret bound of Hedge and explain why learning without regret can still cycle or become chaotic;
- derive the mean dynamics of Cross learning, Q-learning, EXP3, lenient and gradient learners;
- compute the deterministic limit of temporal-difference learning and test it against noisy agents;
- find the discount factors at which a dilemma with a future turns into coordination or harmony;
- calculate how many bots change the behaviour of a population, whether they are copied or only met;
- estimate payoff tables and strategies from recorded play, with sample sizes and uncertainties.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [01](notes/01-mutation-and-exploration.md) | Mutation and exploration | Inflow over disadvantage, lost equilibria, threshold for cycles, delay with mutation |
| [02](notes/02-hedge-regret-and-cycles.md) | Full information | Regret bound, coarse correlated equilibrium, drift in zero-sum games, chaos with an exact mean |
| [03](notes/03-learning-from-own-payoffs.md) | Own payoffs only | Learning rate as inverse population size, critical temperatures, EXP3, leniency, WoLF |
| [04](notes/04-agents-in-changing-environments.md) | Environments with states | Deterministic limit, reproduction of published regimes, taking turns |
| [05](notes/05-learning-in-social-dilemmas.md) | Social dilemmas | Sequential dilemmas, tipping resource, envy and guilt, noise that helps |
| [06](notes/06-people-and-machines.md) | People and machines | Copied and uncopied bots, thresholds, waiting times, learners among imitators |
| [07](notes/07-measuring-agents.md) | Measuring agents | Empirical games, two kinds of averages, sample sizes, strategies from transcripts, language models |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Selection-mutation (replicator-mutator) dynamics
- [x] Multiplicative weights: Hedge as discrete-time replicator dynamics
- [x] Learning from partial feedback: EXP3
- [x] Reinforcement learning agents in social dilemmas
- [x] Populations mixing rule-based and learning agents
- [x] Regret, cycles and chaos
- [x] Temporal-difference learning in Markov games
- [x] Empirical game-theoretic analysis
- [x] Language models as players

## Research papers used in this module

| Paper of the reading list | Used for | Section |
|---|---|---|
| 40 Bloembergen et al. (2015) | map from learning rules to dynamics | 3.1–3.3, 3.5, 3.6 |
| 41 Mertikopoulos & Sandholm (2016) | general penalties, dominated strategies | 2.3, 2.6 |
| 42 Leibo et al. (2017) | sequential social dilemmas | 5.1 |
| 43 Bailey & Piliouras (2018), abstract only | divergence of multiplicative weights | 2.4 |
| 44 Mertikopoulos et al. (2018) | recurrence in zero-sum games | 2.3 |
| 45 Tuyls et al. (2018a) | empirical games, guarantees, unequal roles | 7.1–7.4 |
| 46 Hughes et al. (2018) | Schelling diagrams, inequity aversion | 5.1, 5.5 |
| 47 Barfuss et al. (2019) | deterministic limit of temporal-difference learning | 4.2–4.5 |
| 48 Akata et al. (2025) | language models in repeated games | 7.6 |
| 49 Wesson & Rand (2015), abstract only | delayed replicator dynamics | 1.6 |
| 50 Mittal et al. (2020) | replicator–mutator equation with delay | 1.1, 1.3, 1.6 |

Papers 3 and 25 are used for comparison in Sections 1.5 and 4.1.

## Figures

| | |
|---|---|
| ![](figures/fig01_mutation.png) | ![](figures/fig02_hedge.png) |
| Mutation and delay (Ch. 01) | Hedge (Ch. 02) |
| ![](figures/fig03_own_payoffs.png) | ![](figures/fig04_states.png) |
| Learning from own payoffs (Ch. 03) | Environments with states (Ch. 04) |
| ![](figures/fig06_bots.png) | ![](figures/fig07_measuring.png) |
| Bots (Ch. 06) | Measuring agents (Ch. 07) |

## Code

```
10-Learning-Dynamics-and-AI-Agents/
├── notes/                 theory, derivations and worked examples (Chapters 01-07)
├── src/learners/          reusable Python package
│   ├── mutation.py        replicator-mutator equation, thresholds, delay
│   ├── hedge.py           Hedge, regret, self-play, population map, choice maps
│   ├── bandits.py         Cross learning, Q-learning, EXP3, lenient and gradient learners
│   ├── temporal.py        Markov games, temporal-difference limit, batches, two published environments
│   ├── social.py          tipping environment, inequity aversion, learners in repeated games
│   ├── hybrid.py          committed agents, bots, learners among imitators
│   └── empirical.py       payoff tables, sample sizes, strategies from transcripts
├── tests/                 29 tests of the results in the notes
├── scripts/make_figures.py  draws every figure
├── data/                  stored results of the longer simulations
├── figures/               generated figures
├── exercises.md           11 problems with solutions
└── references.md          sources with DOIs
```

Run from this folder, after `pip install -r ../requirements.txt`:

```bash
python -m pytest tests                   # check the results in the notes
python scripts/make_figures.py           # redraw all figures
```

First example (run it inside `src/`, with Module 01's `src/` on the Python path, or anywhere after `pip install -e ..`):

```python
from learners import social, temporal

env = social.tipping_game()                        # two players, a resource that can collapse
print(social.tipping_thresholds())                 # (0.775..., 0.961...): cooperation possible, defection impossible

start = temporal.policies([[0.6, 0.6], [0.5, 0.5]])
for gamma in (0.7, 0.97):
    end = temporal.learn(env, start, 5000, 0.2, 5.0, gamma, "actor-critic", 1e-9)[-1]
    print(gamma, end[:, 0, 0].round(3))            # [0. 0.] and [1. 1.]
```

Status: complete
