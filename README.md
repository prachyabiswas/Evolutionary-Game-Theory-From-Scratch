





# Evolutionary Game Theory From Scratch

A structured, from-the-ground-up study of evolutionary game theory (EGT), built toward original research. The path starts with differential equations and classical game theory, moves through replicator dynamics, evolutionary stability and strategy update rules, and continues to social dilemmas, structured populations, optional and multi-player games, and learning agents.

Every module pairs the mathematics, derived step by step, with Python simulations that reproduce the results numerically, so that each idea can be checked rather than taken on trust.

**At a glance:** 11 modules · 78 chapters of notes · 63 figures, all drawn by scripts · 114 exercises with full solutions · 359 automated tests · 50 research papers from 2011 to 2025, [each mapped to the sections that use it](PAPER-MAP.md)

| | |
|---|---|
| [![Spatial games](08-Evolutionary-Graph-Theory-and-Spatial-Games/figures/fig04_lattices.png)](08-Evolutionary-Graph-Theory-and-Spatial-Games) | [![Group games in space](09-Optional-and-Multi-Player-Games/figures/fig06_spatial_groups.png)](09-Optional-and-Multi-Player-Games) |
| Cooperators and defectors on a lattice ([Module 08](08-Evolutionary-Graph-Theory-and-Spatial-Games)) | Loners, exit and punishment in space ([Module 09](09-Optional-and-Multi-Player-Games)) |
| [![Adaptive dynamics](03-Evolutionarily-Stable-Strategies/figures/fig04_adaptive_dynamics.png)](03-Evolutionarily-Stable-Strategies) | [![Learning without regret](10-Learning-Dynamics-and-AI-Agents/figures/fig02_hedge.png)](10-Learning-Dynamics-and-AI-Agents) |
| One strategy settles or splits into two ([Module 03](03-Evolutionarily-Stable-Strategies)) | Learning without regret can still be chaotic ([Module 10](10-Learning-Dynamics-and-AI-Agents)) |

## Goals

- Build a rigorous understanding of EGT, from first principles to current research models.
- Implement every core model from scratch in Python: replicator dynamics, imitation and aspiration dynamics, stochastic finite-population processes, games on networks and learning agents.
- Reproduce key results from the literature on social dilemmas and the evolution of cooperation.
- Develop original research questions and paper-ready analyses from this foundation.

## Roadmap

| Module | Topic | Main contents | Status |
|---|---|---|---|
| 01 | [Mathematical Foundations](01-Mathematical-Foundations) | Growth models, stability, Jacobians, Lyapunov functions, Hopf bifurcation, delay equations, discrete maps, Markov chains, learning dynamics, ZD strategies, multiplayer games, games on graphs, environmental feedback | Complete |
| 02 | [Classical Game Theory](02-Classical-Game-Theory) | Payoff matrices, dominance, Nash equilibrium, dilemma strengths, social dilemmas, repeated games, bounded rationality | Complete |
| 03 | [Evolutionarily Stable Strategies](03-Evolutionarily-Stable-Strategies) | ESS conditions, invasion barriers, Hawk-Dove, war of attrition, finding every ESS, adaptive dynamics and branching | Complete |
| 04 | [Replicator Dynamics](04-Replicator-Dynamics) | Four derivations, folk theorem, all 2x2 games in closed form, Rock-Paper-Scissors, two populations, critical delay for any number of strategies | Complete |
| 05 | [Strategy Update Rules](05-Strategy-Update-Rules) | Revision protocols, imitation, Fermi rule, aspiration, best response, logit, Smith and BNN dynamics, choosing a rule | Complete |
| 06 | [Finite Populations](06-Finite-Populations) | Moran process, fixation probabilities and times, one-third law, mutation-selection balance, small-mutation limit, diffusion limit | Complete |
| 07 | [Social Dilemmas and Reciprocity](07-Social-Dilemmas-and-Reciprocity) | Five rules, equivalent payoff matrices, universal scaling, social efficiency deficit, memory-one strategies, stochastic games, reputation | Complete |
| 08 | [Evolutionary Graph Theory and Spatial Games](08-Evolutionary-Graph-Theory-and-Spatial-Games) | Amplifiers, lattices, pair approximation, critical ratio on any graph, heterogeneous and multilayer networks, experiments | Complete |
| 09 | [Optional and Multi-Player Games](09-Optional-and-Multi-Player-Games) | Gain function, synergy and discounting, collective risk, loners, punishment and exit, feedback with resources, spatial optional games | Complete |
| 10 | [Learning Dynamics and AI Agents](10-Learning-Dynamics-and-AI-Agents) | Replicator-mutator, Hedge and EXP3, regret, Q-learning, temporal-difference learning, hybrid populations, empirical games, language models | Complete |
| 11 | [Research Projects](11-Research-Projects) | Reproduction table of published results, comparison of update rules on the dilemma plane, delayed updating, optional games with exploration | Complete |

### Suggested paths

- **Complete course:** Modules 01 to 11 in order.
- **Core theory in short:** 02, 04, 05, 06, 07. Look up the mathematics in Module 01 when it is needed.
- **Cooperation on networks:** 02, 05, 06, 08, 09.
- **Learning agents and AI:** Chapter 10 of Module 01, then 04, 05, 10.
- **Starting a research project:** 07, 08 and then 11, which contains methods, reproductions, three small studies and a list of open questions.

## Research Papers

The notes work through fifty research papers next to the classical literature. [PAPER-MAP.md](PAPER-MAP.md) shows what each paper contributes, where it is used, and whether the full text or only the abstract was available. Results are derived again, not copied, and published numbers are recomputed with the code of this repository: 31 of the 32 values in [the register of reproductions](11-Research-Projects/notes/02-reproducing-published-results.md) agree, and the exception is explained there.

## Repository Structure

```
Evolutionary-Game-Theory-From-Scratch/
├── 01-Mathematical-Foundations/
├── 02-Classical-Game-Theory/
├── 03-Evolutionarily-Stable-Strategies/
├── 04-Replicator-Dynamics/
├── 05-Strategy-Update-Rules/
├── 06-Finite-Populations/
├── 07-Social-Dilemmas-and-Reciprocity/
├── 08-Evolutionary-Graph-Theory-and-Spatial-Games/
├── 09-Optional-and-Multi-Player-Games/
├── 10-Learning-Dynamics-and-AI-Agents/
├── 11-Research-Projects/
├── common/                  plotting style shared by all figures
├── PAPER-MAP.md             where each of the fifty papers is used
├── pyproject.toml           makes the code of all modules installable
├── requirements.txt
└── README.md
```

Each module is organised in the same way as it is filled in:

- `README.md`: the module's scope, contents and topic list
- `notes/`: theory, derivations and worked examples, one file per chapter
- `src/`: reusable Python code for the module's models
- `tests/`: automated checks of the analytical results in the notes
- `scripts/` and `figures/`: the code that draws every figure, and the figures
- `data/`: stored results of the longer simulations, where needed
- `exercises.md`: practice problems with full solutions
- `references.md`: sources with DOIs

## Getting Started

```bash
git clone https://github.com/prachyabiswas/Evolutionary-Game-Theory-From-Scratch.git
cd Evolutionary-Game-Theory-From-Scratch

python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                 # makes the packages of all modules importable

python -m pytest                 # about one minute: checks the results quoted in the notes
```

Then try a first model:

```python
import numpy as np
from foundations.games import Game2x2
from spatial import networks, simulate

print(Game2x2(R=2, S=1, T=3, P=0).interior_equilibrium())      # 0.5: cooperators and defectors coexist

lattice = networks.square_lattice(100)                         # Prisoner's Dilemma with four neighbours
start = np.random.default_rng(1).integers(0, 2, 100 * 100)     # 0 = cooperate, 1 = defect
for temptation in (1.01, 1.05):
    shares, _ = simulate.imitation(lattice, [[1, 0], [temptation, 0]], start, K=0.1, sweeps=2000, seed=1)
    print(temptation, shares[-500:, 0].mean().round(2))        # 0.52 and 0.0: clusters survive only a small temptation
```

To redraw the figures of a module, run `python scripts/make_figures.py` in its folder.

## Tools

- Python 3.10 or later
- NumPy and SciPy for numerical computation and ODE integration
- Matplotlib for figures
- NetworkX for games on networks
- Numba for fast simulations (the code also runs without it, but more slowly)
- pytest for the automated checks
- JupyterLab and pandas, optional, for your own experiments

## Author

**Prachya Biswas**
Computer Science, BRAC University, Dhaka, Bangladesh

- GitHub: [prachyabiswas](https://github.com/prachyabiswas)
- LinkedIn: [Prachya Biswas](https://www.linkedin.com/in/prachya-biswas-06715932a)
