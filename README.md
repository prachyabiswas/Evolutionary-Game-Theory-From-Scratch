





# Evolutionary Game Theory From Scratch

A structured, from-the-ground-up study of evolutionary game theory (EGT), built toward original research. The path starts with differential equations and classical game theory, moves through replicator dynamics, evolutionary stability and strategy update rules, and continues to social dilemmas, structured populations, optional and multi-player games, and learning agents.

Every module pairs the mathematics, derived step by step, with Python simulations that reproduce the results numerically, so that each idea can be checked rather than taken on trust.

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
| 11 | Research Projects | Reproductions of published models, extensions and original research questions | Planned |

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
├── requirements.txt
└── README.md
```

Each module is organised in the same way as it is filled in:

- `README.md`: the module's scope, contents and topic list
- `notes/`: theory, derivations and worked examples, one file per chapter
- `src/`: reusable Python code for the module's models
- `tests/`: automated checks of the analytical results in the notes
- `scripts/` and `figures/`: the code that draws every figure, and the figures
- `notebooks/`: Jupyter notebooks for interactive exploration, where useful
- `exercises.md`: practice problems with full solutions
- `references.md`: sources with DOIs

## Getting Started

```bash
git clone https://github.com/prachyabiswas/Evolutionary-Game-Theory-From-Scratch.git
cd Evolutionary-Game-Theory-From-Scratch

python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

jupyter lab
```

## Tools

- Python 3.10 or later
- NumPy and SciPy for numerical computation and ODE integration
- Matplotlib for figures
- pandas for organising simulation output
- NetworkX for games on networks
- JupyterLab for interactive notebooks

## Author

**Prachya Biswas**
Computer Science, BRAC University, Dhaka, Bangladesh

- GitHub: [prachyabiswas](https://github.com/prachyabiswas)
- LinkedIn: [Prachya Biswas](https://www.linkedin.com/in/prachya-biswas-06715932a)
