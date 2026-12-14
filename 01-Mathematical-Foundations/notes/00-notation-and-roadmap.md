# 00 · Notation and Roadmap

Evolutionary game theory (EGT) asks how the frequencies of strategies change when individuals copy, learn or reproduce according to payoffs. Almost every model in the field is a **dynamical system**. Usually it is an ordinary differential equation (ODE) on the simplex. Sometimes it is a delay equation, a discrete-time map or a Markov chain. This module builds those tools from first principles. Each chapter ends by showing where the tool is used in current research.

## How to read this module

1. Read the chapters in order. Each one assumes the previous ones.
2. Re-derive every boxed result on paper before reading the next section.
3. Run the matching code in [`src/foundations`](../src/foundations) and the tests in [`tests`](../tests). Every claim that can be checked numerically is checked there.
4. Solve the [exercises](../exercises.md) without looking at the solutions first.

## Notation

| Symbol | Meaning |
|---|---|
| $n$ | number of pure strategies |
| $x = (x_1,\dots,x_n)$ | population state: $x_i$ is the fraction of individuals using strategy $i$ |
| $\Delta_n$ | simplex, the set of $x$ with $x_i \ge 0$ and $\sum_i x_i = 1$ |
| $A = (a_{ij})$ | payoff matrix: $a_{ij}$ is the payoff of strategy $i$ against strategy $j$ |
| $f_i(x) = (Ax)_i$ | expected payoff (fitness) of strategy $i$ in state $x$ |
| $\bar f(x) = x^\top A x$ | mean payoff of the population |
| $R, S, T, P$ | Reward, Sucker, Temptation and Punishment payoffs of a $2\times 2$ game |
| $D_g = T - R,\; D_r = P - S$ | gamble-intending ("greed") and risk-averting ("fear") dilemmas |
| $D_g' ,\, D_r'$ | the same, divided by $R - P$ (universal scaling) |
| $\dot x$ | time derivative $dx/dt$ |
| $x^\ast$ | rest point (equilibrium, fixed point) |
| $J$ | Jacobian matrix of a vector field at a rest point |
| $\tau,\ \Delta$ | trace and determinant of a $2 \times 2$ matrix (Chapter 03) |
| $\tau$ (Chapter 07) | time delay; the meaning is always stated where it is used |
| $\eta$ | step size or learning rate of a discrete-time update |
| $K$, $\beta$, $\omega$ | noise of imitation, inverse temperature, selection intensity |
| $D_{\mathrm{KL}}(p \Vert x)$ | relative entropy (Kullback–Leibler divergence) of $x$ from $p$ |
| $\mathrm{softmax}_\beta(y)$ | $e^{\beta y_i} / \sum_j e^{\beta y_j}$ |

Vectors are columns. $\mathbf 1$ is the vector of ones. Logarithms are natural.

## The one equation to keep in mind

The **replicator equation** (Taylor & Jonker 1978) is the reference model of the field:

```math
\dot x_i = x_i \bigl( f_i(x) - \bar f(x) \bigr), \qquad i = 1, \dots, n .
```

A strategy grows when it earns more than the average. Every chapter in this module is a tool for analysing this equation or one of its relatives:

| Chapter | Tool | What it answers about EGT models |
|---|---|---|
| [01](01-growth-models.md) | Exponential and logistic growth | Why the two-strategy replicator equation is a logistic equation |
| [02](02-one-dimensional-flows.md) | Phase lines, linear stability, bifurcations | Which $2\times2$ games end in cooperation, defection or coexistence; multiplayer games |
| [03](03-linear-systems.md) | Eigenvalues, trace–determinant plane | How rest points look in two dimensions |
| [04](04-nonlinear-systems-and-jacobians.md) | Jacobians, Hartman–Grobman, Routh–Hurwitz | Local stability of interior equilibria (Rock–Paper–Scissors) |
| [05](05-lyapunov-functions-and-invariants.md) | Lyapunov functions, constants of motion, KL divergence | Global stability, ESS, cycling in zero-sum games and feedback games |
| [06](06-limit-cycles-and-hopf-bifurcation.md) | Limit cycles, Hopf bifurcation | How oscillations of cooperation are born, by delay or by environmental feedback |
| [07](07-delay-differential-equations.md) | Delay differential equations | Delayed information and delayed payoffs |
| [08](08-discrete-time-maps.md) | Discrete maps, multiplicative weights | Learning algorithms that update in rounds |
| [09](09-probability-and-markov-chains.md) | Markov chains, Fermi and aspiration rules | Finite populations, fixation, repeated games, ZD strategies, graphs |
| [10](10-learning-dynamics-toolkit.md) | Softmax, entropy, regularised learning | From reinforcement learning to replicator dynamics |
| [11](11-numerical-methods.md) | Integrators, delay solvers, checks | Simulating all of the above correctly, near heteroclinic cycles too |

## Paper map: papers 39–50 of the reading list

These twelve papers (numbers from the project's reading list) are the closest to the research direction of this repository: update rules, learning agents and time delay. The table shows which chapter gives the mathematics each one needs.

| # | Paper | Main mathematical tools | Chapters |
|---|---|---|---|
| 39 | Du, Wu, Altrock & Wang (2014), *Aspiration dynamics of multi-player games in finite populations* | birth–death Markov chains, stationary distributions, weak selection | 09 |
| 40 | Bloembergen, Tuyls, Hennes & Kaisers (2015), *Evolutionary dynamics of multi-agent learning: a survey* | replicator limit of learning, entropy (exploration) terms | 08, 10 |
| 41 | Mertikopoulos & Sandholm (2016), *Learning in games via reinforcement and regularization* | regularised choice maps, softmax, convex analysis | 05, 10 |
| 42 | Leibo et al. (2017), *Multi-agent reinforcement learning in sequential social dilemmas* | empirical payoff matrices, greed and fear | 02, 10 |
| 43 | Bailey & Piliouras (2018), *Multiplicative weights update in zero-sum games* | discrete maps, KL divergence | 05, 08 |
| 44 | Mertikopoulos, Papadimitriou & Piliouras (2018), *Cycles in adversarial regularized learning* | constants of motion, volume preservation, recurrence | 05, 06, 10 |
| 45 | Tuyls et al. (2018), *A generalised method for empirical game theoretic analysis* | meta-games, concentration inequalities | 09, 10 |
| 46 | Hughes et al. (2018), *Inequity aversion improves cooperation in intertemporal social dilemmas* | payoff transformations, exponential smoothing | 02, 10 |
| 47 | Barfuss, Donges & Kurths (2019), *Deterministic limit of temporal difference reinforcement learning for stochastic games* | mean-field limits, maps, softmax policies | 08, 09, 10 |
| 48 | Akata et al. (2025), *Playing repeated games with large language models* | repeated games, memory-one strategies as Markov chains | 09, 10 |
| 49 | Wesson & Rand (2015), *Hopf bifurcations in delayed rock–paper–scissors replicator dynamics* | delay equations, Hopf bifurcation | 04, 06, 07 |
| 50 | Mittal, Mukhopadhyay & Chakraborty (2020), *Evolutionary dynamics of the delayed replicator–mutator equation* | delay equations, mutation, Hopf bifurcation | 02, 06, 07 |


Six earlier papers of the reading list are classics whose mathematics every later paper uses. Each has its own section:

| # | Paper | Main mathematical tools | Section |
|---|---|---|---|
| 18 | Allen et al. (2017), *Evolutionary dynamics on any population structure* | random walks, coalescence times, linear systems | 9.8 |
| 23 | Press & Dyson (2012), *Iterated Prisoner's Dilemma contains strategies that dominate any evolutionary opponent* | Markov chains, determinants, zero-determinant strategies | 9.7 |
| 24 | Stewart & Plotkin (2013), *From extortion to generosity, evolution in the Iterated Prisoner's Dilemma* | fixation under weak selection, robustness | 9.7 |
| 31 | Gokhale & Traulsen (2014), *Evolutionary multiplayer games* | polynomials, Descartes' rule of signs, random games | 2.6 |
| 36 | Weitz et al. (2016), *An oscillating tragedy of the commons in replicator dynamics with game-environment feedback* | constants of motion, heteroclinic cycles | 5.7 |
| 38 | Tilman, Plotkin & Akçay (2020), *Evolutionary games with environmental feedbacks* | Jacobians, Hopf bifurcation, fast–slow systems | 6.7 |

Full citations with DOIs are in [references.md](../references.md).
