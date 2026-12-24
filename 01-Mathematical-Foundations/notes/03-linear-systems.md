# 03 · Linear Systems in the Plane

**Goal.** Solve $\dot{\mathbf x} = A\mathbf x$ for a $2 \times 2$ matrix $A$, and classify the rest point at the origin from two numbers: the trace and the determinant.

Three-strategy games live on a two-dimensional simplex, and two-population games with two strategies each live on a square. Near a rest point, both look like a planar linear system. This chapter is therefore the local picture of every two-dimensional EGT model.

## 3.1 Solving with eigenvalues

Try a solution of the form $\mathbf x(t) = e^{\lambda t}\mathbf v$. Substituting gives $\lambda e^{\lambda t}\mathbf v = A e^{\lambda t}\mathbf v$, that is

```math
A\mathbf v = \lambda \mathbf v .
```

So $\lambda$ must be an eigenvalue and $\mathbf v$ an eigenvector. If $A$ has two distinct eigenvalues $\lambda_1, \lambda_2$ with eigenvectors $\mathbf v_1, \mathbf v_2$, linearity gives the general solution

```math
\mathbf x(t) = c_1 e^{\lambda_1 t}\mathbf v_1 + c_2 e^{\lambda_2 t}\mathbf v_2,
```

with $c_1, c_2$ fixed by $\mathbf x(0)$.

## 3.2 Trace and determinant decide everything

For

```math
A = \begin{pmatrix} a & b \\ c & d \end{pmatrix},
```

the characteristic equation $\det(A - \lambda I) = 0$ expands to

```math
\lambda^2 - \tau\lambda + \Delta = 0, \qquad \tau = a + d = \mathrm{tr}\,A,\quad \Delta = ad - bc = \det A,
```

so

```math
\lambda_{1,2} = \frac{\tau \pm \sqrt{\tau^2 - 4\Delta}}{2}, \qquad \lambda_1 + \lambda_2 = \tau,\quad \lambda_1\lambda_2 = \Delta .
```

| Condition | Eigenvalues | Rest point |
|---|---|---|
| $\Delta \lt 0$ | real, opposite signs | **saddle** (always unstable) |
| $\Delta \gt 0,\ \tau^2 \gt 4\Delta$ | real, same sign | **node**: stable if $\tau \lt 0$, unstable if $\tau \gt 0$ |
| $\Delta \gt 0,\ \tau^2 \lt 4\Delta$ | complex pair $\alpha \pm i\omega$ with $\alpha = \tau/2$ | **spiral**: stable if $\tau \lt 0$, unstable if $\tau \gt 0$ |
| $\Delta \gt 0,\ \tau = 0$ | purely imaginary $\pm i\sqrt{\Delta}$ | **center**: closed orbits |
| $\Delta = 0$ | a zero eigenvalue | a line of rest points (degenerate) |

The stability rule is short: **the origin is asymptotically stable if and only if $\tau \lt 0$ and $\Delta \gt 0$.** This is the two-dimensional Routh–Hurwitz criterion (Chapter 04).

For complex eigenvalues $\alpha \pm i\omega$, solutions behave like $e^{\alpha t}(\cos \omega t,\ \sin \omega t)$. The real part sets growth or decay and the imaginary part sets the rotation speed, with period $2\pi/\omega$.

![Linear phase portraits](../figures/fig03_linear_phase_portraits.png)

**Figure 3.** The four generic pictures: saddle, node, spiral and center, with their trace and determinant.

## 3.3 Worked examples

**A saddle.**

```math
A = \begin{pmatrix} 1 & 1 \\ 4 & 1\end{pmatrix}, \qquad \tau = 2,\quad \Delta = 1 - 4 = -3 < 0 .
```


1. $\lambda = \tfrac{2 \pm \sqrt{4 + 12}}{2} = \tfrac{2 \pm 4}{2}$, so $\lambda_1 = 3$ and $\lambda_2 = -1$.
2. For $\lambda_1 = 3$: the first row of $A - 3I$ is $(-2,\ 1)$, so $-2v_1 + v_2 = 0$ and $\mathbf v_1 = (1, 2)$.
3. For $\lambda_2 = -1$: the first row of $A + I$ is $(2,\ 1)$, so $2v_1 + v_2 = 0$ and $\mathbf v_2 = (1, -2)$.
4. Solution: $\mathbf x(t) = c_1 e^{3t}(1,2) + c_2 e^{-t}(1,-2)$. Points on the line through $(1,-2)$ approach the origin (the stable manifold). Every other point eventually escapes along $(1,2)$.

**A stable spiral.**

```math
A = \begin{pmatrix} -1 & 2 \\ -2 & -1\end{pmatrix}, \qquad \tau = -2,\quad \Delta = 1 + 4 = 5,\quad \tau^2 - 4\Delta = -16 < 0 .
```


1. $\lambda = \tfrac{-2 \pm 4i}{2} = -1 \pm 2i$.
2. Trajectories decay like $e^{-t}$ and turn with angular frequency 2, so the period is $\pi$.
3. Direction of rotation: at $(1, 0)$ the velocity is $A(1,0)^\top = (-1, -2)$, pointing downward, so the rotation is clockwise.

## 3.4 Why centers are fragile

A center needs $\tau = 0$ exactly. Any perturbation of $A$, however small, makes $\tau$ slightly positive or negative and turns the closed orbits into slow spirals. This **structural instability** matters for EGT:

- The replicator dynamics of zero-sum games such as Matching Pennies or standard Rock–Paper–Scissors have centers (Chapter 04).
- Adding an exploration term (Boltzmann Q-learning), mutation, or discretisation in time destroys the center. Bloembergen et al. (2015, paper 40) note that in Matching Pennies, Cross learning and the replicator dynamics cycle, while FAQ-learning spirals inward to the Nash equilibrium. Bailey & Piliouras (2018, paper 43) show that multiplicative weights move away from it (Chapter 08).

Whether a model cycles, converges or diverges near a center is decided by terms that a linear analysis ignores. Chapter 05 gives the tool for those cases.

## Key takeaways

- $\dot{\mathbf x} = A\mathbf x$ is solved by eigenvalues and eigenvectors.
- Trace and determinant classify the origin: saddle ($\Delta \lt 0$), node or spiral ($\Delta \gt 0$), stable iff $\tau \lt 0 \lt \Delta$.
- Centers are knife-edge cases; small model changes turn them into spirals.

**Code.** `foundations.stability.classify_2d`. **Tests.** `test_classify_2d`.
