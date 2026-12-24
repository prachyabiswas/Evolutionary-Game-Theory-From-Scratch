# 04 · Nonlinear Systems and Jacobians

**Goal.** Decide the local stability of a rest point of a nonlinear system by linearising it, and know when linearisation is not enough.

## 4.1 Linearisation

Consider $\dot{\mathbf x} = F(\mathbf x)$ in $\mathbb R^n$ with a rest point $F(\mathbf x^\ast) = 0$. Put $\mathbf x = \mathbf x^\ast + \mathbf u$ and expand each component of $F$:

```math
\dot{\mathbf u} = F(\mathbf x^\ast + \mathbf u) = J\,\mathbf u + O(\lVert \mathbf u\rVert^2), \qquad J_{ij} = \left.\frac{\partial F_i}{\partial x_j}\right|_{\mathbf x^\ast}.
```

$J$ is the **Jacobian** at the rest point. Near $\mathbf x^\ast$ the system behaves like the linear system $\dot{\mathbf u} = J\mathbf u$ of Chapter 03, provided that system is not a borderline case.

**Hartman–Grobman theorem (informal).** If no eigenvalue of $J$ has zero real part (the rest point is *hyperbolic*), the nonlinear flow near $\mathbf x^\ast$ is a continuous deformation of the linear flow. Saddles stay saddles, stable spirals stay stable spirals. If some eigenvalue has zero real part (centers, zero eigenvalues), the nonlinear terms decide and linearisation cannot answer the question.

## 4.2 Routh–Hurwitz: stability without computing eigenvalues

The rest point is asymptotically stable when every root of the characteristic polynomial

```math
\det(\lambda I - J) = \lambda^n + a_1\lambda^{n-1} + \dots + a_{n-1}\lambda + a_n
```

has negative real part. The Routh–Hurwitz criterion checks this from the coefficients alone:

| Dimension | Necessary and sufficient conditions |
|---|---|
| $n = 2$ | $a_1 \gt 0,\ a_2 \gt 0$, i.e. $\mathrm{tr}\thinspace J \lt 0$ and $\det J \gt 0$ |
| $n = 3$ | $a_1 \gt 0,\ a_3 \gt 0,\ a_1 a_2 \gt a_3$ |
| general $n$ | all leading principal minors of the Hurwitz matrix are positive |

The Hurwitz matrix has $a_{2j-i}$ in row $i$, column $j$ (with $a_0 = 1$ and $a_k = 0$ outside $0 \le k \le n$). For $n = 3$:

```math
H = \begin{pmatrix} a_1 & a_3 & 0 \\ 1 & a_2 & 0 \\ 0 & a_1 & a_3 \end{pmatrix}, \qquad
\text{minors: } a_1,\quad a_1a_2 - a_3,\quad a_3(a_1a_2 - a_3).
```

A useful necessary condition: if any $a_k \le 0$, the rest point is not asymptotically stable.

**Worked example.** $(\lambda + 1)^3 = \lambda^3 + 3\lambda^2 + 3\lambda + 1$: $a_1 = 3 \gt 0$, $a_3 = 1 \gt 0$, $a_1 a_2 = 9 \gt 1$, so it is stable, as it should be. For $\lambda^3 + \lambda^2 + \lambda + 2$, $a_1 a_2 = 1 \lt 2$: two roots have positive real part, even though every coefficient is positive.

The test `test_routh_hurwitz_against_roots` checks the criterion against computed eigenvalues for 300 random matrices of size 2 to 4.

## 4.3 Worked example: Rock–Paper–Scissors

Rock beats Scissors, Scissors beats Paper, Paper beats Rock. A win pays $a \gt 0$ and a loss costs $b \gt 0$:

```math
A = \begin{pmatrix} 0 & -b & a \\ a & 0 & -b \\ -b & a & 0 \end{pmatrix}
\qquad (\text{rows and columns ordered Rock, Paper, Scissors}).
```

By symmetry the interior rest point is $\mathbf x^\ast = (1/3, 1/3, 1/3)$. Take the standard game $a = b = 1$ first.

**Step 1: reduce to two variables.** For $a = b$ the matrix is skew-symmetric ($A^\top = -A$), so $\bar f = \mathbf x^\top A\mathbf x = 0$ and $\dot x_i = x_i f_i$, with $f_1 = x_3 - x_2$ and $f_2 = x_1 - x_3$. Eliminate $x_3 = 1 - x_1 - x_2$:

```math
\dot x_1 = x_1(1 - x_1 - 2x_2), \qquad \dot x_2 = x_2(2x_1 + x_2 - 1).
```

**Step 2: differentiate.**

```math
J = \begin{pmatrix} 1 - 2x_1 - 2x_2 & -2x_1 \\ 2x_2 & 2x_1 + 2x_2 - 1 \end{pmatrix}.
```

**Step 3: evaluate at $(1/3, 1/3)$.**

```math
J^\ast = \begin{pmatrix} -1/3 & -2/3 \\ 2/3 & 1/3 \end{pmatrix}, \qquad \mathrm{tr}\,J^\ast = 0, \quad \det J^\ast = -\tfrac19 + \tfrac49 = \tfrac13 .
```

**Step 4: interpret.** The eigenvalues are $\pm i/\sqrt 3$, a linear center. This is the non-hyperbolic case where Hartman–Grobman says nothing. Whether the nonlinear system really cycles, spirals in, or spirals out must be settled by another argument. Chapter 05 supplies it: the product $x_1x_2x_3$ is conserved when $a = b$, it grows when $a \gt b$, and it shrinks when $a \lt b$ (Figure 4).

![Rock-Paper-Scissors on the simplex](../figures/fig04_rps_simplex.png)

**Figure 4.** Replicator dynamics of Rock–Paper–Scissors. Left: wins outweigh losses and the population spirals into the mixed equilibrium. Middle: closed orbits. Right: the orbit approaches the boundary (a heteroclinic cycle).

## 4.4 How delays enter this picture

Wesson & Rand (2015, paper 49) take exactly this Rock–Paper–Scissors replicator system and compute each strategy's fitness from the population state a time $T$ earlier. With $T$ as the bifurcation parameter, they show that the interior equilibrium undergoes a non-degenerate Hopf bifurcation, and they approximate the resulting limit cycles with Lindstedt's method (as stated in the paper's abstract). The Jacobian computed here is the delay-free starting point of that analysis. Chapters 06 and 07 explain the two ingredients, Hopf bifurcations and delays.

## Key takeaways

- Linearise with the Jacobian; hyperbolic rest points inherit the linear picture (Hartman–Grobman).
- Routh–Hurwitz decides stability from polynomial coefficients; in 2-D it reduces to $\mathrm{tr}\thinspace J \lt 0 \lt \det J$.
- Rock–Paper–Scissors has a linear center at $(1/3,1/3,1/3)$, so its fate depends on nonlinear terms.

**Code.** `foundations.stability.numerical_jacobian`, `routh_hurwitz`, `hurwitz_matrix`, `is_hyperbolic`. **Tests.** `test_rps_jacobian_at_centre`, `test_routh_hurwitz_against_roots`, `test_routh_hurwitz_cubic_condition`.
