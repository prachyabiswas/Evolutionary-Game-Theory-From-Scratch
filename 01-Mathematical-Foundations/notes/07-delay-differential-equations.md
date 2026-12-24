# 07 · Delay Differential Equations

**Goal.** Analyse dynamics that respond to the past, derive the classical stability threshold $k\tau = \pi/2$, and apply it to a delayed Snowdrift game, where it gives the critical delay in closed form.

## 7.1 Why delays appear in evolutionary games

Strategy updates rarely use the current state of the population:

- **Information lag (social delay).** Individuals see payoffs or strategy frequencies that are already out of date.
- **Biological delay.** The effect of an interaction is realised later, for example after maturation.
- **Learning agents.** Algorithms update from batches, replay buffers or slow observation channels, so their feedback is stale by construction.

Mittal et al. (2020, paper 50) describe the first two types and summarise an earlier result of Alboszta & Miękisz (2004). A mixed ESS is asymptotically stable for small social delays but loses stability once the delay exceeds a threshold, unlike the case of biological delay. This chapter derives such a threshold.

## 7.2 What a delay equation is

A delay differential equation (DDE) with constant delay $\tau \gt 0$ has the form

```math
\dot x(t) = F\bigl(x(t),\, x(t - \tau)\bigr).
```

To start it, a single number $x(0)$ is not enough: the whole **history** $x(s) = \phi(s)$ for $s \in [-\tau, 0]$ must be given. The state of the system at time $t$ is the function segment $\lbrace x(s) : t - \tau \le s \le t\rbrace$, an element of an infinite-dimensional space. This is why a single delayed variable can oscillate, while a one-dimensional ODE cannot (Chapter 02).

**Method of steps (worked example).** Solve $\dot x(t) = -x(t-1)$ with $\phi \equiv 1$.

1. On $[0,1]$, $t - 1 \in [-1, 0]$, so $x(t-1) = 1$ and $\dot x = -1$: $x(t) = 1 - t$.
2. On $[1,2]$, $x(t-1) = 1 - (t-1) = 2 - t$, so $\dot x = -(2 - t)$ and

```math
x(t) = x(1) - \int_1^t (2 - s)\,ds = -2t + \tfrac{t^2}{2} + \tfrac32 \qquad (x(1) = 0,\ x(2) = -\tfrac12).
```

3. Continue interval by interval. Each step is an ordinary integration with a known forcing term. The derivative jumps at $t = 0$ (from $0$ to $-1$), and that kink travels forward to $t = 1, 2, \dots$, becoming smoother at each step.

The solver in `foundations.dde.solve_dde` applies the same idea numerically, with a Runge–Kutta step on each interval (Chapter 11).

## 7.3 The linear delay equation and the threshold $\pi/2$

The prototype is

```math
\dot x(t) = -k\, x(t - \tau), \qquad k > 0 .
```

Without delay, $x$ decays like $e^{-kt}$. With delay, the correction arrives late and can overshoot.

**Step 1: characteristic equation.** Try $x = e^{\lambda t}$: $\lambda e^{\lambda t} = -k e^{\lambda(t - \tau)}$, so

```math
\lambda + k\, e^{-\lambda\tau} = 0 .
```

This transcendental equation has infinitely many roots, one for each dimension of the infinite-dimensional state. The zero solution is stable when all of them have negative real part.

**Step 2: find where a root sits on the imaginary axis.** Put $\lambda = i\omega$ with $\omega \gt 0$ and use $e^{-i\omega\tau} = \cos\omega\tau - i\sin\omega\tau$:

```math
i\omega + k\cos\omega\tau - i k \sin\omega\tau = 0 .
```

Real part: $k\cos\omega\tau = 0$, so $\cos\omega\tau = 0$. Imaginary part: $\omega = k\sin\omega\tau$. With $\cos = 0$ we have $\sin = \pm1$, and $\omega \gt 0$ forces $\sin\omega\tau = 1$. Hence

```math
\omega = k, \qquad \omega\tau = \frac{\pi}{2} \quad\Longrightarrow\quad \boxed{\,k\tau = \frac{\pi}{2}\,}.
```

**Step 3: direction of crossing.** Differentiate the characteristic equation with respect to $\tau$ and use $k e^{-\lambda\tau} = -\lambda$:

```math
\frac{d\lambda}{d\tau} = -\frac{\lambda^2}{1 + \lambda\tau}
\quad\Longrightarrow\quad
\mathrm{Re}\,\frac{d\lambda}{d\tau}\Big|_{\lambda = i\omega} = \mathrm{Re}\,\frac{\omega^2}{1 + i\omega\tau} = \frac{\omega^2}{1 + \omega^2\tau^2} > 0 .
```

The pair moves from the left half-plane into the right one, which is the transversality condition of a Hopf bifurcation (Chapter 06).

**Result.**

| $k\tau$ | behaviour |
|---|---|
| $\le 1/e$ | monotone decay (a real negative root exists) |
| $(1/e,\ \pi/2)$ | damped oscillation |
| $= \pi/2$ | neutral oscillation with frequency $\omega = k$, period $2\pi/k = 4\tau$ |
| $\gt \pi/2$ | growing oscillation (unstable) |

The period at onset is **four delays**. This is a useful rule of thumb when reading simulations.

## 7.4 The delayed logistic equation

For Hutchinson's equation $\dot x = r x(t)\bigl(1 - x(t-\tau)/K\bigr)$, put $x = K(1 + u)$:

```math
\dot u = r(1 + u)\bigl(-u(t - \tau)\bigr) \approx -r\, u(t - \tau).
```

This is Section 7.3 with $k = r$. The carrying capacity is stable for $r\tau \lt \pi/2$, and the population oscillates for $r\tau \gt \pi/2$.

## 7.5 A delayed Snowdrift game: the critical delay in closed form

Suppose individuals evaluate payoffs from the population state a time $\tau$ ago (social delay), but switch strategies now:

```math
\dot x(t) = x(t)\bigl(1 - x(t)\bigr)\, h\bigl(x(t - \tau)\bigr), \qquad h(x) = f_C(x) - f_D(x) = -D_g\,x - D_r\,(1 - x).
```

**Step 1: linearise at the interior rest point $x^\ast$.** Write $x = x^\ast + u$. Because $h(x^\ast) = 0$, the only first-order term is

```math
\dot u(t) = x^\ast(1 - x^\ast)\, h'(x^\ast)\, u(t - \tau) = -k\, u(t - \tau), \qquad k = -x^\ast(1-x^\ast)\,h'(x^\ast).
```

**Step 2: compute $k$ from the dilemma strengths.** From Chapter 02, $h' = -(D_g - D_r)$ and $x^\ast = D_r/(D_r - D_g)$, so $x^\ast(1 - x^\ast) = -D_gD_r/(D_g - D_r)^2$, and

```math
k = \frac{-D_g D_r}{D_g - D_r}.
```

In the Chicken (Snowdrift) class, $D_g \gt 0 \gt D_r$, so $k \gt 0$: the rest point is stable without delay.

**Step 3: apply $k\tau = \pi/2$.**

```math
\boxed{\;\tau_c = \frac{\pi}{2k} = \frac{\pi}{2}\left(\frac{1}{D_g} + \frac{1}{\lvert D_r\rvert}\right) = \frac{\pi}{2(R - P)}\left(\frac{1}{D_g'} + \frac{1}{\lvert D_r'\rvert}\right)\;}
```

Stable coexistence of cooperators and defectors survives every delay below $\tau_c$. Above $\tau_c$ the population oscillates around $x^\ast$. The formula is derived in these notes. It shows that **weak dilemmas tolerate long delays**: if either greed or fear is small, $\tau_c$ is large. It is checked by simulation in `test_delayed_snowdrift_hopf` and Figure 5.

**Worked example.** $R = 1$, $S = 0.3$, $T = 1.4$, $P = 0$: $D_g' = 0.4$, $\lvert D_r'\rvert = 0.3$.

1. $x^\ast = 3/7 \approx 0.4286$.
2. $k = (0.4 \times 0.3)/(0.4 + 0.3) = 0.12/0.7 \approx 0.1714$.
3. $\tau_c = \pi/(2 \times 0.1714) \approx 9.16$, and the period at onset is $4\tau_c \approx 36.7$.

![Hopf bifurcation in the delayed Snowdrift game](../figures/fig05_delay_hopf.png)

**Figure 5.** (a) Below the critical delay ($\tau = 0.8\thinspace \tau_c$) the perturbation dies out. Above it ($\tau = 1.2\thinspace \tau_c$) it grows into a sustained oscillation. (b) Late-time oscillation amplitude against $\tau/\tau_c$: zero up to the predicted Hopf point, then a continuous increase, as in a supercritical Hopf bifurcation.

**Two remarks.**

- The pure states $x = 0$ and $x = 1$ are not affected by this kind of delay to first order. Near $x = 0$, $\dot x \approx x(t)\thinspace h(0)$, and the delayed variable enters only at second order. Delay changes the stability of mixed states, not of pure ones.
- In the Stag Hunt class $k \lt 0$, and the interior point is unstable for every delay. Delay does not rescue an unstable mixture.

## 7.6 Delay and mutation together (paper 50)

Mittal et al. (2020) start from the **replicator–mutator equation**

```math
\dot x_i = \sum_{j=1}^{n} x_j f_j Q_{ji} - \bar f\, x_i - \mu\,(n x_i - 1),
```

where $Q_{ji}$ is the probability that an offspring of type $j$ is of type $i$ (multiplicative mutation, error in replication) and $\mu$ is a rate at which adults switch strategy (additive mutation). They insert a pair of delays $(\tau_1, \tau_2)$, one per strategy, either in the state or in the fitness (social or biological delay). For the Stag Hunt, Snowdrift, Prisoner's Dilemma and Harmony classes they derive explicit conditions for a Hopf bifurcation in the plane of the two mutation parameters. Their main messages:

- without delay the two-strategy system is one-dimensional and cannot cycle;
- with delay, stable limit cycles appear in regions of the mutation parameters, and in games where defection is the stable Nash outcome these cycles keep cooperators alive;
- stable cycles appear at relatively low additive mutation. Multiplicative mutation must be weak (replication accuracy close to 1) under social delay, but strong under biological delay;
- the Stag Hunt, Prisoner's Dilemma and Harmony games need nonzero mutation to cycle. The Snowdrift game is not in this list, which agrees with Section 7.5, where it cycles with delay alone. It is also the only class in which biological delay never produces a stable cycle.

The method is the one used above: linearise at the interior rest point, write the characteristic equation $\lambda + a + b\thinspace e^{-\lambda\tau} = 0$ (now with an undelayed term $a$ from mutation), and find where it has roots $\pm i\omega$.

## 7.7 Delays in discrete time

Learning algorithms update in rounds. The discrete analogue of Section 7.3 is

```math
x_{t+1} = x_t - k\, x_{t - d}, \qquad d \in \lbrace 0, 1, 2, \dots \rbrace .
```

Levin & May (1976) showed that the zero solution is stable exactly when

```math
0 < k < 2\cos\!\left(\frac{d\pi}{2d + 1}\right).
```

| $d$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| largest stable $k$ | 2 | 1 | 0.618 | 0.445 | 0.347 | 0.285 |
| $\pi/(2d+1)$ | – | 1.047 | 0.628 | 0.449 | 0.349 | 0.286 |

For large $d$ the bound behaves like $\pi/(2d+1) \approx \pi/(2d)$, which is the continuous-time rule $k\tau \lt \pi/2$ with $\tau = d$. So **an agent that learns from information $d$ rounds old must reduce its step size roughly in proportion to $1/d$** to remain stable. The test `test_levin_may_bound` checks the bound against the roots of $z^{d+1} - z^d + k = 0$ for several $d$.

## 7.8 Delayed Rock–Paper–Scissors (paper 49)

Wesson & Rand (2015) study the three-strategy replicator equation of Chapter 04 with every fitness evaluated at the delayed frequencies $x(t - T)$. Their abstract states that they prove the existence of non-degenerate Hopf bifurcations with $T$ as the bifurcation parameter, and analyse the resulting limit cycles with Lindstedt's method. A companion paper (Wesson, Rand & Rand 2016) treats two-strategy delayed replicator equations, in two versions: one with all fitness terms delayed and one with only the opposite-strategy terms delayed.

## Key takeaways

- A DDE needs a history function; its state is infinite-dimensional, so it can oscillate even in one variable.
- $\dot x = -kx(t-\tau)$ is stable iff $k\tau \lt \pi/2$, with onset period $4\tau$.
- In a delayed Snowdrift game the mixed equilibrium loses stability at $\tau_c = \frac{\pi}{2}\bigl(1/D_g + 1/\lvert D_r\rvert\bigr)$ through a Hopf bifurcation.
- In discrete time, the stable step size shrinks like $1/d$ with the delay $d$.

**Code.** `foundations.dde.solve_dde`, `Game2x2.critical_delay`, `foundations.maps.levin_may_bound`. **Tests.** `test_method_of_steps_first_interval`, `test_linear_dde_threshold_pi_over_two`, `test_delayed_snowdrift_hopf`, `test_critical_delay_closed_form`, `test_levin_may_bound`.
