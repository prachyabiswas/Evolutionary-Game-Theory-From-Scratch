# 06 · Continuous Strategies and Adaptive Dynamics

**Goal.** Extend evolutionary stability to traits that vary continuously, and see that "cannot be invaded" and "will be reached" are different properties.

## 6.1 Invasion fitness

Many strategies are not a choice between two options but a quantity: how much to invest in a common task, how long to wait, how large to grow. Let $x$ be the trait of a resident population in which everybody is the same, and $y$ the trait of a rare mutant. The mutant's growth rate relative to the residents is its **invasion fitness** $s_x(y)$, with $s_x(x) = 0$.

If individuals play a game in which $y$ against $x$ earns $P(y, x)$, then

```math
s_x(y) = P(y, x) - P(x, x) .
```

The mutant spreads if $s_x(y) \gt 0$ and disappears if $s_x(y) \lt 0$.

## 6.2 The selection gradient

Suppose mutations are small and rare: a mutant either takes over or vanishes before the next one appears. For $y$ close to $x$

```math
s_x(y) \approx D(x)\,(y - x), \qquad D(x) = \frac{\partial s_x(y)}{\partial y}\Big|_{y = x} .
```

If $D(x) \gt 0$, mutants with slightly larger traits invade and the trait increases; if $D(x) \lt 0$ it decreases. The population moves along the **selection gradient** until it reaches a point with $D(x^\ast) = 0$, a **singular strategy**.

## 6.3 Two kinds of stability

At a singular strategy the first-order term vanishes, and two independent questions remain (Eshel 1983; Geritz et al. 1998).

1. **Can $x^\ast$ be invaded by neighbours?** The invasion fitness $s_{x^\ast}(y)$ has slope zero at $y = x^\ast$. If its second derivative in $y$ is negative, $x^\ast$ is a local maximum and no neighbour can invade: $x^\ast$ is **evolutionarily stable**.
2. **Do neighbours evolve towards $x^\ast$?** This requires $D \gt 0$ below and $D \lt 0$ above, that is $D'(x^\ast) \lt 0$: $x^\ast$ is **convergence stable**.

All four combinations occur:

| | neighbours evolve towards it ($D' \lt 0$) | neighbours evolve away ($D' \gt 0$) |
|---|---|---|
| **cannot be invaded** | continuously stable strategy: the end point | "Garden of Eden": stable once there, but never reached |
| **can be invaded** | **evolutionary branching point** | repeller |

The third case has no analogue in games with a few discrete strategies. Evolution leads the population to a point where it can be invaded from both sides. It then splits into two groups that drift apart.

## 6.4 The continuous Snowdrift game

Doebeli, Hauert & Killingback (2004) let two players invest $x$ and $y$ in a common good. The benefit depends on the sum, the cost only on one's own investment:

```math
P(x, y) = B(x + y) - C(x), \qquad B(s) = b_1s + b_2s^2, \quad C(x) = c_1x + c_2x^2 .
```

**Step 1: gradient.** $s_x(y) = B(x + y) - C(y) - B(2x) + C(x)$, so $D(x) = B'(2x) - C'(x) = b_1 - c_1 + (4b_2 - 2c_2) x$.

**Step 2: singular strategy.**

```math
x^\ast = \frac{c_1 - b_1}{4b_2 - 2c_2} .
```

**Step 3: the two tests.**

```math
\frac{\partial^2 s}{\partial y^2} = B''(2x^\ast) - C''(x^\ast) = 2b_2 - 2c_2, \qquad D'(x^\ast) = 2B''(2x^\ast) - C''(x^\ast) = 4b_2 - 2c_2 .
```

With both curvatures negative (diminishing returns and decelerating costs), the outcome depends only on the ratio of $c_2$ to $b_2$:

| Condition (with $b_2 \lt 0$) | Type of $x^\ast$ |
|---|---|
| $c_2 \gt b_2$ | continuously stable strategy |
| $2b_2 \lt c_2 \lt b_2$ | branching point |
| $c_2 \lt 2b_2$ | repeller |

A Garden of Eden cannot occur here, because $2b_2 - 2c_2 \lt 0$ implies $4b_2 - 2c_2 \lt 2b_2 \lt 0$.

**Worked examples** (our own parameter values).

1. $b_1 = 7$, $b_2 = -1.5$, $c_1 = 4.6$, $c_2 = -1$: $x^\ast = -2.4/(-4) = 0.6$. Curvature $-1 \lt 0$, $D' = -4 \lt 0$: continuously stable.
2. $b_1 = 6$, $b_2 = -1.4$, $c_1 = 4.56$, $c_2 = -1.6$: $x^\ast = -1.44/(-2.4) = 0.6$. Curvature $+0.4 \gt 0$, $D' = -2.4 \lt 0$: a branching point.

## 6.5 Pairwise invasibility plots

Plot the sign of $s_x(y)$ over the square of resident trait $x$ and mutant trait $y$. On the diagonal it is zero. Reading the plot:

- Look along the vertical line through $x^\ast$: if it runs through the negative region, no mutant can invade.
- Look just above the diagonal: if the region is positive to the left of $x^\ast$ and negative to the right, the trait evolves towards $x^\ast$.

![Adaptive dynamics of the continuous Snowdrift game](../figures/fig04_adaptive_dynamics.png)

**Figure 4.** Adaptive dynamics of the continuous Snowdrift game. (a), (c) Pairwise invasibility plots; mutants can invade in the shaded region. The singular strategy is at $0.6$ (red) in both examples. In (a) the vertical line through it lies in the white region, in (c) in the shaded one. (b), (d) Individual-based simulations with 2000 players and small mutations, all starting at $0.2$. In (b) the population climbs to $0.6$ and stays (final mean $0.60$, standard deviation $0.03$). In (d) it climbs to $0.6$ as well, but then splits into a group that invests almost nothing (mean $0.01$) and a group that invests almost the maximum (mean $0.99$).

## 6.6 Why branching matters for cooperation

After branching the population contains high investors and free riders, although everybody started with the same intermediate investment and mutations were small. The coexistence of "cooperators" and "defectors" is then an *outcome* of evolution rather than an assumption of the model. Doebeli et al. call this the evolutionary origin of cooperators and defectors.

The two groups then play an ordinary $2\times2$ game with investments $0$ and $1$. For the second example, $P(1,1) = B(2) - C(1) = 6.4 - 2.96 = 3.44$, $P(0, 1) = B(1) = 4.6$, $P(1, 0) = 4.6 - 2.96 = 1.64$ and $P(0,0) = 0$. So $T \gt R \gt S \gt P$: a Snowdrift game, whose stable mixture has a share $1.64/(1.64 + 1.16) \approx 0.586$ of high investors. The simulation ended with $0.588$.

## 6.7 Where this appears in the literature

- **Discrete versus continuous strategies.** Most papers of the reading list use two strategies. The example above shows when this is a good approximation: after branching, or when intermediate investments are impossible.
- **Continuous contributions among unequals (paper 34).** Hauser et al. (2019) let players contribute fractions of their endowment and check that the results for "all or nothing" carry over to finer steps.
- **Games that change their environment (papers 36, 38).** Feedback between a trait and the resource it uses follows the same logic of invasion into the environment set by the residents (Module 01, Sections 5.7 and 6.7).

## Key takeaways

- For continuous traits, evolution follows the selection gradient to a singular strategy.
- Whether a singular strategy resists invasion and whether it attracts are separate questions with separate second-derivative tests.
- At a branching point a uniform population splits in two. In the continuous Snowdrift game this happens for $2b_2 \lt c_2 \lt b_2$.
- An ESS that is not convergence stable will not be found by small steps.

**Code.** `ess.adaptive`: `ContinuousSnowdrift`, `classify_singular`, `singular_strategies`, `simulate_traits`. **Tests.** `tests/test_adaptive.py`.
