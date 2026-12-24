# 04 · Two strategies in closed form

**Goal.** Analyse every symmetric $2 \times 2$ game completely: rest points, eigenvalues, exact solution, basins of attraction, and the phase diagram in terms of greed and fear.

## 4.1 One equation for all games

Let $x$ be the share of cooperators in a game with payoffs $R, S, T, P$. With greed $D_g = T - R$ and fear $D_r = P - S$ the payoff advantage of cooperators is

$$
h(x) = f_C - f_D = x(R - T) + (1-x)(S - P) = -D_g x - D_r (1 - x),
$$

and the replicator equation becomes

$$
\dot x = x (1 - x) h(x) = - x (1-x) \left[ D_g x + D_r (1-x) \right] .
$$

Greed counts when cooperators are common, fear when they are rare.

## 4.2 Rest points and eigenvalues

The rest points are $x = 0$, $x = 1$ and, if $D_g$ and $D_r$ have opposite signs, the zero of $h$:

$$
x^\ast = \frac{D_r}{D_r - D_g} .
$$

Differentiate $F(x) = x(1-x)h(x)$ to get $F' = (1 - 2x) h + x(1-x) h'$ with $h' = D_r - D_g$. Therefore

$$
F'(0) = -D_r, \qquad F'(1) = D_g, \qquad F'(x^\ast) = x^\ast (1 - x^\ast)(D_r - D_g) = \frac{D_g D_r}{D_g - D_r} .
$$

The last step uses $1 - x^\ast = -D_g/(D_r - D_g)$. Two signs decide everything:

| Class | $D_g$ | $D_r$ | all-D: $-D_r$ | all-C: $D_g$ | mixture | Outcome |
|---|---|---|---|---|---|---|
| Prisoner's Dilemma | $+$ | $+$ | stable | unstable | none | defection |
| Chicken (Snowdrift, Hawk–Dove) | $+$ | $-$ | unstable | unstable | stable | coexistence |
| Stag Hunt | $-$ | $+$ | stable | stable | unstable | depends on the start |
| Harmony (Trivial) | $-$ | $-$ | unstable | stable | none | cooperation |

![Phase diagram, trajectories and eigenvalues of two-strategy games](../figures/fig01_two_strategies.png)

**Figure 1.** (a) Final share of cooperators, averaged over all initial states, as a function of the scaled dilemma strengths $D_g' = D_g/(R-P)$ and $D_r' = D_r/(R-P)$. (b) Trajectories for one game of each class. (c) Eigenvalues along the line $D_r' = -0.5$: at $D_g' = 0$ the state all-C loses its stability to the mixture.

## 4.3 The exact solution

The equation separates: $dt = dx / [x(1-x)h(x)]$. Partial fractions give

$$
\frac{1}{x (1-x) h(x)} = -\frac{1}{D_r x} - \frac{1}{D_g (1-x)} + \frac{(D_r - D_g)^2}{- D_g D_r \thinspace h(x)} ,
$$

which can be checked by multiplying out. Integration yields the time function

$$
T(x) = -\frac{\ln x}{D_r} + \frac{\ln (1-x)}{D_g} - \left( \frac{1}{D_g} - \frac{1}{D_r} \right) \ln \lvert h(x) \rvert ,
$$

and the time needed to go from $x_0$ to $x_1$ is $T(x_1) - T(x_0)$, for all four classes with $D_g, D_r \ne 0$.

*Worked example.* Prisoner's Dilemma with $(R, S, T, P) = (3, 0, 5, 1)$, so $D_g = 2$, $D_r = 1$ and $h(x) = -(1 + x)$. From $x_0 = 0.9$ to $x_1 = 0.1$:

- $T(0.1) = 2.3026 - 0.0527 + \frac{1}{2} \ln 1.1 = 2.2976$;
- $T(0.9) = 0.1054 - 1.1513 + \frac{1}{2} \ln 1.9 = -0.7250$;
- time $= 3.0226$.

A numerical solution run for this time ends at $x = 0.1000$; this comparison is one of the tests.

*Special case.* In the donation game (benefit $b$, cost $c$) greed equals fear, $D_g = D_r = c$, the last term vanishes and $\dot x = -c \thinspace x(1-x)$ is the logistic equation. Cooperation decays at a rate that depends on the cost only; the benefit $b$ plays no role in a well-mixed population. Every mechanism of Modules 07 to 09 can be understood as a way to bring $b$ back into the equation.

## 4.4 Basins and the average outcome

In the Stag Hunt the initial state decides. The basin of cooperation is $(x^\ast, 1]$ and has the size

$$
1 - x^\ast = \frac{\lvert D_g \rvert}{\lvert D_g \rvert + D_r} .
$$

If the initial share is uniformly distributed, the expected final share of cooperators is

$$
\langle x \rangle = 0, \quad \frac{\lvert D_r \rvert}{D_g + \lvert D_r \rvert}, \quad \frac{\lvert D_g \rvert}{\lvert D_g \rvert + D_r}, \quad 1
$$

for the Prisoner's Dilemma, Chicken, the Stag Hunt and Harmony. Figure 1(a) shows this function. By symmetry its mean over the square $-1 \le D_g', D_r' \le 1$ is exactly $1/2$. This number is a convenient baseline: when a network or another update rule raises the mean over the same square above $1/2$, it supports cooperation on balance. Module 08 uses it.

## 4.5 Slow dynamics near the class borders

At the border between two classes an eigenvalue passes through zero. The relaxation time $1/\lvert \lambda \rvert$ then diverges: near the line $D_g = 0$ all-C and the mixture exchange stability in a **transcritical bifurcation** (Module 01, Chapter 02), and convergence takes very long on both sides. Two practical lessons follow. Numerical experiments near a border need much longer runs. And small finite populations will not reach the predicted state before chance moves them elsewhere (Module 06).

## 4.6 Where this appears in the literature

The plane of $D_g'$ and $D_r'$ is the standard map of the dilemma-strength literature. Ito & Tanimoto (2018, paper 10) use it to show that mechanisms such as direct reciprocity or group selection move a game from one class into another: the payoff matrix with the mechanism built in corresponds to a new point of the plane. Arefin et al. (2020, paper 11) complement the two strengths with the social efficiency deficit, the gap between the best collective payoff and the payoff at the evolutionary outcome. Both ideas are worked out in Module 07. Tanimoto (2015) develops the plane in detail for lattice and network models.

## Key takeaways

- $\dot x = -x(1-x)[D_g x + D_r(1-x)]$ contains all symmetric $2 \times 2$ games.
- The eigenvalues are $-D_r$ at all-D, $D_g$ at all-C and $D_gD_r/(D_g - D_r)$ at the mixture.
- The equation has an exact solution, a closed formula for the expected final cooperation, and a mean of $1/2$ over the symmetric square of dilemma strengths.

**Code.** `replicator.twostrategy`. **Tests.** `test_replicator_special.py` (eigenvalues, exact travel times in all classes, basins).
