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

- rest points $r = 0$ and $r = \sqrt{\mu/\ell}$ when $\mu/\ell > 0$;
- **supercritical case** ($\ell > 0$): for $\mu < 0$ the origin is a stable spiral; for $\mu > 0$ it is unstable and a **stable** limit cycle of radius $\sqrt{\mu/\ell}$ appears. The oscillation grows continuously from zero, with amplitude $\propto \sqrt{\mu - \mu_c}$;
- **subcritical case** ($\ell < 0$): an **unstable** cycle exists for $\mu < 0$ and shrinks onto the origin. Beyond $\mu_c$ the system jumps to a distant attractor. This transition is abrupt and can show hysteresis.

The first Lyapunov coefficient (the sign of $\ell$) decides which case applies. Wesson & Rand (2015, paper 49) obtain the amplitude of the delayed Rock–Paper–Scissors cycles with Lindstedt's perturbation method. That method computes the same information without first bringing the system to normal form.

## 6.4 Reading a Hopf bifurcation from simulations

Figure 5b (Chapter 07) is a numerical bifurcation diagram. For each value of the delay it plots the amplitude of the late-time oscillation. The amplitude is zero below the predicted critical delay and grows continuously above it. This is the signature of a supercritical Hopf bifurcation, and it is consistent with the stable limit cycles reported for the delayed replicator–mutator equation (Mittal et al. 2020).

## 6.5 Hopf bifurcations in EGT

| Source of oscillation | Bifurcation parameter | Reference |
|---|---|---|
| delayed fitness in Rock–Paper–Scissors | delay $T$ | Wesson & Rand (2015), paper 49 |
| delay plus mutation in $2\times2$ games | delay $\tau$, mutation rates | Mittal et al. (2020), paper 50 |
| delayed information in the Snowdrift game | delay $\tau$ | Chapter 07 of these notes |

Not every bifurcation in learning dynamics is a Hopf bifurcation. The exploration-driven transition in the Battle of the Sexes discussed by Bloembergen et al. (2015, paper 40) is a pitchfork (Chapter 02): rest points split, and no cycle is born.

The common thread of the Hopf cases is that something breaks the non-hyperbolic center or adds a lag to a stable spiral. A pair of eigenvalues then crosses the imaginary axis.

## 6.6 Why limit cycles matter for cooperation

Mittal et al. (2020) argue that a stable limit cycle is itself a route to cooperation. In a game where defection is the stable Nash outcome, a stable cycle keeps cooperators present at all times, oscillating instead of going extinct. Their abstract also reports two asymmetries. Mutation alone never produces such oscillations in two-strategy games, because the system stays one-dimensional. A delay can produce them. But there are cases where delay without mutation cannot produce a Hopf bifurcation.

## Key takeaways

- A limit cycle is an isolated, attracting (or repelling) periodic orbit; centers are not limit cycles.
- A Hopf bifurcation happens when a complex pair of eigenvalues crosses the imaginary axis with nonzero speed.
- Supercritical: amplitude grows like $\sqrt{\mu-\mu_c}$; subcritical: sudden jump.

**Code.** The bifurcation diagram is produced by `fig05_delay_hopf` in `scripts/make_figures.py`. **Tests.** `test_delayed_snowdrift_hopf`.
