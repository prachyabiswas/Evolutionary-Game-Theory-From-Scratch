# 11 · Numerical Methods

**Goal.** Simulate ODEs, delay equations and Markov chains correctly, and know how to check that a simulation is right.

## 11.1 One-step methods for ODEs

For $\dot{\mathbf x} = F(t, \mathbf x)$ and step size $h$:

| Method | One step from $(t_k, \mathbf x_k)$ | Global error |
|---|---|---|
| Euler | $\mathbf x_{k+1} = \mathbf x_k + hF(t_k, \mathbf x_k)$ | $O(h)$ |
| Heun (improved Euler) | $\mathbf k_1 = F(t_k,\mathbf x_k)$, $\mathbf k_2 = F(t_k + h, \mathbf x_k + h\mathbf k_1)$, $\mathbf x_{k+1} = \mathbf x_k + \frac h2(\mathbf k_1 + \mathbf k_2)$ | $O(h^2)$ |
| Runge–Kutta 4 (RK4) | four slopes (one at $t_k$, two at $t_k + h/2$, one at $t_k + h$), weighted $1:2:2:1$ | $O(h^4)$ |

The RK4 stages are

```math
\begin{aligned}
\mathbf k_1 &= F(t_k, \mathbf x_k), & \mathbf k_2 &= F\bigl(t_k + \tfrac h2, \mathbf x_k + \tfrac h2\mathbf k_1\bigr),
\\ \mathbf k_3 &= F\bigl(t_k + \tfrac h2, \mathbf x_k + \tfrac h2\mathbf k_2\bigr), & \mathbf k_4 &= F(t_k + h, \mathbf x_k + h\mathbf k_3),
\end{aligned}
\qquad \mathbf x_{k+1} = \mathbf x_k + \frac h6(\mathbf k_1 + 2\mathbf k_2 + 2\mathbf k_3 + \mathbf k_4).
```

A method of order $p$ has global error $\approx Ch^p$. Halving $h$ divides the error by $2^p$: by 2 for Euler, 4 for Heun, 16 for RK4. The test `test_convergence_order` measures these ratios on the logistic equation, whose exact solution is known (Chapter 01).

For research code, use an adaptive solver such as `scipy.integrate.solve_ivp` (RK45, or LSODA for stiff problems) with explicit tolerances `rtol` and `atol`. Keep a fixed-step RK4 as an independent check.

![Numerical methods](../figures/fig08_numerical_methods.png)

**Figure 8.** (a) Error at $t = 5$ for the logistic equation: slopes 1, 2 and 4 on log–log axes confirm the orders of Euler, Heun and RK4. (b) For Rock–Paper–Scissors with $a = b$ the product $x_1x_2x_3$ is conserved (Chapter 05). RK4 keeps it constant; Euler with the same step loses half of it by $t = 100$, which on the simplex is a spurious drift toward the boundary.

## 11.2 Check simulations against invariants

Panel (b) of Figure 8 shows the most useful habit in simulation work: **monitor a quantity whose behaviour you know**.

- conserved quantities: $x_1x_2x_3$ in Rock–Paper–Scissors, the KL divergence in zero-sum replicator dynamics (Chapter 05);
- constraints: $\sum_i x_i = 1$ and $x_i \ge 0$ on the simplex;
- exact solutions: logistic growth, the method-of-steps solution of a delay equation on its first interval (Chapter 07);
- analytic thresholds: $k\tau = \pi/2$, the Levin–May bound, $\rho = 1/N$ under neutral drift.

If a simulation shows cycles spiralling outward in a zero-sum game, first check whether the integrator alone does this (Chapter 08). Only then interpret it as a property of the model.

## 11.3 Solving delay equations

`foundations.dde.solve_dde` implements the method of steps on a uniform grid:

1. store the history $\phi$ on $[-\tau, 0]$ on the same grid as the solution;
2. advance with RK4, reading delayed values $x(t - \tau)$ from the stored grid;
3. choose $h$ with $\tau/h$ an integer, so that delayed values at full steps fall exactly on grid points. Half-step values are interpolated linearly.

Things to watch:

- **Discontinuities.** The derivative usually jumps at $t = 0$ and the jump propagates to $t = \tau, 2\tau, \dots$. Fixed-step methods lose some accuracy at these points; adaptive DDE solvers track them explicitly.
- **Transients.** Near a Hopf point, the approach to the final state is slow (Figure 5b). Discard a long initial segment before measuring amplitudes, and make sure the conclusion does not change with a longer run.
- **History.** Results can depend on the history function. A constant history close to the rest point is a neutral default for stability questions.

## 11.4 Simulating Markov chains

- For birth–death chains, compute stationary distributions and fixation probabilities from the closed forms of Chapter 09. They are exact and fast.
- For agent-based simulations, fix and report the random seed (`numpy.random.default_rng(seed)`), run several independent replicates, and report a mean with an interval instead of a single run.
- Compare agent-based results with the mean-field ODE (Chapter 09). Agreement for large $N$ is a strong check of the code; disagreement for small $N$ is often the interesting result.

- Many long-run quantities are solutions of linear systems, so solve them rather than simulate: the stationary distribution of a repeated game (Section 9.6), coalescence times on a graph (Section 9.8). A simulation then becomes an independent check of the linear algebra.

## 11.5 Heteroclinic cycles: change coordinates

Orbits that approach a heteroclinic cycle (Sections 5.5 and 5.7) come closer and closer to the boundary of the state space. In double precision, $1 - x$ cannot be smaller than about $10^{-16}$, so the computed orbit is eventually rounded onto an edge and stops moving. That is an artefact of the number format, not of the model.

The cure is to integrate in **logit coordinates**, $u = \ln\frac{x}{1-x}$. For any equation of the form $\dot x = x(1-x)\thinspace h$,

```math
\dot u = \frac{\dot x}{x(1-x)} = h ,
```

which is smooth on the whole real line. Approaching the edge now means $u \to \pm\infty$, which floating-point numbers handle without trouble. `foundations.feedback.weitz_logit_rhs` does this for the feedback game, and Figure 9b was computed this way. For the replicator equation on a simplex the same idea uses $u_i = \ln(x_i/x_n)$, with $\dot u_i = f_i - f_n$.

## 11.6 Reproducibility checklist

- [ ] Every figure is produced by a script in the repository (`scripts/make_figures.py`).
- [ ] Every analytical claim in the notes has a test (`tests/`).
- [ ] Step sizes, tolerances, seeds and run lengths are written in the code, not chosen by hand.
- [ ] Results are checked against at least one invariant or known solution.

Run everything from the module folder:

```bash
python -m pytest tests            # 83 checks of the claims in these notes
python scripts/make_figures.py    # regenerates every figure in figures/
```

## Key takeaways

- Euler, Heun and RK4 have global errors of order 1, 2 and 4; verify the order on a problem with a known solution.
- Conserved quantities and analytic thresholds are the best tests of a simulation.
- Delay equations need a history and a grid aligned with the delay; Markov chains need seeds and replicates.
- Near heteroclinic cycles, integrate in logit coordinates so that rounding does not stick the orbit to the boundary.

**Code.** `foundations.odes`, `foundations.dde`, `foundations.feedback.weitz_logit_rhs`. **Tests.** `test_convergence_order`, `test_rk4_matches_logistic_solution`, `test_dde_without_feedback_is_exact`, `test_asymmetric_game_approaches_heteroclinic_cycle`.
