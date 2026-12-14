# 02 · One-Dimensional Flows

**Goal.** Analyse $\dot x = g(x)$ without solving it, and use the method to classify every symmetric $2 \times 2$ game.

## 2.1 Rest points and the phase line

For $\dot x = g(x)$ the state moves right where $g > 0$ and left where $g < 0$. The zeros $g(x^\ast) = 0$ are **rest points** (equilibria, fixed points). Drawing $g$ against $x$ and marking arrows on the axis gives the **phase line**, which already shows the long-run behaviour from every starting point.

A one-dimensional flow can only move monotonically. A trajectory cannot turn back, because to do so it would have to pass through a zero of $g$, and by uniqueness of solutions a trajectory never reaches a rest point in finite time. So every bounded trajectory converges to a rest point, and **one-dimensional autonomous ODEs have no oscillations**. Mittal et al. (2020, paper 50) use exactly this argument to explain why a two-strategy replicator–mutator equation cannot produce limit cycles until a delay is added (Chapter 07).

## 2.2 Linear stability

Let $x^\ast$ be a rest point and write $x = x^\ast + u$ with $u$ small. A Taylor expansion gives

```math
\dot u = g(x^\ast + u) = \underbrace{g(x^\ast)}_{=0} + g'(x^\ast)\,u + O(u^2) \quad\Longrightarrow\quad u(t) \approx u_0\, e^{g'(x^\ast)\,t}.
```

| $g'(x^\ast)$ | Behaviour near $x^\ast$ |
|---|---|
| $< 0$ | perturbations decay: **asymptotically stable** |
| $> 0$ | perturbations grow: **unstable** |
| $= 0$ | linearisation is silent; look at higher-order terms |

The quantity $1/\lvert g'(x^\ast)\rvert$ is the characteristic time of return or escape.

**Non-hyperbolic examples.** For $\dot x = -x^3$, $\dot x = x^3$ and $\dot x = x^2$ the origin has $g'(0) = 0$. It is stable, unstable and half-stable respectively. Only the sign pattern of $g$ around the rest point decides.

## 2.3 Bifurcations in one dimension

A bifurcation is a qualitative change of the phase line as a parameter $\mu$ crosses a critical value. Three normal forms cover most cases met in EGT:

| Name | Normal form | What happens at $\mu = 0$ |
|---|---|---|
| saddle-node | $\dot x = \mu - x^2$ | two rest points collide and disappear |
| transcritical | $\dot x = \mu x - x^2$ | two rest points exchange stability |
| pitchfork | $\dot x = \mu x - x^3$ | one stable point splits into two stable points and an unstable one |

Bloembergen et al. (2015, paper 40) report a pitchfork in learning dynamics. In the Battle of the Sexes, Boltzmann Q-learning has a single rest point above a critical exploration temperature $\tau_{\text{crit}} \approx 0.729$. Below it there are three rest points, two of them attracting and close to the pure equilibria. Exploration (Chapter 10) acts as a bifurcation parameter.

## 2.4 Classifying all symmetric $2 \times 2$ games

The row player's payoffs are

| | C | D |
|---|---|---|
| **C** | $R$ | $S$ |
| **D** | $T$ | $P$ |

**Step 1: the payoff advantage.** With $f_C = Rx + S(1-x)$ and $f_D = Tx + P(1-x)$,

```math
f_C - f_D = (R - T)\,x + (S - P)(1 - x) = -D_g\, x - D_r\,(1 - x),
```

where $D_g = T - R$ measures **greed** (the gain from exploiting a cooperator) and $D_r = P - S$ measures **fear** (the loss from being exploited). Assuming $R > P$, dividing by $R - P$ only rescales time. In the universal scaling of Wang et al. (2015) and Ito & Tanimoto (2018) this gives

```math
\dot x = -(R - P)\, x (1 - x)\,\bigl[D_g'\, x + D_r'\,(1 - x)\bigr], \qquad D_g' = \frac{T - R}{R - P},\quad D_r' = \frac{P - S}{R - P}.
```

**Step 2: rest points.** $x = 0$, $x = 1$, and the zero of the bracket

```math
x^\ast = \frac{D_r'}{D_r' - D_g'} = \frac{P - S}{R - S - T + P},
```

which lies in $(0,1)$ exactly when $D_g'$ and $D_r'$ have opposite signs.

**Step 3: stability.** Write $g(x) = x(1-x)h(x)$ with $h(x) = f_C - f_D$. Then $g'(0) = h(0)$ and $g'(1) = -h(1)$, and at an interior rest point $g'(x^\ast) = x^\ast(1-x^\ast)h'(x^\ast)$. Substituting:

- $g'(0) = -(R-P)\,D_r'$: all-defect is stable iff $D_r' > 0$ (fear).
- $g'(1) = (R-P)\,D_g'$: all-cooperate is stable iff $D_g' < 0$ (no greed).
- $h'(x) = -(R-P)(D_g' - D_r')$: the interior point is stable iff $D_g' > D_r'$.

**Step 4: the four classes.**

| Class | Signs | Stable states | Meaning |
|---|---|---|---|
| Prisoner's Dilemma | $D_g' > 0,\ D_r' > 0$ | all-D | both greed and fear |
| Chicken (Snowdrift, Hawk–Dove) | $D_g' > 0,\ D_r' < 0$ | interior $x^\ast$ | greed only, so the two strategies coexist |
| Stag Hunt | $D_g' < 0,\ D_r' > 0$ | all-D and all-C (bistable) | fear only, so the outcome depends on the start |
| Harmony | $D_g' < 0,\ D_r' < 0$ | all-C | no dilemma |

![Phase lines of the four game classes](../figures/fig02_phase_lines_2x2.png)

*Figure 2. Phase lines of the four classes for the example games in `foundations.games.EXAMPLES`. Filled circles are stable, open circles unstable.*

**Worked example.** Take $R = 1$, $S = 0.3$, $T = 1.4$, $P = 0$. Then $D_g' = 0.4 > 0$ and $D_r' = -0.3 < 0$, a Chicken game. The interior rest point is $x^\ast = (-0.3)/(-0.3 - 0.4) = 3/7 \approx 0.4286$. Its slope is $g'(x^\ast) = x^\ast(1-x^\ast)\cdot(-(0.4+0.3)) = -\tfrac{3}{7}\cdot\tfrac{4}{7}\cdot 0.7 \approx -0.171 < 0$, so it is stable. Chapter 07 returns to this game: the number $0.171$ sets the critical delay at which this stable coexistence turns into oscillation.

## 2.5 Greed and fear in learning agents

Leibo et al. (2017, paper 42) define a social dilemma by four inequalities on an empirical payoff matrix: $R > P$, $R > S$, $2R > T + S$, and either greed $T > R$ or fear $P > S$. Their plots place games on the plane of fear $P - S$ against greed $T - R$. These are exactly $D_r$ and $D_g$. So the $(D_g', D_r')$ classification above applies unchanged to games whose payoffs are measured from trained agents' policies (Chapter 10).

## Key takeaways

- On a line, the sign pattern of $g$ decides everything; the slope $g'(x^\ast)$ decides local stability.
- One-dimensional autonomous dynamics cannot oscillate.
- For two strategies, the signs of greed $D_g'$ and fear $D_r'$ fix the game class and its outcome.

**Code.** `Game2x2.scaled_dilemmas`, `.interior_equilibrium`, `.classify`, `.stable_states`. **Tests.** `test_classification`, `test_interior_equilibrium_formula`, `test_stable_states_match_signs_of_slope`.
