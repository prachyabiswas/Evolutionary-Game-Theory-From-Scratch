# 05 · Lyapunov Functions, Invariants and Relative Entropy

**Goal.** Prove stability, or cycling, when linearisation fails, using a scalar function that decreases (or stays constant) along trajectories. The most important example in EGT is the relative entropy.

## 5.1 Lyapunov's direct method

Let $\mathbf x^\ast$ be a rest point of $\dot{\mathbf x} = F(\mathbf x)$ and $V$ a continuously differentiable function on a neighbourhood $U$ of $\mathbf x^\ast$ with

1. $V(\mathbf x^\ast) = 0$ and $V(\mathbf x) > 0$ for $\mathbf x \ne \mathbf x^\ast$,
2. $\dot V(\mathbf x) = \nabla V(\mathbf x)\cdot F(\mathbf x) \le 0$ on $U$.

Then $\mathbf x^\ast$ is **stable**. If moreover $\dot V < 0$ for $\mathbf x \ne \mathbf x^\ast$, it is **asymptotically stable**. If $\dot V = 0$ everywhere, $V$ is a **constant of motion**: trajectories stay on level sets of $V$, and near $\mathbf x^\ast$ these are closed curves, so the motion is periodic.

**LaSalle's invariance principle** sharpens the weak case. If $\dot V \le 0$, trajectories approach the largest invariant set contained in $\lbrace \dot V = 0 \rbrace$.

The method needs no explicit solution. The hard part is finding $V$, and for the replicator equation there is a natural candidate.

## 5.2 Entropy and relative entropy

For a probability vector $x$, the **Gibbs (Shannon) entropy** is

```math
H(x) = -\sum_i x_i \ln x_i, \qquad 0 \le H(x) \le \ln n ,
```

maximal at the uniform distribution. The **relative entropy** (Kullback–Leibler divergence) of $x$ from a reference state $p$ is

```math
D_{\mathrm{KL}}(p \Vert x) = \sum_{i:\,p_i>0} p_i \ln\frac{p_i}{x_i}.
```

**Claim:** $D_{\mathrm{KL}}(p\Vert x) \ge 0$, with equality only at $x = p$ (on the support of $p$).
*Proof.* $-\ln$ is strictly convex, so by Jensen's inequality
$D = \sum p_i\bigl(-\ln \tfrac{x_i}{p_i}\bigr) \ge -\ln \sum p_i \tfrac{x_i}{p_i} = -\ln \sum_{p_i>0} x_i \ge -\ln 1 = 0$. $\square$

It is not a distance (it is not symmetric), but it behaves like one near $p$. Its second-order expansion is $D \approx \tfrac12\sum_i (x_i - p_i)^2/p_i$.

## 5.3 Relative entropy decreases under replicator dynamics at an ESS

**Step 1: differentiate along the replicator flow.** For $p$ fixed and $x$ interior to the support of $p$,

```math
\frac{d}{dt}D_{\mathrm{KL}}(p\Vert x) = -\sum_i p_i \frac{\dot x_i}{x_i} = -\sum_i p_i\bigl(f_i(x) - \bar f(x)\bigr) = -\bigl(p^\top A x - x^\top A x\bigr).
```

The $\ln p_i$ terms are constant, and $\frac{d}{dt}\ln x_i = \dot x_i/x_i = f_i - \bar f$ by the replicator equation.

**Step 2: use the ESS condition.** A state $p$ is an evolutionarily stable state (Module 03) exactly when $p^\top A x > x^\top A x$ for all $x \ne p$ near $p$. Then $\frac{d}{dt}D < 0$ near $p$.

**Result (Hofbauer & Sigmund 1998).** If $p$ is an ESS, $D_{\mathrm{KL}}(p\Vert x)$ is a strict local Lyapunov function, and $p$ is asymptotically stable under the replicator dynamics. If $p$ is an interior ESS, this holds on the whole interior of the simplex, so $p$ attracts every interior trajectory.

## 5.4 Zero-sum games: relative entropy is conserved

Take a symmetric game with $A^\top = -A$ and an interior equilibrium $p$, where all payoffs are equal: $A p = c\mathbf 1$. Then $c = p^\top A p = 0$ because the matrix is skew. Hence

```math
p^\top A x = (A^\top p)^\top x = -(Ap)^\top x = 0, \qquad x^\top A x = 0,
```

so $\frac{d}{dt}D_{\mathrm{KL}}(p\Vert x) = 0$. **The relative entropy is a constant of motion, and every interior orbit is closed.** The same calculation works for two-player zero-sum games ($B = -A$) with an interior equilibrium $(p, q)$, using $D_{\mathrm{KL}}(p\Vert x) + D_{\mathrm{KL}}(q\Vert y)$. Figure 6 (Chapter 08) shows it as the flat blue line.

## 5.5 Rock–Paper–Scissors, settled

For the generalised game of Chapter 04, the reference state is $p = (1/3,1/3,1/3)$. Up to constants, $-3D_{\mathrm{KL}}(p\Vert x)$ equals $\ln(x_1x_2x_3)$, so it is enough to follow the product. A direct computation:

1. $\sum_i f_i = (a - b)(x_1 + x_2 + x_3) = a - b$, because each $x_j$ appears once with $+a$ and once with $-b$.
2. $\bar f = x^\top A x = (a - b)(x_1x_2 + x_2x_3 + x_3x_1)$, because each pair meets once as winner and once as loser.
3. Therefore

```math
\frac{d}{dt}\ln(x_1x_2x_3) = \sum_{i=1}^3 (f_i - \bar f) = (a - b)\Bigl[1 - 3\,(x_1x_2 + x_2x_3 + x_3x_1)\Bigr].
```

4. On the simplex $x_1x_2 + x_2x_3 + x_3x_1 \le 1/3$, with equality only at the center. (Expand $(x_1+x_2+x_3)^2 = 1$ and use $x_1^2+x_2^2+x_3^2 \ge x_1x_2+x_2x_3+x_3x_1$.) So the bracket is $\ge 0$.

| Case | Behaviour of $x_1x_2x_3$ | Long-run outcome (Figure 4) |
|---|---|---|
| $a > b$ | increases | converges to the mixed equilibrium |
| $a = b$ | constant | closed orbits around it |
| $a < b$ | decreases | approaches the boundary (heteroclinic cycle) |

## 5.6 Beyond the replicator equation: Fenchel coupling and recurrence

Mertikopoulos, Papadimitriou & Piliouras (2018, paper 44) generalise Section 5.4 from the replicator equation to every learning rule of the *follow-the-regularised-leader* class (Chapter 10). The relative entropy is replaced by a "Fenchel coupling", which is built from the regulariser. It is again conserved in two-player zero-sum games with an interior equilibrium. A second ingredient finishes their proof. The dynamics of the payoff scores preserve volume (Liouville's formula), and a volume-preserving flow on a bounded region returns arbitrarily close to its start infinitely often (Poincaré recurrence). Their conclusion is that almost every trajectory is **Poincaré recurrent**. Such learning cycles and never settles, whichever regulariser the players use.

## Key takeaways

- A Lyapunov function proves stability without solving the system; a constant of motion proves cycling.
- The relative entropy $D_{\mathrm{KL}}(p\Vert x)$ decreases at an ESS and is conserved in zero-sum games with an interior equilibrium.
- In Rock–Paper–Scissors the sign of $a - b$ decides between convergence, cycling and drift to the boundary.

**Code.** `foundations.maps.kl_divergence`, `foundations.learning.gibbs_entropy`. **Tests.** `test_kl_divergence_properties`, `test_gibbs_entropy_bounds`; the conservation law is checked in `fig08` panel b and Figure 6.
