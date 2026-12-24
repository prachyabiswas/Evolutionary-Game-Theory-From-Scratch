# 04 · Study B: Old News in Small Populations

**Goal.** Find out what happens to the coexistence of two strategies when a finite population reacts to outdated information. We derive the size of the fluctuations, the shape of the oscillations beyond the critical delay, and measure how long both strategies survive.

## 4.1 The question and what is known

In a Snowdrift game cooperators and defectors coexist: whatever becomes rare becomes profitable. This only works if players *notice* what is rare. If they react to the composition of last week, they overshoot.

- In an infinite population a long delay turns the stable mixture into an oscillation. Yi & Zuwang (1997) showed this for the replicator equation; Module 04, Chapter 07, derives the critical delay. Wesson & Rand (2015, paper 49; abstract only) and Mittal et al. (2020, paper 50) study delay with more strategies and with mutation (Module 10, Section 1.6).
- In a finite population without mutation one strategy is lost sooner or later. Without delay the waiting time in a coexistence game grows exponentially with $N$ (Antal & Scheuring 2006; Module 06, Chapter 03).
- Mohamadichamgavi & Broom (2024) combine both: they compute how a delay changes the fate of a *single mutant* in a Moran process. In the Snowdrift game a longer delay first shortens and then lengthens the time to fixation. Their exact calculations are for very small populations, and they do not treat oscillations.

Our question starts from the other end. **Both strategies are present in equal shares. How strongly do their shares fluctuate, and how long do both survive, if the information is $\tau$ sweeps old?**

## 4.2 The model

$N$ players play a Snowdrift game in a mixed population. In every update a random player X and a random other player Y are chosen, and X copies Y with the Fermi probability $1/(1+e^{-\beta(\pi_Y-\pi_X)})$. The payoffs are expected values for the composition of the population $\tau$ sweeps ago; one sweep is $N$ updates. With probability $\mu$ the player picks a strategy at random instead. The full sheet is in Section 1.2. All examples use

$$
R=2,\quad S=1,\quad T=3,\quad P=0,\qquad x^\ast=\tfrac12,\qquad \beta=1 .
$$

**Mean dynamics.** Let $x$ be the share of cooperators and $x_\tau=x(t-\tau)$ the share that the players see. The advantage of cooperators is $g(x_\tau)=(R-T)x_\tau+(S-P)(1-x_\tau)$. X and Y have different strategies with probability $2x(1-x)$, and the difference of the two Fermi probabilities is a hyperbolic tangent. For large $N$, with time in sweeps,

$$
\dot x = (1-\mu)\thinspace x(1-x)\tanh\frac{\beta g(x_\tau)}{2}+\mu\left(\tfrac12-x\right).
$$

**Close to equilibrium.** Put $x=x^\ast+\xi$ and keep linear terms. With $g(x^\ast)=0$ and $g'=R-S-T+P\lt0$ this gives

$$
\dot\xi=-a\thinspace\xi(t-\tau)-b\thinspace\xi(t),
\qquad
a=(1-\mu)\thinspace x^\ast(1-x^\ast)\frac{\beta\lvert g'\rvert}{2},
\qquad b=\mu .
$$

The first term is delayed *feedback* from the game, the second immediate *damping* by exploration. (For $\mu\gt0$ we use $x^\ast=\frac12$, where exploration does not shift the equilibrium.) The state loses stability when $\xi=e^{i\omega t}$ is a solution: $i\omega=-ae^{-i\omega\tau}-b$. The real and the imaginary part give $a\cos\omega\tau=-b$ and $\omega=a\sin\omega\tau$, hence $\omega=\sqrt{a^2-b^2}$ and

$$
\tau_c=\frac{\arccos(-b/a)}{\sqrt{a^2-b^2}},
\qquad
\tau_c=\frac{\pi}{2a}\quad\text{for }\mu=0 .
$$

For our game $a=\frac14$ and $\tau_c=2\pi\approx6.28$ sweeps. Exploration postpones the oscillation: $\tau_c=7.68$ for $\mu=0.05$ and $10.1$ for $\mu=0.1$. If $b\ge a$, here for $\mu\ge0.2$, no delay can destabilise the mixture.

## 4.3 How strong are the fluctuations?

**The noise.** In one update the number of cooperators changes by $+1$ or $-1$, or not at all. At $x^\ast$ the two directions are equally likely, each with probability $\frac12\left[(1-\mu)x^\ast(1-x^\ast)+\frac\mu2\right]$. One sweep consists of $N$ such steps of size $1/N$, so the variance added per sweep is

$$
\sigma^2=\frac{1}{N}\left[(1-\mu)\thinspace x^\ast(1-x^\ast)+\frac\mu2\right] .
$$

For large $N$ the deviation follows the stochastic delay equation

$$
d\xi=\left[-a\thinspace\xi(t-\tau)-b\thinspace\xi(t)\right]dt+\sigma\thinspace dW .
$$

**The variance.** Küchler & Mensch (1992) solved this type of equation, and their result has been used in biology (Frank & Beek 2001) and for networks of agents that coordinate with delay (Hunt, Szymanski & Korniss 2012). The derivation is short enough to give in full. Let $K(s)=\langle\xi(t)\xi(t+s)\rangle$ be the stationary covariance.

*Step 1.* Multiply the equation at time $t+s$ by $\xi(t)$ and average. For $s\gt0$ the new noise is independent of $\xi(t)$, so $K'(s)=-bK(s)-aK(s-\tau)$. For $0\lt s\lt\tau$ we use the symmetry $K(s-\tau)=K(\tau-s)$:

$$
K'(s)=-b\thinspace K(s)-a\thinspace K(\tau-s).
$$

*Step 2.* Differentiate, and use the same equation at the time $\tau-s$:

$$
\begin{aligned}
K''(s)&=-bK'(s)+aK'(\tau-s)\\
&=-b\left[-bK(s)-aK(\tau-s)\right]+a\left[-bK(\tau-s)-aK(s)\right]\\
&=-(a^2-b^2)\thinspace K(s) .
\end{aligned}
$$

The delay has disappeared. With $\omega=\sqrt{a^2-b^2}$ the solution is $K(s)=V\cos\omega s+C\sin\omega s$, where $V=K(0)$ is the variance.

*Step 3.* Two conditions fix the constants. In the stationary state the mean of $\xi^2$ does not change. Itô's rule gives $0=2\langle\xi\dot\xi\rangle+\sigma^2$ with $\langle\xi\dot\xi\rangle=-bK(0)-aK(\tau)$. By Step 1 the right side is $K'(0)$, so $K'(0)=-\frac{\sigma^2}{2}$ and $C=-\frac{\sigma^2}{2\omega}$. Inserting $K(\tau)$ into $-bV-aK(\tau)=-\frac{\sigma^2}{2}$ yields

$$
V=\frac{\sigma^2}{2}\cdot\frac{1+\frac a\omega\sin\omega\tau}{b+a\cos\omega\tau} .
$$

For $\mu=0$ this is

$$
V=\frac{1}{N\beta\lvert g'\rvert}\cdot\frac{1+\sin a\tau}{\cos a\tau} .
$$

*Reading the formula.* The first factor is the variance without delay: $\frac{1}{2N}$ in our game. The second factor starts at 1, grows with $\tau$, and diverges at $a\tau=\frac\pi2$, exactly at the critical delay. **Old news amplifies noise long before it causes a cycle.**

![Delay in finite populations](../figures/fig04_delay.png)

**Figure 4.** Snowdrift game with delayed information ($\beta=1$, critical delay $\tau_c=2\pi$). (a) Three runs with 400 players. (b) Variance of the share of cooperators multiplied by $N$: theory (lines) and simulation (symbols), without and with exploration. The dashed line marks $\tau_c$ for $\mu=0$. (c) Standard deviation of the share below and above the critical delay. Thin lines: the formula of this section for the two population sizes. Black: the cycle of an infinite population from Section 4.4. (d) Mean time until one strategy is lost, started from equal shares; without delay the values are exact, otherwise means of 400 to 4000 runs.

**Test.** The table shows $N$ times the variance.

| $\tau$ | 0 | 2 | 4 | 5 | 5.5 |
|---|---|---|---|---|---|
| formula, $\mu=0$ | 0.500 | 0.843 | 1.704 | 3.090 | 5.091 |
| simulation, $N=400$ | 0.506 | 0.857 | 1.696 | 2.859 | 4.171 |
| simulation, $N=100$ | 0.530 | 0.885 | 1.663 | 2.498 | 3.220 |
| formula, $\mu=0.05$ | 0.457 | 0.729 | 1.242 | 1.759 | 2.187 |
| simulation, $N=400$ | 0.463 | 0.738 | 1.253 | 1.732 | 2.143 |

With 400 players the formula is accurate to 2% up to $\tau=4$. Close to $\tau_c$ the predicted fluctuations are no longer small, the curvature of the dynamics limits them, and the smaller population deviates first.

The formula does not need equal shares. For $R=3$, $S=1$, $T=5$, $P=0$ the equilibrium is $x^\ast=\frac13$ with $a=\frac13$. At half the critical delay the formula gives $NV=0.805$; simulations give $0.813$ for 400 and $0.799$ for 1600 players.

## 4.4 Beyond the critical delay: the exact cycle

For $\tau\gt\tau_c$ and $\mu=0$ an infinite population oscillates. In our symmetric game the cycle can be found without solving a delay equation.

Let $y=\ln\frac{x}{1-x}$. Then $\dot y=\dot x/(x(1-x))=\tanh\frac{\beta g(x_\tau)}2$. Since $g=\lvert g'\rvert(\frac12-x)$ and $x-\frac12=\frac12\tanh\frac y2$,

$$
\dot y(t)=-f(y(t-\tau)),
\qquad
f(y)=\tanh\left(\frac{\beta\lvert g'\rvert}{4}\tanh\frac y2\right).
$$

The function $f$ is odd. For such equations Kaplan & Yorke (1974) found a trick. Look for a solution with $y(t-2\tau)=-y(t)$, and set $u(t)=y(t)$, $v(t)=y(t-\tau)$. Then

$$
\dot u=-f(v),
\qquad
\dot v=-f(y(t-2\tau))=f(u) .
$$

This is an ordinary system in the plane with a conserved quantity, $F(u)+F(v)$ with $F'=f$. All its orbits are closed, and by symmetry a quarter turn leads from $(u,v)$ to $(-v,u)$. An orbit of the plane solves the delay equation if a quarter turn takes exactly the time $\tau$. So:

- the period of the oscillation is **four times the delay**;
- its size follows from one equation, "quarter turn $=\tau$", which `delay.cycle` solves by bisection.

Small orbits turn with frequency $f'(0)=a$. A quarter turn then takes $\frac{\pi}{2a}=\tau_c$, so the cycle grows continuously out of the equilibrium.

| $\tau/\tau_c$ | 1.05 | 1.1 | 1.25 | 1.5 | 2 |
|---|---|---|---|---|---|
| smallest share of cooperators | 0.308 | 0.239 | 0.130 | 0.055 | 0.012 |
| the same, delay equation integrated numerically | 0.307 | 0.239 | 0.130 | 0.055 | 0.012 |

Figure 4c joins the two halves of the theory. Below $\tau_c$ the standard deviation is that of amplified noise and falls like $1/\sqrt N$; above, it is that of the cycle and does not depend on $N$. The simulations follow both curves and round off the corner between them.

## 4.5 How long do both strategies survive?

Without exploration every fluctuation or cycle is a chance to lose a strategy. Mean lifetimes in sweeps, starting from equal shares:

| $N$ | $\tau=0$ | $0.25\tau_c$ | $0.5\tau_c$ | $0.75\tau_c$ | $\tau_c$ | $1.5\tau_c$ |
|---|---|---|---|---|---|---|
| 20 | 277 | 118 | 61 | 38 | 29 | 25 |
| 40 | 26,066 | 4,312 | 869 | 234 | 97 | 48 |
| 80 | $3.8\cdot10^{8}$ | – | 259,000 | 9,320 | 758 | 91 |
| 160 | $1.3\cdot10^{17}$ | – | – | – | 57,800 | 199 |
| growth rate of $\ln T$ per player | 0.242 | 0.187 | 0.139 | 0.094 | 0.054 | 0.014 |

(Dashes: too long to simulate. Statistical errors: 1 to 2% below 3000 sweeps, about 5% above. Growth rates: straight-line fits for $N\ge20$.)

*Two traps on the way.* The case without delay has an exact solution and is therefore the natural test for the simulation. Our first version failed it by 13% for 20 players: the exact formula left out meetings with oneself, the simulation included them. The second trap is numerical. A general linear solver loses all digits when the times exceed about $10^{15}$; the recursion in `delay.exact_lifetime` adds and multiplies positive numbers only and stays accurate.

**A rough explanation.** If the shares were normally distributed with variance $V$, the probability of a deviation of $\frac12$, the loss of a strategy, would be proportional to $e^{-1/(8V)}$. This suggests a lifetime that grows like $e^{cN}$ with

$$
c=\frac{1}{8NV}=\frac{\beta\lvert g'\rvert}{8}\cdot\frac{\cos a\tau}{1+\sin a\tau} .
$$

| $\tau/\tau_c$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|
| estimate $c$ | 0.250 | 0.167 | 0.104 | 0.050 | 0 |
| fitted growth rate | 0.242 | 0.187 | 0.139 | 0.094 | 0.054 |

The estimate is good without delay and gives the correct trend. It fails near $\tau_c$: large excursions are limited by the curvature of the dynamics, which the linear theory does not contain. At $\tau=\tau_c$ the lifetime still grows exponentially, with a rate more than four times smaller than without delay.

Beyond $\tau_c$ the population visits the danger zone in every period. At $1.5\tau_c$ the cycle leaves only 5.5% cooperators or defectors at its turning points, two players out of 40. The lifetime of 160 players is 199 sweeps, about five periods, against $10^{17}$ sweeps with fresh information.

## 4.6 What we may conclude

- **A stable equilibrium of an infinite population can be a short episode in a finite one if information is old.** The critical delay is not the point where trouble begins. At half of $\tau_c$, where the theory of infinite populations reports perfect stability, 40 players lose coexistence 30 times faster than without delay.
- **Growing fluctuations are a warning signal.** They announce the oscillation, and they can be measured without knowing the delay or the payoffs.
- **Exploration protects twice.** It postpones the oscillation, and it brings lost strategies back.

**Known and new.** The variance formula and the trick for the cycle are taken from the mathematical literature. Their application to pairwise comparison with exploration, the comparison with finite populations and the measurements of lifetimes are our own work. We searched for studies of coexistence times under delay and found the article of Mohamadichamgavi & Broom, which asks a different question. A proper literature review has to come before any claim of novelty.

**Limits of this study.** One game with equal equilibrium shares; the same delay for everybody; payoffs without sampling noise; mixed populations only.

**Next steps:** (1) equilibria away from one half, where the linear theory still holds and the cycle must be computed numerically; (2) delays that differ between players; (3) a lattice, where only neighbours are observed late; (4) a better theory of the lifetime, by methods for rare large deviations (Doering, Sargsyan & Sander 2005; Ovaskainen & Meerson 2010); (5) a comparison with data on fluctuating shares.

## Key takeaways

- Delay multiplies the variance of the shares by $(1+\sin a\tau)/\cos a\tau$. The factor diverges at the critical delay.
- Beyond the critical delay the symmetric game oscillates with a period of four delays. The cycle follows from a planar system with a conserved quantity.
- The lifetime of coexistence grows exponentially with $N$, but with a rate that falls from $0.24$ without delay to $0.054$ at the critical delay.
- A state that is stable in an infinite population can be short-lived in a small one.

**Code.** `delay.feedback`, `delay.critical_delay`, `delay.noise_gain`, `delay.predicted_variance`, `delay.cycle`, `delay.population`, `delay.lifetimes` in `src/projects/`. **Tests.** The critical delay, the limits of the variance formula, the formula against simulation, the cycle inserted into the delay equation, and the order of the lifetimes.
