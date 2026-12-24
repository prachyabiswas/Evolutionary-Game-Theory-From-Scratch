
# 01 · Growth Models

**Goal.** Solve the two growth laws every population model is built on, and see that the replicator equation for two strategies is one of them.

## 1.1 Exponential growth

Suppose every individual produces offspring at a constant per-capita rate $r$. The population size $x(t)$ then obeys

```math
\dot x = r x .
```

**Solution, step by step.**

1. Separate the variables: $\dfrac{dx}{x} = r\thinspace dt$.
2. Integrate both sides: $\ln x = r t + C$.
3. Exponentiate: $x = e^{C} e^{rt}$.
4. Use the initial value $x(0) = x_0$, so $e^{C} = x_0$.

```math
\boxed{\,x(t) = x_0\, e^{rt}\,}
```

The doubling time is $t_2 = \ln 2 / r$, whatever the starting size. If $r \lt 0$ the same formula describes exponential decay.

**Discrete-time version.** If reproduction happens once per generation, $x_{t+1} = (1 + r)\thinspace x_t$ and $x_t = (1+r)^t x_0$. The continuous law is the limit of many small generations: $(1 + r/m)^{mt} \to e^{rt}$ as $m \to \infty$.

## 1.2 Logistic growth

Real populations meet a limit $K$, the carrying capacity. The simplest model lets the per-capita growth rate fall linearly with crowding:

```math
\dot x = r x \left( 1 - \frac{x}{K} \right).
```

**Solution, step by step.**

1. Separate: $\dfrac{dx}{x(1 - x/K)} = r\thinspace dt$.
2. Partial fractions: $\dfrac{1}{x(1 - x/K)} = \dfrac{K}{x(K - x)} = \dfrac{1}{x} + \dfrac{1}{K - x}$. Check by putting the right-hand side over the common denominator $x(K-x)$: the numerator is $(K - x) + x = K$.
3. Integrate: $\ln x - \ln (K - x) = r t + C$, so $\dfrac{x}{K - x} = C' e^{rt}$.
4. At $t = 0$: $C' = \dfrac{x_0}{K - x_0}$.
5. Solve for $x$:

```math
\boxed{\,x(t) = \frac{K}{1 + \dfrac{K - x_0}{x_0}\, e^{-rt}}\,}
```

**What the solution tells us.**

- For small $x$, $1 - x/K \approx 1$ and the growth is exponential.
- $x(t) \to K$ for every $x_0 \gt 0$: the carrying capacity is reached but never overshot.
- Growth is fastest where $\frac{d}{dx}\bigl[r x (1 - x/K)\bigr] = r(1 - 2x/K) = 0$, at $x = K/2$, with maximal rate $rK/4$. The curve has its inflection point there.

![Growth models](../figures/fig01_growth_models.png)

**Figure 1.** (a) Exponential and logistic growth with the same initial rate. (b) Cooperators in the donation game decline along a logistic curve whose speed is set by the cost of cooperation (Section 1.3).

## 1.3 The two-strategy replicator equation is logistic

Take two strategies, cooperate (C) and defect (D), with fraction $x$ of cooperators. Since $x_D = 1 - x$, the replicator equation of Chapter 00 for $x_C = x$ becomes

```math
\dot x = x\bigl(f_C - \bar f\bigr) = x\bigl(f_C - x f_C - (1-x) f_D\bigr) = x (1 - x)\,\bigl(f_C - f_D\bigr).
```

This form, *frequency × (1 − frequency) × payoff advantage*, will appear in every chapter.

**Worked example: the donation game.** A cooperator pays cost $c$ to give benefit $b$ to its partner; a defector pays nothing. Then $R = b - c$, $S = -c$, $T = b$, $P = 0$, and

```math
f_C = b x - c, \qquad f_D = b x, \qquad f_C - f_D = -c .
```

The payoff advantage is constant, so $\dot x = -c\thinspace x(1-x)$. This is the logistic equation with rate $-c$ and $K = 1$, and the boxed formula gives

```math
x(t) = \frac{1}{1 + \dfrac{1 - x_0}{x_0}\, e^{c t}} .
```

Cooperators always disappear, and the time scale is $1/c$. Figure 1b shows three costs. Every mechanism for the evolution of cooperation (Module 07) can be read as a way to break this logistic decay.

## 1.4 A first look at delays

Hutchinson (1948) noticed that crowding acts with a lag. This could be the time needed to mature, or to deplete a resource. He replaced $x(t)$ in the crowding term by $x(t - \tau)$:

```math
\dot x(t) = r x(t) \left(1 - \frac{x(t - \tau)}{K}\right).
```

This small change has a large effect. When $r\tau \gt \pi/2$ the equilibrium $K$ loses stability and the population oscillates. Chapter 07 derives the threshold $\pi/2$ and shows that the same mechanism makes a delayed Snowdrift game oscillate.

## Where this appears in the literature

- The logistic form $x(1-x)(f_C - f_D)$ is the starting point of the two-strategy analyses in the dilemma-strength papers (Wang et al. 2015; Ito & Tanimoto 2018) and of the delayed replicator–mutator equation (Mittal et al. 2020, paper 50).
- Constant payoff differences such as $-c$ arise in the donation game and in many learning models where an action's advantage does not depend on the state.

## Key takeaways

- Exponential growth: $x_0 e^{rt}$. Logistic growth: the closed form above, an S-curve saturating at $K$.
- Two-strategy replicator dynamics have the form $\dot x = x(1-x)\thinspace \Delta f(x)$. With constant $\Delta f$ the solution is exactly logistic.
- Delaying the feedback in the logistic equation can destroy the stability of its equilibrium.

**Code.** `foundations.odes.logistic_exact`, `foundations.games.Game2x2.replicator`. **Tests.** `test_rk4_matches_logistic_solution`, `test_donation_game_has_constant_payoff_difference`.
