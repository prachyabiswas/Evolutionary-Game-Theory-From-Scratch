# 06 · Limit Cycles and the Hopf Bifurcation

**Goal.** Understand how a stable equilibrium can give way to a stable oscillation, which is the mechanism behind oscillating cooperation in delayed and mutating populations.

## 6.1 Closed orbits versus limit cycles

A **closed orbit** is a periodic trajectory. The centers of Chapters 03–05 produce whole families of them, one through every starting point, and no orbit attracts its neighbours. A **limit cycle** is an *isolated* closed orbit: nearby trajectories spiral toward it (stable limit cycle) or away from it (unstable). A stable limit cycle is a robust, self-sustained oscillation. Its amplitude and period are fixed by the system, not by the initial condition.

## 6.2 When can limit cycles exist?

- **One dimension: never** (Chapter 02).
- **Two dimensions, Poincaré–Bendixson theorem:** if a trajectory stays in a closed bounded region that contains no rest point, it approaches a closed orbit. This is the standard way to prove that a cycle exists.
- **Bendixson–Dulac criterion (negative test):** if the divergence $\nabla\cdot F$ has one sign and is not identically zero on a simply connected region, there is no closed orbit in that region.
- **Delay equations** are infinite-dimensional (Chapter 07), so even a single delayed variable can oscillate. This is how a two-strategy game gets cycles (Mittal et al. 2020, paper 50).

## 6.3 The Hopf bifurcation

Let a rest point depend on a parameter $\mu$, and suppose the Jacobian has a complex pair of eigenvalues

```math
\lambda(\mu) = \alpha(\mu) \pm i\,\omega(\mu).
```

**Hopf conditions.** At $\mu = \mu_c$:

1. $\alpha(\mu_c) = 0$ and $\omega(\mu_c) = \omega_0 \ne 0$: a pair is on the imaginary axis;
2. $\alpha'(\mu_c) \ne 0$: the pair crosses with nonzero speed (transversality);
3. every other eigenvalue has negative real part.

Then a family of periodic orbits is born at $\mu_c$, with period close to $2\pi/\omega_0$.

**Normal form.** In polar coordinates $(r, \theta)$ around the rest point, the generic dynamics near the bifurcation reduce to

```math
\dot r = \mu r - \ell\, r^3, \qquad \dot\theta = \omega_0 .
```

Analyse the radial equation as a one-dimensional flow (Chapter 02):

- rest points $r = 0$ and $r = \sqrt{\mu/\ell}$ when $\mu/\ell \gt 0$;
- **supercritical case** ($\ell \gt 0$): for $\mu \lt 0$ the origin is a stable spiral; for $\mu \gt 0$ it is unstable and a **stable** limit cycle of radius $\sqrt{\mu/\ell}$ appears. The oscillation grows continuously from zero, with amplitude $\propto \sqrt{\mu - \mu_c}$;
- **subcritical case** ($\ell \lt 0$): an **unstable** cycle exists for $\mu \lt 0$ and shrinks onto the origin. Beyond $\mu_c$ the system jumps to a distant attractor. This transition is abrupt and can show hysteresis.

The first Lyapunov coefficient (the sign of $\ell$) decides which case applies. Wesson & Rand (2015, paper 49) obtain the amplitude of the delayed Rock–Paper–Scissors cycles with Lindstedt's perturbation method. That method computes the same information without first bringing the system to normal form.

## 6.4 Reading a Hopf bifurcation from simulations

Figure 5b (Chapter 07) is a numerical bifurcation diagram. For each value of the delay it plots the amplitude of the late-time oscillation. The amplitude is zero below the predicted critical delay and grows continuously above it. This is the signature of a supercritical Hopf bifurcation, and it is consistent with the stable limit cycles reported for the delayed replicator–mutator equation (Mittal et al. 2020).

## 6.5 Hopf bifurcations in EGT

| Source of oscillation | Bifurcation parameter | Reference |
|---|---|---|
| delayed fitness in Rock–Paper–Scissors | delay $T$ | Wesson & Rand (2015), paper 49 |
| delay plus mutation in $2\times2$ games | delay $\tau$, mutation rates | Mittal et al. (2020), paper 50 |
| delayed information in the Snowdrift game | delay $\tau$ | Chapter 07 of these notes |
| environmental feedback (decaying resource) | feedback speed $\varepsilon$ | Tilman, Plotkin & Akçay (2020), paper 38; Section 6.7 |

Not every bifurcation in learning dynamics is a Hopf bifurcation. The exploration-driven transition in the Battle of the Sexes discussed by Bloembergen et al. (2015, paper 40) is a pitchfork (Chapter 02): rest points split, and no cycle is born.

The common thread of the Hopf cases is that something breaks the non-hyperbolic center or adds a lag to a stable spiral. A pair of eigenvalues then crosses the imaginary axis.

## 6.6 Why limit cycles matter for cooperation

Mittal et al. (2020) argue that a stable limit cycle is itself a route to cooperation. In a game where defection is the stable Nash outcome, a stable cycle keeps cooperators present at all times, oscillating instead of going extinct. Their abstract also reports two asymmetries. Mutation alone never produces such oscillations in two-strategy games, because the system stays one-dimensional. A delay can produce them. But there are cases where delay without mutation cannot produce a Hopf bifurcation.

## 6.7 An eco-evolutionary Hopf bifurcation (paper 38)

Tilman, Plotkin & Akçay (2020, paper 38) let the environment have its own dynamics. A low-impact strategy L (frequency $x$) and a high-impact strategy H play the game

```math
\Pi(n) = (1-n)\begin{pmatrix} R_0 & S_0 \\ T_0 & P_0 \end{pmatrix} + n\begin{pmatrix} R_1 & S_1 \\ T_1 & P_1 \end{pmatrix}
```

(their Eq. 5; rows and columns ordered L, H), where $n = 1$ is a rich environment and $n = 0$ a poor one. For a decaying resource, such as a pollutant that each strategy emits at its own rate, the environment relaxes towards the current strategy mix (their Eq. 10, with the decay rate absorbed into $\varepsilon$):

```math
\dot x = x(1-x)\,g(x,n), \qquad \dot n = \varepsilon\,(x - n), \qquad g = \pi_L - \pi_H .
```

**Four incentives.** The paper's Eqs. 11–14 summarise the game by the incentive to switch strategy at each corner of the state space:

| Incentive | Formula | Meaning |
|---|---|---|
| $\Delta^1_L$ | $T_1 - R_1$ | lead a "gold rush": switch to H when everyone plays L in a rich environment |
| $\Delta^1_H$ | $P_1 - S_1$ | follow the gold rush: switch to H when everyone already plays H |
| $\delta^0_H$ | $S_0 - P_0$ | lead an environmental movement: switch to L when everyone plays H in a poor environment |
| $\delta^0_L$ | $R_0 - T_0$ | follow the movement: switch to L when everyone already plays L |

**Step 1: the corners.** At $(0,0)$ the Jacobian is triangular, with eigenvalues $g(0,0) = \delta^0_H$ and $-\varepsilon$, so all-H in a poor environment is stable only if $\delta^0_H \lt 0$. At $(1,1)$ the eigenvalues are $-g(1,1) = \Delta^1_L$ and $-\varepsilon$, so all-L in a rich environment is stable only if $\Delta^1_L \lt 0$. These are the paper's corner conditions. When both incentives to *lead* are positive, neither corner is stable.

**Step 2: interior rest points.** $\dot n = 0$ forces $n = x$, so interior rest points solve $G(x) = g(x, x) = 0$. Since $g$ is linear in $x$ and in $n$, $G$ is at most quadratic, and there are at most two interior rest points.

**Step 3: the Jacobian.** At an interior rest point $(x^\ast, x^\ast)$, $g = 0$, so

```math
J = \begin{pmatrix} x^\ast(1-x^\ast)\,g_x & x^\ast(1-x^\ast)\,g_n \\ \varepsilon & -\varepsilon \end{pmatrix},
```

```math
\mathrm{tr}\,J = x^\ast(1-x^\ast)\,g_x - \varepsilon, \qquad \det J = -\varepsilon\,x^\ast(1-x^\ast)\,G'(x^\ast),
```

where $G'(x^\ast) = g_x + g_n$. A rest point with $G'(x^\ast) \gt 0$ has $\det J \lt 0$ and is a saddle. A rest point with $G'(x^\ast) \lt 0$ has $\det J \gt 0$, and its stability is decided by the trace (Section 3.2):

```math
\text{stable} \iff \varepsilon > \varepsilon_{crit} = x^\ast(1-x^\ast)\,g_x(x^\ast, x^\ast), \qquad g_x = (1-n)(\delta^0_L - \delta^0_H) + n(\Delta^1_H - \Delta^1_L).
```

At $\varepsilon = \varepsilon_{crit}$ the eigenvalues are $\pm i\sqrt{\det J}$, and the trace crosses zero with slope $-1$ in $\varepsilon$. These are the Hopf conditions of Section 6.3. So **slow environmental feedback destabilises the mixture**: the environment lags behind the strategies, as a delay would (Chapter 07). Tilman et al. show that this interior rest point can be unstable only if $\Delta^1_H + \delta^0_L \gt 0$ and $\Delta^1_H\delta^0_L \gt \Delta^1_L\delta^0_H$, and then only for $\varepsilon \lt \varepsilon_{crit}$ (their Eqs. 15–17). They find persistent cycles only in that case, and give $\varepsilon_{crit}$ for renewing and decaying resources in their supplementary notes. The trace formula above is our own derivation for the decaying model as written here; the tests check it against the numerical Jacobian.

**Worked example.** Take $R_1 = 3$, $S_1 = 0$, $T_1 = 4$, $P_1 = 2$ and $R_0 = 2$, $S_0 = 1$, $T_0 = 0$, $P_0 = 0$.

1. Incentives: $\Delta^1_L = 1$, $\Delta^1_H = 2$, $\delta^0_L = 2$, $\delta^0_H = 1$. Both incentives to lead are positive, so both corners are unstable. The cycle conditions hold: $2 + 2 \gt 0$ and $2\cdot2 \gt 1\cdot1$.
2. $g(x,n) = (1-n)(1+x) - n(2-x)$, so $G(x) = 1 - 2x$, with $x^\ast = 1/2$ and $G' = -2 \lt 0$.
3. $g_x = 1$ and $g_n = -3$, so $\mathrm{tr}\thinspace J = 1/4 - \varepsilon$ and $\det J = \varepsilon/2$: $\varepsilon_{crit} = 1/4$.
4. For $\varepsilon \lt 1/4$ the mixture repels. The corners are saddles whose stable directions lie along the edges $x = 0$ and $x = 1$, so by Poincaré–Bendixson (Section 6.2) interior orbits approach a closed orbit. For $\varepsilon = 0.1$ this limit cycle almost touches the edges (Figure 9c, in Chapter 05). For $\varepsilon = 0.4$ the mixture is a stable focus.
5. Figure 9d measures the late-time range of $x$ against $\varepsilon$. It shrinks continuously to zero at $\varepsilon_{crit}$: about $0.28$ at $\varepsilon = 0.245$ and $0.12$ at $\varepsilon = 0.249$. A ratio of $2.3$ for a fivefold change in $\varepsilon_{crit} - \varepsilon$ matches the $\sqrt{\varepsilon_{crit} - \varepsilon}$ law of a **supercritical** Hopf bifurcation.

## Key takeaways

- A limit cycle is an isolated, attracting (or repelling) periodic orbit; centers are not limit cycles.
- A Hopf bifurcation happens when a complex pair of eigenvalues crosses the imaginary axis with nonzero speed.
- Supercritical: amplitude grows like $\sqrt{\mu-\mu_c}$; subcritical: sudden jump.
- Slow environmental feedback acts like a delay: below $\varepsilon_{crit} = x^\ast(1-x^\ast)g_x$ the strategy–environment mixture gives way to a limit cycle.

**Code.** The bifurcation diagrams are produced by `fig05_delay_hopf` and `fig09_feedback_games` in `scripts/make_figures.py`; `foundations.feedback`: `tilman_rhs`, `tilman_interior`, `tilman_eps_crit`. **Tests.** `test_delayed_snowdrift_hopf`; `test_trace_changes_sign_at_eps_crit`, `test_limit_cycle_below_and_focus_above_eps_crit`.
