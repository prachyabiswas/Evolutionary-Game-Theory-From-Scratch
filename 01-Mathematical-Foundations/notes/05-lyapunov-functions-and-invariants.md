# 05 · Lyapunov Functions, Invariants and Relative Entropy

**Goal.** Prove stability, or cycling, when linearisation fails, using a scalar function that decreases (or stays constant) along trajectories. The most important example in EGT is the relative entropy.

## 5.1 Lyapunov's direct method

Let $\mathbf x^\ast$ be a rest point of $\dot{\mathbf x} = F(\mathbf x)$ and $V$ a continuously differentiable function on a neighbourhood $U$ of $\mathbf x^\ast$ with

1. $V(\mathbf x^\ast) = 0$ and $V(\mathbf x) \gt 0$ for $\mathbf x \ne \mathbf x^\ast$,
2. $\dot V(\mathbf x) = \nabla V(\mathbf x)\cdot F(\mathbf x) \le 0$ on $U$.

Then $\mathbf x^\ast$ is **stable**. If moreover $\dot V \lt 0$ for $\mathbf x \ne \mathbf x^\ast$, it is **asymptotically stable**. If $\dot V = 0$ everywhere, $V$ is a **constant of motion**: trajectories stay on level sets of $V$, and near $\mathbf x^\ast$ these are closed curves, so the motion is periodic.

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
$D = \sum p_i\bigl(-\ln \tfrac{x_i}{p_i}\bigr) \ge -\ln \sum p_i \tfrac{x_i}{p_i} = -\ln \sum_{p_i \gt 0} x_i \ge -\ln 1 = 0$. $\square$

It is not a distance (it is not symmetric), but it behaves like one near $p$. Its second-order expansion is $D \approx \tfrac12\sum_i (x_i - p_i)^2/p_i$.

## 5.3 Relative entropy decreases under replicator dynamics at an ESS

**Step 1: differentiate along the replicator flow.** For $p$ fixed and $x$ interior to the support of $p$,

```math
\frac{d}{dt}D_{\mathrm{KL}}(p\Vert x) = -\sum_i p_i \frac{\dot x_i}{x_i} = -\sum_i p_i\bigl(f_i(x) - \bar f(x)\bigr) = -\bigl(p^\top A x - x^\top A x\bigr).
```

The $\ln p_i$ terms are constant, and $\frac{d}{dt}\ln x_i = \dot x_i/x_i = f_i - \bar f$ by the replicator equation.

**Step 2: use the ESS condition.** A state $p$ is an evolutionarily stable state (Module 03) exactly when $p^\top A x \gt x^\top A x$ for all $x \ne p$ near $p$. Then $\frac{d}{dt}D \lt 0$ near $p$.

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
| $a \gt b$ | increases | converges to the mixed equilibrium |
| $a = b$ | constant | closed orbits around it |
| $a \lt b$ | decreases | approaches the boundary (heteroclinic cycle) |

## 5.6 Beyond the replicator equation: Fenchel coupling and recurrence

Mertikopoulos, Papadimitriou & Piliouras (2018, paper 44) generalise Section 5.4 from the replicator equation to every learning rule of the *follow-the-regularised-leader* class (Chapter 10). The relative entropy is replaced by a "Fenchel coupling", which is built from the regulariser. It is again conserved in two-player zero-sum games with an interior equilibrium. A second ingredient finishes their proof. The dynamics of the payoff scores preserve volume (Liouville's formula), and a volume-preserving flow on a bounded region returns arbitrarily close to its start infinitely often (Poincaré recurrence). Their conclusion is that almost every trajectory is **Poincaré recurrent**. Such learning cycles and never settles, whichever regulariser the players use.

## 5.7 A game that changes its environment (paper 36)

Weitz et al. (2016, paper 36) couple a social dilemma to an environmental state $n \in [0, 1]$, such as the level of a shared resource. The payoff matrix moves between a poor environment ($n = 0$) and a rich one ($n = 1$):

```math
A(n) = (1-n)\begin{pmatrix} T & P \\ R & S \end{pmatrix} + n\begin{pmatrix} R & S \\ T & P \end{pmatrix},
```

with rows and columns ordered (C, D). When the environment is rich the game is a Prisoner's Dilemma ($T \gt R \gt P \gt S$); when it is poor the roles are swapped and cooperation dominates. Cooperators enhance the environment at rate $\theta$ and defectors degrade it at rate one. Strategies change faster than the environment, by a factor $1/\varepsilon$:

```math
\varepsilon\,\dot x = x(1-x)\,g(x,n), \qquad \dot n = n(1-n)\bigl[(1+\theta)x - 1\bigr].
```

**Step 1: the payoff difference.** From the matrix, $A_{11} - A_{21} = (1-2n)(T-R)$ and $A_{12} - A_{22} = (1-2n)(P-S)$. So

```math
g(x,n) = (1-2n)\bigl[a + b\,x\bigr], \qquad a = P - S, \quad b = (T-R) - (P-S).
```

**Step 2: the interior rest point.** $g = 0$ at $n = 1/2$, and $\dot n = 0$ at $x^\ast = 1/(1+\theta)$. Both diagonal entries of the Jacobian there contain a vanishing factor ($1 - 2n$ or $(1+\theta)x - 1$), so the trace is zero. The linearisation predicts a center, which is inconclusive on its own (Section 3.4).

**Step 3: a constant of motion.** Divide the two equations and separate the variables:

```math
\varepsilon\,\frac{(1+\theta)x - 1}{x(1-x)(a+bx)}\,dx = \frac{1-2n}{n(1-n)}\,dn = d\ln\bigl(n(1-n)\bigr).
```

Partial fractions split the left-hand integrand into three simple terms:

```math
\frac{(1+\theta)x - 1}{x(1-x)(a+bx)} = -\frac{1}{a\,x} + \frac{\theta}{(a+b)(1-x)} + \frac{b\,\bigl[(1+\theta)a + b\bigr]}{a(a+b)}\cdot\frac{1}{a+bx}.
```

Integrating,

```math
F(x) = -\frac{\ln x}{a} - \frac{\theta\ln(1-x)}{a+b} + \frac{(1+\theta)a + b}{a(a+b)}\ln(a+bx), \qquad H(x,n) = \ln\bigl(n(1-n)\bigr) - \varepsilon F(x),
```

and $H$ is constant along every orbit (it needs $P \gt S$ and $T \gt R$, so that $a \gt 0$ and $a + b = T - R \gt 0$). When $b = 0$ the last term drops out and $F(x) = -\bigl[\ln x + \theta\ln(1-x)\bigr]/a$. Weitz et al. prove in their supplementary material that a constant of motion exists; the explicit form above is our own derivation, and the test `test_constant_of_motion_is_conserved` confirms it to $10^{-8}$ along RK4 orbits.

$F'$ changes sign from negative to positive at $x^\ast$, and $\ln(n(1-n))$ is largest at $n = 1/2$, so $H$ has a strict maximum at the rest point. Its level curves are closed, and **every interior orbit is a closed cycle** (Figure 9a). The orbits run counterclockwise: cooperators enrich the environment, defectors invade the rich state, the environment collapses, and cooperators recover in the poor state.

**Step 4: asymmetric payoffs break the cycles.** Weitz et al. then allow any poor matrix with cooperation dominant ($R_0 \gt T_0$, $S_0 \gt P_0$) and any rich matrix with defection dominant ($T_1 \gt R_1$, $P_1 \gt S_1$). The neutral cycles disappear. They prove that if

```math
\frac{P_1 - S_1}{T_1 - R_1} > \frac{S_0 - P_0}{R_0 - T_0}
```

(their Eq. 19), the interior rest point is unstable and orbits approach a **heteroclinic cycle** through the corners $(1,1) \to (0,1) \to (0,0) \to (1,0) \to (1,1)$, an "oscillating tragedy of the commons". Otherwise the orbits converge to an interior rest point. The condition compares the attracting and repelling eigenvalues at the corners around the cycle, much as in Rock–Paper–Scissors (Section 5.5). In the symmetric game both sides are equal, which is why that case is neutral.

*Worked example.* Take the matrices of the paper's Eq. 23 and $\theta = 2$:

```math
A_0 = \begin{pmatrix} 3.5 & 1 \\ 2 & 0.05 \end{pmatrix}, \qquad A_1 = \begin{pmatrix} 4 & 1 \\ 7 & 2 \end{pmatrix}.
```

The left side is $1/3$ and the right side $0.95/1.5 \approx 0.63$. The condition fails, and orbits converge to $x^\ast = 1/3$, $n^\ast = 17/42 \approx 0.405$. Lowering $T_1$ from $7$ to $4.5$ raises the left side to $2$. Now the condition holds, and $x$ and $n$ spend ever longer stretches near $0$ and $1$ (Figure 9b).

Near a heteroclinic cycle the state comes extremely close to the edges. Close to $x = 1$, a double-precision number cannot represent $1 - x$ below about $10^{-16}$, so the orbit is rounded onto the edge and the simulation stops moving. Integrating $u = \ln\frac{x}{1-x}$ and $v = \ln\frac{n}{1-n}$ instead, with $\dot u = g(x,n)/\varepsilon$ and $\dot v = (1+\theta)x - 1$, avoids this (Chapter 11).

![Feedback-evolving games](../figures/fig09_feedback_games.png)

**Figure 9.** (a) The symmetric feedback game ($R = 3$, $S = 0$, $T = 5$, $P = 1$, $\theta = 2$, $\varepsilon = 0.1$): closed orbits around the star at $(1/3, 1/2)$, which are level curves of $H$. (b) Asymmetric payoffs that satisfy Eq. 19: the orbit approaches the heteroclinic cycle and lingers longer at each corner. (c) The decaying-resource game of Section 6.7: a limit cycle for $\varepsilon = 0.1$ and a stable focus for $\varepsilon = 0.4$. (d) The late range of $x(t)$ against $\varepsilon$: the oscillation shrinks continuously to zero at $\varepsilon_{crit} = 1/4$.

## Key takeaways

- A Lyapunov function proves stability without solving the system; a constant of motion proves cycling.
- The relative entropy $D_{\mathrm{KL}}(p\Vert x)$ decreases at an ESS and is conserved in zero-sum games with an interior equilibrium.
- In Rock–Paper–Scissors the sign of $a - b$ decides between convergence, cycling and drift to the boundary.
- A game coupled to its environment can have a constant of motion (neutral cycles); asymmetric payoffs turn the cycles into a heteroclinic cycle or a stable mixture.

**Code.** `foundations.maps.kl_divergence`, `foundations.learning.gibbs_entropy`; `foundations.feedback`: `EnvironmentalGame`, `weitz_rhs`, `weitz_logit_rhs`, `weitz_invariant`, `weitz_interior`. **Tests.** `test_kl_divergence_properties`, `test_gibbs_entropy_bounds`; `tests/test_feedback_graphs.py` (Weitz part); the conservation law is checked in `fig08` panel b and Figure 6.
