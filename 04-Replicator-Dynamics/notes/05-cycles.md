# 05 · Rock–Paper–Scissors and other cycles

**Goal.** Decide when cyclic competition ends in coexistence, in endless oscillations or in ever longer visits to the corners, and see what mutation and empty space add.

## 5.1 The game

Three strategies beat each other in a circle. A win pays $a \gt 0$, a loss costs $b \gt 0$, a draw gives 0:

```math
A = \begin{pmatrix} 0 & -b & a
\\ a & 0 & -b
\\ -b & a & 0 \end{pmatrix} .
```

There is no pure equilibrium. The centre $m = (1/3, 1/3, 1/3)$ is the only interior rest point; each strategy earns $(a - b)/3$ there.

## 5.2 The sign of $a - b$ decides

Consider the product $V = x_1 x_2 x_3$, which is largest at the centre and 0 on the boundary. By the replicator equation

$$
\frac{d}{dt} \ln V = \sum_i (f_i - \bar f) = \sum_i f_i - 3 \bar f .
$$

*Step 1.* Each column of $A$ adds up to $a - b$, so $\sum_i f_i = a - b$.

*Step 2.* In $\bar f = x \cdot Ax$ every pair $x_i x_j$ appears once with $a$ and once with $-b$, so $\bar f = (a-b)(x_1x_2 + x_2x_3 + x_3x_1)$.

*Step 3.* Use $1 = (x_1 + x_2 + x_3)^2$ to combine the two:

$$
\frac{d}{dt} \ln V = (a - b) \left[ 1 - 3 (x_1x_2 + x_2x_3 + x_3x_1) \right] = \frac{a-b}{2} \left[ (x_1-x_2)^2 + (x_2-x_3)^2 + (x_3-x_1)^2 \right] .
$$

The bracket is positive except at the centre. Therefore

- $a \gt b$ (winning pays more than losing costs): $V$ increases, every interior orbit spirals into the centre, which is an ESS;
- $a = b$ (zero-sum): $V$ is conserved, all orbits are closed;
- $a \lt b$: $V$ decreases to 0, every orbit moves out to the boundary.

The linearisation agrees. The matrix is circulant, and its eigenvalues on the tangent space, divided by 3, are

$$
\lambda = -\frac{a-b}{6} \pm i \frac{a+b}{2 \sqrt 3} .
$$

## 5.3 Unequal stakes

If the stakes differ from pair to pair, call $w_j$ the win *against* strategy $j$ and $l_j$ the loss that $j$ inflicts. Column $j$ of the matrix then holds $0$, $w_j$ and $-l_j$. The rescaling of Chapter 02 moves the interior rest point to the centre, and the result is a clean criterion (Zeeman 1980; Hofbauer & Sigmund 1998):

$$
\det A = w_1 w_2 w_3 - l_1 l_2 l_3 .
$$

- $\det A \gt 0$: all interior orbits converge to the mixture.
- $\det A = 0$: closed orbits.
- $\det A \lt 0$: all interior orbits except the mixture itself approach the boundary.

*Only the products count.* One very profitable win can stabilise a cycle whose other two wins are poor.

*Example.* Wins $(2, 1, 0.8)$ and losses $(1.2, 1, 1)$: $1.6 \gt 1.2$, so the three strategies coexist, although the third win is smaller than every loss.

## 5.4 Heteroclinic cycles

For $a \lt b$ an orbit comes close to all-Rock, then all-Paper, then all-Scissors, and so on. Each visit lasts longer than the one before. How much longer?

*Derivation.* Near a corner the resident has share close to 1. The strategy that beats it grows like $e^{at}$, the strategy that it beats shrinks like $e^{-bt}$.

1. Suppose the $n$-th visit begins when the next invader has the share $e^{-L_n}$. It needs the time $d_n = L_n / a$ to become common, which ends the visit.
2. The strategy that will invade *after that* was the previous resident. At the start of the visit its share was close to 1, and during the visit it shrank to about $e^{-b d_n}$.
3. Hence $L_{n+1} = b d_n$ and

$$
d_{n+1} = \frac{b}{a} \thinspace d_n .
$$

The visits grow geometrically with ratio $b/a$. Corrections near the corners add a constant, so the *increments* $d_{n+1} - d_n$ reach the ratio $b/a$ first. For $b/a = 1.5$ the simulation gives the ratio 1.5000 after fifteen visits.

![Heteroclinic cycle, growth of the visits, and the effect of mutation](../figures/fig03_cycles.png)

**Figure 2.** (a) Shares over time for win 1 and loss 1.5. (b) Increase of the visit length from one visit to the next (circles) and the predicted growth by the factor loss/win (lines). (c) Cyclic competition with empty sites and mutation (Section 5.5): amplitude of the oscillation against the mutation rate; the dashed line is the predicted Hopf point.

*Consequence.* The most recent visit always takes up the fraction $1 - a/b$ of the whole elapsed time. Time averages therefore never settle: they wander along a triangle for ever (Gaunersdorfer 1992; Gaunersdorfer & Hofbauer 1995). The theorem on time averages of Chapter 03 does not apply, because the orbit does not stay away from the boundary.

In reality such a cycle ends quickly. When a share falls below $1/N$ in a population of $N$ players, the strategy is gone, and with it the whole cycle.

## 5.5 Empty sites, reproduction and mutation (paper 3)

Szolnoki et al. (2014, paper 3) review cyclic dominance with a richer set of events. Densities $a, b, c$ of three species leave the fraction $\rho = 1 - a - b - c$ of sites empty. A dominant neighbour removes its prey at rate $p$ or replaces it at rate $z$, individuals reproduce into empty sites at rate $q$, and each species mutates into each of the other two at rate $\mu$:

$$
\dot a = a \left[ q \rho + z (b - c) - p c \right] + \mu (b + c - 2a), \quad \text{and cyclically.}
$$

*Coexistence.* With $a = b = c = s$ the bracket must vanish: $q(1 - 3s) = ps$, so $s = q/(p + 3q)$.

*Stability.* The Jacobian at this point is circulant with the entries $-qs - 2\mu$ on the diagonal, $s(z - q) + \mu$ for the prey and $-s(q + z + p) + \mu$ for the predator. For the oscillating modes the sum of the $q$ terms cancels and the eigenvalues are

$$
\lambda = \frac{sp}{2} - 3 \mu \pm i \frac{\sqrt 3}{2} s (p + 2z) .
$$

Setting the real part to zero gives the critical mutation rate and the frequency at the onset, in agreement with the review:

$$
\mu_H = \frac{pq}{6 (p + 3q)}, \qquad \omega_H = \frac{\sqrt 3 \thinspace q (p + 2z)}{2 (p + 3q)} .
$$

- Without mutation, removal ($p \gt 0$) destabilises coexistence and the system runs into a heteroclinic cycle, as in the May–Leonard model of three competing species (May & Leonard 1975).
- Mutation above $\mu_H$ stabilises coexistence; below it there is a stable limit cycle. For $p = q = 1$ the threshold is $1/24$. Figure 2(c) confirms it.
- With replacement only ($p = q = \mu = 0$) the orbits are closed, the zero-sum case of Section 5.2.

This is a true limit cycle with three strategies. It is possible because empty space and mutation take the model outside the pure replicator equation (Chapter 02).

## 5.6 Cycles in nature and in social dilemmas

Two biological systems made this game famous: the three throat colours of male side-blotched lizards (Sinervo & Lively 1996), and three strains of *E. coli*, of which one produces a toxin, one is resistant and one is sensitive. In flasks, where everybody meets everybody, one strain takes over; on a plate, where interactions are local, all three persist (Kerr et al. 2002). Space keeps the cycle alive (Module 08).

Cycles also arise where nobody designed them. Cooperators, defectors and loners form a Rock–Paper–Scissors cycle in optional public goods games (Module 09), and so do cooperators, defectors and punishers in several models. Szolnoki et al. (2014) collect many examples and stress a counterintuitive effect of unequal strengths: in finite and in spatial systems it is often the **weakest** competitor that survives, because its prey, the enemy of its enemy, becomes abundant (Frean & Abraham 2001).

## Key takeaways

- With win $a$ and loss $b$: coexistence for $a \gt b$, closed orbits for $a = b$, a heteroclinic cycle for $a \lt b$; with unequal stakes compare the products of wins and losses.
- Near a heteroclinic cycle the visits grow by the factor $b/a$ and time averages do not converge.
- Mutation replaces the heteroclinic cycle by a limit cycle, and above $\mu_H = pq/(6(p+3q))$ by steady coexistence.

**Code.** `replicator.cyclic`. **Tests.** `test_replicator_special.py` (determinant criterion on random stakes, growth of the visits, Hopf point).
