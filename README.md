# Evolutionary Game Theory From Scratch

A structured, from-the-ground-up study of evolutionary game theory (EGT), built toward research on how human behaviour and infectious disease spread shape each other. The path starts with differential equations and classical game theory, moves through replicator dynamics, evolutionary stability and social dilemmas, and ends with behaviour-epidemic models: vaccination games and quarantine and isolation policies.

Every module pairs the mathematics, derived step by step, with Python simulations that reproduce the results numerically, so that each idea can be checked rather than taken on trust.

## Goals

- Build a rigorous understanding of EGT, from first principles to current research models.
- Implement every core model from scratch in Python: replicator dynamics, imitation dynamics, multi-agent simulations and coupled epidemic-game models.
- Reproduce key results from the literature on vaccination and quarantine games.
- Develop original research questions and paper-ready analyses from this foundation.

## Roadmap

| Module | Topic | Main contents | Status |
|---|---|---|---|
| 01 | Mathematical Foundations | Growth models, equilibria, linear stability, phase portraits, Jacobian and eigenvalues | Planned |
| 02 | Classical Game Theory | Payoff matrices, dominance, Nash equilibrium, mixed strategies, social dilemmas | Planned |
| 03 | Evolutionarily Stable Strategies | From rational players to populations, ESS conditions, Hawk-Dove game | Planned |
| 04 | Replicator Dynamics | Replicator equation, folk theorem, full analysis of 2x2 games, Rock-Paper-Scissors | Planned |
| 05 | Strategy Update Rules | Imitation dynamics, pairwise Fermi rule, selection strength, best-response dynamics | Planned |
| 06 | Finite Populations and Networks | Moran process, fixation probability, games on graphs, multi-agent simulation | Planned |
| 07 | Social Dilemmas and Reciprocity | Five rules for cooperation, dilemma strength, public goods game, social efficiency deficit | Planned |
| 08 | Mathematical Epidemiology | SIR, SIS and SEIR models, basic reproduction number, final epidemic size, herd immunity | Planned |
| 09 | Vaccination Games | Vaccination dilemma, effectiveness and efficiency models, risk-assessment update rules | Planned |
| 10 | Quarantine and Isolation Games | SVEIJR model, quarantine versus isolation, joint policies, parameter sweeps | Planned |
| 11 | Research Projects | Reproductions of published models, extensions and original research questions | Planned |

## Repository Structure

```
Evolutionary-Game-Theory-From-Scratch/
├── 01-Mathematical-Foundations/
├── 02-Classical-Game-Theory/
├── 03-Evolutionarily-Stable-Strategies/
├── 04-Replicator-Dynamics/
├── 05-Strategy-Update-Rules/
├── 06-Finite-Populations-and-Networks/
├── 07-Social-Dilemmas-and-Reciprocity/
├── 08-Mathematical-Epidemiology/
├── 09-Vaccination-Games/
├── 10-Quarantine-and-Isolation-Games/
├── 11-Research-Projects/
├── requirements.txt
└── README.md
```

Each module is organised in the same way as it is filled in:

- `README.md`: the module's scope and topic list
- `notes.md`: theory, derivations and worked examples
- `notebooks/`: Jupyter notebooks with simulations and figures
- `src/`: reusable Python code for the module's models
- `exercises.md`: practice problems with full solutions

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
