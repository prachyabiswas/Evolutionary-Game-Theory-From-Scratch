# 01 Mathematical Foundations

The tools from dynamical systems, probability and learning theory that every later module relies on. All derivations are done step by step, every analytical claim is checked by a test, and every figure is produced by a script in this folder.

The module goes beyond a standard ODE primer in one respect. It is organised around the mathematics needed to read current research on **strategy update rules, learning agents and time delays** (papers 39–50 of the project reading list). Each chapter ends with a section showing where its tools appear in those papers. Six classic papers from earlier in the list (zero-determinant strategies, multiplayer games, games on graphs and games with environmental feedback) each get a section of their own.

![Hopf bifurcation in a delayed Snowdrift game](figures/fig05_delay_hopf.png)

**A result derived in Chapter 07.** When payoffs are observed with a delay, stable coexistence in the Snowdrift game breaks down at a critical delay. In closed form it is $\tau_c = \frac{\pi}{2}\left(1/D_g + 1/\lvert D_r\rvert\right)$, which simulation confirms.

## Learning outcomes

After this module you can:

- solve and interpret exponential, logistic and two-strategy replicator dynamics;
- classify every symmetric $2\times2$ game by its greed $D_g'$ and fear $D_r'$, and read off its stable states;
- linearise any rest point, classify it by trace and determinant or by Routh–Hurwitz, and recognise when linearisation fails;
- prove stability or cycling with Lyapunov functions and the relative entropy;
- explain how limit cycles are born (Hopf bifurcation) and why delays create them;
- derive the stability threshold $k\tau = \pi/2$ for delay equations and its discrete-time analogue;
- relate multiplicative weights, Cross learning, Q-learning and regularised learning to the replicator equation;
- compute fixation probabilities, stationary distributions and repeated-game payoffs with Markov chains;
- construct zero-determinant strategies (equalizers, extortioners, generous players) and test their evolutionary robustness;
- count and classify the interior rest points of multiplayer games from the sign pattern of their payoffs;
- compute the exact benefit-to-cost threshold for cooperation on any graph from coalescence times;
- analyse games coupled to an environment: constants of motion, heteroclinic cycles and the feedback-speed Hopf bifurcation;
- simulate all of the above and check the simulations against invariants and exact results.

## Contents

| Chapter | Topic | Highlights |
|---|---|---|
| [00](notes/00-notation-and-roadmap.md) | Notation and roadmap | Symbols; map from chapters to papers 39–50 and to six earlier classics |
| [01](notes/01-growth-models.md) | Growth models | Exponential and logistic solutions; the donation game as logistic decay |
| [02](notes/02-one-dimensional-flows.md) | One-dimensional flows | Phase lines, bifurcations, the four classes of $2\times2$ games via $(D_g', D_r')$, multiplayer gain functions |
| [03](notes/03-linear-systems.md) | Linear systems in the plane | Eigenvalues, trace–determinant classification, fragility of centers |
| [04](notes/04-nonlinear-systems-and-jacobians.md) | Nonlinear systems and Jacobians | Hartman–Grobman, Routh–Hurwitz, Rock–Paper–Scissors |
| [05](notes/05-lyapunov-functions-and-invariants.md) | Lyapunov functions and invariants | Relative entropy, ESS stability, cycling in zero-sum games, a constant of motion for a feedback-evolving game |
| [06](notes/06-limit-cycles-and-hopf-bifurcation.md) | Limit cycles and Hopf bifurcation | Normal form, super- and subcritical cases, oscillating cooperation, eco-evolutionary Hopf bifurcation |
| [07](notes/07-delay-differential-equations.md) | Delay differential equations | $k\tau = \pi/2$, delayed Snowdrift game, replicator–mutator with delay, Levin–May bound |
| [08](notes/08-discrete-time-maps.md) | Discrete-time maps | Unit-circle rule, discretisation instability, Hedge vs replicator in zero-sum games |
| [09](notes/09-probability-and-markov-chains.md) | Probability and Markov chains | Fixation probabilities, Fermi and aspiration rules, memory-one and zero-determinant strategies, cooperation on graphs |
| [10](notes/10-learning-dynamics-toolkit.md) | Learning-dynamics toolkit | Softmax, exponential and Q-learning limits, empirical games, inequity aversion |
| [11](notes/11-numerical-methods.md) | Numerical methods | Euler, Heun, RK4, delay solvers, logit coordinates near heteroclinic cycles, checking simulations |

Then work through the [exercises](exercises.md), each with a full solution. All sources are listed in [references.md](references.md).

## Topics

- [x] Exponential and logistic growth
- [x] Equilibria and linear stability in one dimension
- [x] Phase lines and phase planes
- [x] Jacobian matrices, eigenvalues and the Routh–Hurwitz criterion
- [x] Lyapunov functions, constants of motion and relative entropy
- [x] Limit cycles and the Hopf bifurcation
- [x] Delay differential equations and delayed replicator dynamics
- [x] Discrete-time maps and multiplicative weights
- [x] Markov chains, fixation probabilities, Fermi and aspiration updating
- [x] Zero-determinant strategies: equalizers, extortion and generosity
- [x] Multiplayer games: gain functions, sign-change rule, random games
- [x] Games on graphs: random walks, coalescence times, critical $b/c$
- [x] Games with environmental feedback: neutral cycles, heteroclinic cycles, Hopf bifurcation
- [x] Learning dynamics: softmax, regularisation, Q-learning, empirical games
- [x] Numerical solution of ODEs and DDEs in Python

## Figures

| | |
|---|---|
| ![](figures/fig02_phase_lines_2x2.png) | ![](figures/fig04_rps_simplex.png) |
| Four classes of $2\times2$ games (Ch. 02) | Rock–Paper–Scissors on the simplex (Ch. 04–05) |
| ![](figures/fig06_mwu_vs_replicator.png) | ![](figures/fig07_fermi_aspiration.png) |
| Hedge versus replicator in Matching Pennies (Ch. 08) | Fermi rule and aspiration dynamics (Ch. 09) |
| ![](figures/fig09_feedback_games.png) | ![](figures/fig10_zd_and_multiplayer.png) |
| Games with environmental feedback (Ch. 05–06) | ZD strategies and multiplayer gain functions (Ch. 02, 09) |
| ![](figures/fig11_graphs.png) | |
| Cooperation on graphs (Ch. 09) | |

## Code

```
01-Mathematical-Foundations/
├── notes/                 theory, derivations and worked examples (Chapters 00-11)
├── src/foundations/       reusable Python package
│   ├── games.py           2x2 games, dilemma strengths, critical delay
│   ├── odes.py            Euler, Heun and RK4 integrators
│   ├── stability.py       Jacobians, classification, Routh-Hurwitz
│   ├── dde.py             delay differential equations (method of steps)
│   ├── maps.py            discrete replicator, multiplicative weights, KL divergence
│   ├── markov.py          Markov chains, fixation, Fermi and aspiration rules, memory-one and ZD strategies
│   ├── learning.py        softmax, Q-learning dynamics, inequity aversion, sample sizes
│   ├── multiplayer.py     d-player gain functions, interior equilibria, random games
│   ├── feedback.py        games with environmental feedback (Weitz; Tilman et al.)
│   └── graphs.py          random walks, coalescence times, critical b/c on graphs
├── tests/                 83 checks of the claims made in the notes
├── scripts/make_figures.py
├── figures/               all figures used in the notes
├── exercises.md           17 problems with full solutions
└── references.md          sources with DOIs
```

Run from this folder:

```bash
python -m pytest tests              # verify every analytical claim
python scripts/make_figures.py      # regenerate all figures
```

Example:

```python
import sys; sys.path.insert(0, "src")
from foundations.games import Game2x2

snowdrift = Game2x2(R=1.0, S=0.3, T=1.4, P=0.0)
snowdrift.classify()            # "Chicken (Snowdrift)"
snowdrift.interior_equilibrium()  # 0.4286, stable coexistence
snowdrift.critical_delay()        # 9.16, delay at which it starts to oscillate

from foundations.markov import zd_strategy
from foundations.graphs import critical_benefit_cost, cycle_graph

pd = Game2x2(R=3, S=0, T=5, P=1)
zd_strategy(pd, chi=3, kappa=pd.P)        # Press-Dyson extortioner (11/13, 1/2, 7/26, 0)
critical_benefit_cost(cycle_graph(10))    # 2.67: cooperation needs b/c > 8/3 on a 10-cycle
```

Status: complete
