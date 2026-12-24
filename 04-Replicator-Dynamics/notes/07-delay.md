# 07 · Replicator dynamics with delay

**Goal.** Find the critical delay of any interior equilibrium from its eigenvalues, recover the Snowdrift result of Module 01 as a special case, and apply the formula to Rock–Paper–Scissors.

## 7.1 The model

Players react to payoffs that were earned a time $\tau$ ago:

$$
\dot x_i(t) = x_i(t) \left[ f_i\big(x(t - \tau)\big) - \sum_j x_j(t) \thinspace f_j\big(x(t-\tau)\big) \right] .
$$

The mean is formed with the *present* shares, so the shares keep adding up to 1. Rest points are the same as without delay. Only their stability can change.

## 7.2 Linearisation

Write $x = p + u$ with a small $u$ and an interior rest point $p$. The perturbation enters in three places:

1. in the factor $x_i(t)$ in front, where it multiplies $f_i(p) - \bar f(p) = 0$;
2. in the weights $x_j(t)$ of the mean, where it contributes $-p_i \bar f(p) \sum_j u_j = 0$;
3. in the payoffs, where it appears with the delayed argument.

Only the third survives:

$$
\dot u(t) = J \thinspace u(t - \tau),
$$

with the same Jacobian $J$ as in the equation without delay. All the information sits in the delayed term. This is special to interior rest points.

## 7.3 The critical delay for any number of strategies

Insert $u = v e^{st}$ with an eigenvector $Jv = \lambda v$:

$$
s = \lambda e^{-s\tau} .
$$

For $\tau = 0$ we have $s = \lambda$ with negative real part. Stability is lost when a root reaches the imaginary axis, $s = i\omega$ with $\omega \gt 0$:

$$
i \omega = \lvert \lambda \rvert \thinspace e^{i (\arg \lambda - \omega \tau)} .
$$

*Moduli:* $\omega = \lvert \lambda \rvert$. *Arguments:* $\arg \lambda - \omega \tau = \pi/2$. With $\arg \lambda \in (\pi/2, \pi]$ for the member of each conjugate pair in the upper half plane, the smallest positive solution over all eigenvalues is

$$
\boxed{ \quad \tau_c = \min_{\lambda} \frac{\arg \lambda - \pi/2}{\lvert \lambda \rvert} \quad }
$$

We derived this formula for these notes; it is the standard argument for linear delay equations (Module 01, Chapter 07) applied to complex eigenvalues. It contains three messages.

- A **real** eigenvalue has $\arg \lambda = \pi$ and gives $\tau_c = \pi/(2 \lvert \lambda \rvert)$: strong attraction makes the system sensitive to delay.
- A **complex** eigenvalue has a smaller angle. The closer it lies to the imaginary axis, the smaller $\tau_c$: weakly damped oscillations are the first victims of delay.
- At the critical delay the new oscillation has the frequency $\lvert \lambda \rvert$.

## 7.4 Two strategies: the known result again

At the mixed equilibrium of a Snowdrift game $\lambda = D_g D_r/(D_g - D_r)$, a negative real number (Chapter 04). Hence

$$
\tau_c = \frac{\pi}{2} \cdot \frac{D_g + \lvert D_r \rvert}{D_g \lvert D_r \rvert} = \frac{\pi}{2} \left( \frac{1}{D_g} + \frac{1}{\lvert D_r \rvert} \right),
$$

the formula of Module 01, Section 7.5. With $D_g = 0.9$ and $\lvert D_r \rvert = 0.7$ this is $\tau_c = 3.99$.

## 7.5 Rock–Paper–Scissors

From Chapter 05, $\lambda = -(a-b)/6 \pm i(a+b)/(2\sqrt 3)$ for $a \gt b$. The modulus is

$$
\lvert \lambda \rvert = \sqrt{ \frac{(a-b)^2}{36} + \frac{(a+b)^2}{12} } = \frac{1}{3} \sqrt{a^2 + ab + b^2} ,
$$

and the angle beyond $\pi/2$ has the tangent $\lvert \mathrm{Re} \thinspace \lambda \rvert / \lvert \mathrm{Im} \thinspace \lambda \rvert = (a-b)/(\sqrt 3 (a+b))$. Therefore

$$
\tau_c = \frac{3}{\sqrt{a^2 + ab + b^2}} \thinspace \arctan \frac{a-b}{\sqrt 3 \thinspace (a+b)} .
$$

*Worked example.* For $a = 2$, $b = 1$: $\sqrt{7} = 2.6458$, the fraction is $1/(3\sqrt 3) = 0.19245$, its arctangent is $0.19013$, and $\tau_c = 3 \cdot 0.19013/2.6458 = 0.2156$.

![Delay in Rock–Paper–Scissors](../figures/fig05_delay.png)

**Figure 4.** (a) Critical delay against the size of the win. (b) Late amplitude of the share of Rock against the delay, for win 2 and loss 1; the dashed line is the predicted threshold. (c) Orbits just below and just above it.

Panel (a) shows something that intuition misses. With loss 1, the critical delay first *increases* with the win, reaches its maximum of $0.235$ near $a = 2.77$, and then decreases. A small win gives weak damping, which delay destroys easily. A very large win gives fast dynamics, for which even a short delay is long. The most robust game lies in between.

At $a = b$ the critical delay is zero: closed orbits do not survive any delay.

The comparison with Section 7.4 is instructive. The delay that the mixture of Rock–Paper–Scissors tolerates is more than ten times shorter than that of the Snowdrift example. Cyclic competition is fragile against late information.

## 7.6 Beyond the threshold

- **Direction of the bifurcation.** In our simulations the amplitude grows continuously from zero beyond $\tau_c$, the signature of a supercritical Hopf bifurcation. Wesson & Rand (2015, paper 49) treat this problem analytically; from the abstract, which is all we could consult, they prove that non-degenerate Hopf bifurcations occur and describe the limit cycles with Lindstedt's method.
- **Mutation.** Mittal, Mukhopadhyay & Chakraborty (2020, paper 50) add mutation to a delayed two-strategy model. Mutation strengthens the damping and shifts the threshold; under some conditions the oscillation raises the average level of cooperation above its steady value. Module 01, Section 7.6, works through the linear theory, and Module 11 returns to it with finite populations.
- **What exactly is delayed matters.** Here information about payoffs is old. If instead newborn players enter the population a time $\tau$ after they were conceived, the equation has a different form and the mixed equilibrium can stay stable for every delay (Alboszta & Miękisz 2004, as summarised in paper 50). A model should say which process takes time. The effect of late information on an ESS was first analysed by Yi & Zuwang (1997).

## Key takeaways

- Around an interior rest point the delayed replicator equation linearises to $\dot u = J u(t-\tau)$.
- $\tau_c$ is the smallest value of $(\arg \lambda - \pi/2)/\lvert \lambda \rvert$: both strong attraction and weak damping make a game sensitive to delay.
- For Rock–Paper–Scissors the critical delay has a closed form and a maximum at an intermediate win.

**Code.** `replicator.delay`. **Tests.** `test_replicator_special.py` (special case of two strategies, closed form, simulation below and above the threshold).
