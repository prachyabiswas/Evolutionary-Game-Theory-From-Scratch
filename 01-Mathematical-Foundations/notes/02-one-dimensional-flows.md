# 02 · One-Dimensional Flows

**Goal.** Analyse $\dot x = g(x)$ without solving it, and use the method to classify every symmetric $2 \times 2$ game.

## 2.1 Rest points and the phase line

For $\dot x = g(x)$ the state moves right where $g \gt 0$ and left where $g \lt 0$. The zeros $g(x^\ast) = 0$ are **rest points** (equilibria, fixed points). Drawing $g$ against $x$ and marking arrows on the axis gives the **phase line**, which already shows the long-run behaviour from every starting point.

A one-dimensional flow can only move monotonically. A trajectory cannot turn back, because to do so it would have to pass through a zero of $g$, and by uniqueness of solutions a trajectory never reaches a rest point in finite time. So every bounded trajectory converges to a rest point, and **one-dimensional autonomous ODEs have no oscillations**. Mittal et al. (2020, paper 50) use exactly this argument to explain why a two-strategy replicator–mutator equation cannot produce limit cycles until a delay is added (Chapter 07).

## 2.2 Linear stability

Let $x^\ast$ be a rest point and write $x = x^\ast + u$ with $u$ small. A Taylor expansion gives

```math
\dot u = g(x^\ast + u) = \underbrace{g(x^\ast)}_{=0} + g'(x^\ast)\,u + O(u^2) \quad\Longrightarrow\quad u(t) \approx u_0\, e^{g'(x^\ast)\,t}.
```

| $g'(x^\ast)$ | Behaviour near $x^\ast$ |
|---|---|
| $\lt 0$ | perturbations decay: **asymptotically stable** |
| $\gt 0$ | perturbations grow: **unstable** |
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

where $D_g = T - R$ measures **greed** (the gain from exploiting a cooperator) and $D_r = P - S$ measures **fear** (the loss from being exploited). Assuming $R \gt P$, dividing by $R - P$ only rescales time. In the universal scaling of Wang et al. (2015) and Ito & Tanimoto (2018) this gives

```math
\dot x = -(R - P)\, x (1 - x)\,\bigl[D_g'\, x + D_r'\,(1 - x)\bigr], \qquad D_g' = \frac{T - R}{R - P},\quad D_r' = \frac{P - S}{R - P}.
```

**Step 2: rest points.** $x = 0$, $x = 1$, and the zero of the bracket

```math
x^\ast = \frac{D_r'}{D_r' - D_g'} = \frac{P - S}{R - S - T + P},
```

which lies in $(0,1)$ exactly when $D_g'$ and $D_r'$ have opposite signs.

**Step 3: stability.** Write $g(x) = x(1-x)h(x)$ with $h(x) = f_C - f_D$. Then $g'(0) = h(0)$ and $g'(1) = -h(1)$, and at an interior rest point $g'(x^\ast) = x^\ast(1-x^\ast)h'(x^\ast)$. Substituting:

- $g'(0) = -(R-P)\thinspace D_r'$: all-defect is stable iff $D_r' \gt 0$ (fear).
- $g'(1) = (R-P)\thinspace D_g'$: all-cooperate is stable iff $D_g' \lt 0$ (no greed).
- $h'(x) = -(R-P)(D_g' - D_r')$: the interior point is stable iff $D_g' \gt D_r'$.

**Step 4: the four classes.**

| Class | Signs | Stable states | Meaning |
|---|---|---|---|
| Prisoner's Dilemma | $D_g' \gt 0,\ D_r' \gt 0$ | all-D | both greed and fear |
| Chicken (Snowdrift, Hawk–Dove) | $D_g' \gt 0,\ D_r' \lt 0$ | interior $x^\ast$ | greed only, so the two strategies coexist |
| Stag Hunt | $D_g' \lt 0,\ D_r' \gt 0$ | all-D and all-C (bistable) | fear only, so the outcome depends on the start |
| Harmony | $D_g' \lt 0,\ D_r' \lt 0$ | all-C | no dilemma |

![Phase lines of the four game classes](../figures/fig02_phase_lines_2x2.png)

**Figure 2.** Phase lines of the four classes for the example games in `foundations.games.EXAMPLES`. Filled circles are stable, open circles unstable.

**Worked example.** Take $R = 1$, $S = 0.3$, $T = 1.4$, $P = 0$. Then $D_g' = 0.4 \gt 0$ and $D_r' = -0.3 \lt 0$, a Chicken game. The interior rest point is $x^\ast = (-0.3)/(-0.3 - 0.4) = 3/7 \approx 0.4286$. Its slope is $g'(x^\ast) = x^\ast(1-x^\ast)\cdot(-(0.4+0.3)) = -\tfrac{3}{7}\cdot\tfrac{4}{7}\cdot 0.7 \approx -0.171 \lt 0$, so it is stable. Chapter 07 returns to this game: the number $0.171$ sets the critical delay at which this stable coexistence turns into oscillation.

## 2.5 Greed and fear in learning agents

Leibo et al. (2017, paper 42) define a social dilemma by four inequalities on an empirical payoff matrix: $R \gt P$, $R \gt S$, $2R \gt T + S$, and either greed $T \gt R$ or fear $P \gt S$. Their plots place games on the plane of fear $P - S$ against greed $T - R$. These are exactly $D_r$ and $D_g$. So the $(D_g', D_r')$ classification above applies unchanged to games whose payoffs are measured from trained agents' policies (Chapter 10).

## 2.6 More than two players: the gain function (paper 31)

Public goods, volunteering and group hunting involve more than two individuals at once. Gokhale & Traulsen (2014, paper 31) review the theory of such multiplayer games. Take two strategies, A and B, and groups of $d$ players. An A-player whose $d - 1$ co-players include $k$ A-players earns $a_k$; a B-player in the same position earns $b_k$ ($k = 0, \dots, d-1$). If groups form at random from a large population in which A has frequency $x$, the number of A co-players is binomial, so

```math
f_A - f_B = g(x) = \sum_{k=0}^{d-1}\binom{d-1}{k}\,x^k(1-x)^{d-1-k}\,\beta_k, \qquad \beta_k = a_k - b_k ,
```

and the replicator equation becomes $\dot x = x(1-x)\thinspace g(x)$. The function $g$ is called the **gain function**. For $d = 2$, $\beta_0 = S - P$ and $\beta_1 = R - T$, and $g$ is the straight line of Section 2.4.

**Step 1: at most $d - 1$ interior rest points.** $g$ is a polynomial of degree at most $d - 1$. To find its roots, divide by $(1-x)^{d-1}$ and set $y = x/(1-x)$, which maps $(0,1)$ onto $(0,\infty)$:

```math
\frac{g(x)}{(1-x)^{d-1}} = \sum_{k=0}^{d-1}\binom{d-1}{k}\,\beta_k\,y^k .
```

Each positive root $y^\ast$ gives an interior rest point $x^\ast = y^\ast/(1+y^\ast)$.

**Step 2: the sign-change rule.** The coefficients $\binom{d-1}{k}\beta_k$ have the same signs as the $\beta_k$. By Descartes' rule of signs, the number of interior rest points is at most the number of sign changes in $(\beta_0, \dots, \beta_{d-1})$, and differs from it by an even number. One sign change therefore means exactly one interior rest point, and no sign change means none.

**Step 3: stability alternates.** A simple root $x^\ast$ is stable when $g'(x^\ast) \lt 0$. Between two neighbouring simple roots $g$ keeps one sign, so stable and unstable rest points alternate. At the edges, $g(0) = \beta_0$ and $g(1) = \beta_{d-1}$: all-B can be invaded when $\beta_0 \gt 0$, and all-A when $\beta_{d-1} \lt 0$.

**Worked examples** (Figure 10b in Chapter 09).

- *Volunteer's dilemma.* Everyone in the group receives $b$ if at least one member volunteers, and a volunteer pays $c$, with $b \gt c \gt 0$. Then $\beta_0 = b - c \gt 0$ and $\beta_k = -c$ for $k \ge 1$: one sign change. Summing the binomial terms gives $g(x) = b(1-x)^{d-1} - c$, so $x^\ast = 1 - (c/b)^{1/(d-1)}$, which is stable. For $b = 2$, $c = 1$ this is $0.5$ for $d = 2$, $0.159$ for $d = 5$ and $0.074$ for $d = 10$: in larger groups each member volunteers less often.
- *Linear public goods game.* Each cooperator pays $c$; the total is multiplied by $r$ and shared among all $d$ players. A cooperator gets back only $r/d$ of its own contribution, so $\beta_k = c(r/d - 1)$ for every $k$ and $g(x) = -c(1 - r/d)$ is constant. Defection wins whenever $r \lt d$, and there is no interior rest point.
- *Three interior rest points.* $\beta = (1, -3, 3, -1.2)$ with $d = 4$ has three sign changes, and `interior_equilibria` finds three rest points: $x^\ast \approx 0.113$ (stable), $0.509$ (unstable) and $0.864$ (stable). A two-player game with two strategies can never show two stable mixtures like this.

**Step 4: random games.** If all payoffs are drawn independently from one continuous distribution, how many interior rest points should one expect? Gokhale & Traulsen summarise the known answers. For two-player games with $n$ strategies, an isolated interior equilibrium exists with probability $2^{1-n}$, and a stable one with probability at most $2^{-n}$ (exactly $1/4$ for $n = 2$). For $d$-player games with two strategies, a given interior equilibrium is stable with probability $1/2$. For three-player games with two strategies, two interior equilibria occur with probability $61/450 \approx 0.136$, a result the review cites from earlier work.

`random_root_counts` checks the last number. Over 200,000 three-player games with payoffs uniform on $[0,1]$, the shares of games with 0, 1 and 2 interior rest points are $0.363$, $0.501$ and $0.136$. With normally distributed payoffs, the share with two rest points is about $0.134$ instead (from $10^7$ samples). So $61/450$ belongs to the uniform distribution, and such probabilities can depend on the distribution chosen.

## Key takeaways

- On a line, the sign pattern of $g$ decides everything; the slope $g'(x^\ast)$ decides local stability.
- One-dimensional autonomous dynamics cannot oscillate.
- For two strategies, the signs of greed $D_g'$ and fear $D_r'$ fix the game class and its outcome.
- In $d$-player games the gain function $g(x)$ has at most $d-1$ interior roots, and no more than the sign changes of $\beta_k = a_k - b_k$.

**Code.** `Game2x2.scaled_dilemmas`, `.interior_equilibrium`, `.classify`, `.stable_states`; `foundations.multiplayer`: `gain_function`, `interior_equilibria`, `sign_changes`, `volunteers_dilemma`, `public_goods_game`, `random_root_counts`. **Tests.** `test_classification`, `test_interior_equilibrium_formula`, `test_stable_states_match_signs_of_slope`; `tests/test_zd_multiplayer.py` (multiplayer part).
