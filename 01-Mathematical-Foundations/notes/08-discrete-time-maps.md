# 08 · Discrete-Time Maps and Multiplicative Weights

**Goal.** Analyse dynamics that update in rounds, see how discretisation can change stability, and relate the most common learning algorithm, multiplicative weights (Hedge), to the replicator equation.

## 8.1 Fixed points of maps

A discrete-time system is a map $\mathbf x_{t+1} = G(\mathbf x_t)$. A fixed point satisfies $G(\mathbf x^\ast) = \mathbf x^\ast$. Linearising with $\mathbf x_t = \mathbf x^\ast + \mathbf u_t$:

```math
\mathbf u_{t+1} \approx J\,\mathbf u_t, \qquad J = DG(\mathbf x^\ast) \quad\Longrightarrow\quad \mathbf u_t \approx J^t\mathbf u_0 .
```

**Stability rule for maps:** $\mathbf x^\ast$ is asymptotically stable if every eigenvalue of $J$ lies **inside the unit circle**, $\lvert\lambda\rvert \lt 1$, and unstable if one lies outside. In one dimension the condition is $\lvert G'(x^\ast)\rvert \lt 1$. A negative eigenvalue gives a sign flip at every step. That is an oscillation of period two, something continuous one-dimensional flows cannot do.

| | Continuous time $\dot{\mathbf x} = F(\mathbf x)$ | Discrete time $\mathbf x_{t+1} = G(\mathbf x_t)$ |
|---|---|---|
| stable if | $\mathrm{Re}\thinspace \lambda \lt 0$ | $\lvert\lambda\rvert \lt 1$ |
| boundary | imaginary axis | unit circle |
| loss of stability | Hopf (complex pair crosses) | flip ($\lambda = -1$), fold ($\lambda = 1$), Neimark–Sacker (complex pair crosses) |

## 8.2 Discretisation can create instability

Apply Euler's method with step $h$ to the stable equation $\dot x = -kx$:

```math
x_{t+1} = x_t - hk\,x_t = (1 - hk)\,x_t .
```

The fixed point $0$ is stable iff $\lvert 1 - hk\rvert \lt 1$, i.e. $0 \lt hk \lt 2$. For $1 \lt hk \lt 2$ the iterates alternate in sign while shrinking. For $hk \gt 2$ they explode, although the differential equation is perfectly stable. **The step size is part of the model.**

A center is even more fragile. For $\dot{\mathbf x} = A\mathbf x$ with eigenvalues $\pm i\omega$, the Euler map has eigenvalues $1 \pm ih\omega$, of modulus $\sqrt{1 + h^2\omega^2} \gt 1$ for every $h \gt 0$. Euler steps always spiral outward from a center. Figure 8b in Chapter 11 shows this drift for Rock–Paper–Scissors.

**The logistic map.** $x_{t+1} = r x_t(1 - x_t)$ has the fixed point $x^\ast = 1 - 1/r$ with $G'(x^\ast) = 2 - r$. It is stable for $1 \lt r \lt 3$. At $r = 3$ the eigenvalue passes $-1$ and a period-2 cycle appears (a flip bifurcation). Further period doublings follow and lead to chaos. The continuous logistic equation of Chapter 01 can do none of this. Barfuss et al. (2019, paper 47) find fixed points, limit cycles and deterministic chaos in the discrete-time deterministic limit of reinforcement learning, which is a reminder that update rules in rounds can behave very differently from their continuous counterparts.

## 8.3 The discrete replicator equation

With positive payoffs, a classical discrete-generation model lets each strategy grow in proportion to its payoff:

```math
x_i' = x_i \,\frac{f_i(x)}{\bar f(x)} .
```

It keeps $x$ on the simplex and has the same rest points as the continuous equation, but its stability can differ. Alboszta & Miękisz (2004) studied how a delay in this map can destabilise an ESS (the result is summarised in Chapter 07).

## 8.4 Multiplicative weights (Hedge)

A learner with mixed strategy $x_t$ observes the payoff vector $u_t$ of all its actions and updates

```math
x_{t+1,i} = \frac{x_{t,i}\,e^{\eta\, u_{t,i}}}{\sum_j x_{t,j}\,e^{\eta\, u_{t,j}}} .
```

This is the **multiplicative weights update (MWU)**, also called Hedge (Freund & Schapire 1999). Two facts connect it to EGT.

**Fact 1: MWU is an Euler step of the replicator equation, to first order.** Expand $e^{\eta u_i} = 1 + \eta u_i + O(\eta^2)$:

```math
x_{t+1,i} = \frac{x_{t,i}(1 + \eta u_i)}{1 + \eta\,\bar u} + O(\eta^2) = x_{t,i} + \eta\,x_{t,i}(u_i - \bar u) + O(\eta^2), \qquad \bar u = \sum_j x_{t,j}u_j .
```

With $u = Ax$ this is exactly an Euler step of size $\eta$ for $\dot x_i = x_i(f_i - \bar f)$.

**Fact 2: MWU plays the softmax of cumulative payoffs.** Unrolling the update from a uniform start,

```math
x_{t,i} = \frac{\exp\bigl(\eta\sum_{s<t} u_{s,i}\bigr)}{\sum_j \exp\bigl(\eta\sum_{s<t} u_{s,j}\bigr)} = \mathrm{softmax}_\eta\Bigl(\textstyle\sum_{s<t} u_s\Bigr)_i ,
```

which is the discrete-time version of exponential reinforcement learning (Chapter 10).

## 8.5 Zero-sum games: continuous cycles, discrete divergence

Take Matching Pennies, where player 1 wins $+1$ when the coins match and player 2 wins when they differ, so $B = -A$ with

```math
A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}.
```

The unique Nash equilibrium is $(1/2, 1/2)$ for both players.

- **Continuous time.** By Chapter 05, $D_{\mathrm{KL}}(p\Vert x) + D_{\mathrm{KL}}(q\Vert y)$ is conserved, so the replicator dynamics cycle on closed orbits. Mertikopoulos, Papadimitriou & Piliouras (2018, paper 44) show that cycling, in the sense of Poincaré recurrence, holds for every follow-the-regularised-leader dynamic, not only the replicator.
- **Discrete time.** For MWU, Bailey & Piliouras (2018, paper 43) show that in zero-sum games with an interior equilibrium the KL divergence from the equilibrium never decreases. Play moves away from the equilibrium toward the boundary, and this persists even when the agents use different and decreasing step sizes (as stated in the paper's abstract). The reason is the outward spiral of Section 8.2: a discrete step on a center gains a little distance each round.
- **Time averages.** The averaged strategies $\frac1T\sum_{t \lt T} x_t$ still approach the equilibrium in this example (green curve in Figure 6). This is why "no-regret learning converges in zero-sum games" is true for averages, but not for the strategies actually played.

![Hedge versus replicator in Matching Pennies](../figures/fig06_mwu_vs_replicator.png)

**Figure 6.** Matching Pennies. (a) The replicator dynamics cycle on a closed orbit (blue). Hedge with $\eta = 0.1$ spirals outward to the boundary (red), while its time average approaches the equilibrium (green). (b) The KL divergence to the equilibrium is constant in continuous time and increases under Hedge.

**Practical consequence.** If learning agents are meant to approximate replicator dynamics, small or decreasing step sizes are not enough to guarantee convergence in competitive games. One needs averaging, extra damping such as an exploration term (Chapter 10), or optimistic variants of the update.

## Key takeaways

- Maps are stable when the eigenvalues of their Jacobian lie inside the unit circle.
- Discretising a stable ODE can make it unstable; discretising a center always spirals outward.
- Multiplicative weights is the replicator equation plus $O(\eta^2)$ terms. In zero-sum games those terms push play away from equilibrium, even though the time average converges.

**Code.** `foundations.maps.mwu_step`, `mwu_two_player`, `discrete_replicator_step`, `replicator_two_player`, `kl_divergence`. **Tests.** `test_mwu_is_replicator_to_first_order`, `test_mwu_drifts_away_from_equilibrium_in_matching_pennies`, `test_discrete_replicator_stays_on_simplex`.
