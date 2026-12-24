# 06 · From finite populations back to the replicator equation

**Goal.** Derive the deterministic equations as the limit $N \to \infty$ of the stochastic process, find the first correction, and know when each level of description may be used.

## 6.1 Expansion in one over N

Let $x = i/N$ and measure time in units of $N$ steps. In one step $x$ changes by $+1/N$ with probability $T^+(x)$ and by $-1/N$ with probability $T^-(x)$. Over a short time $dt$, which contains $N \thinspace dt$ steps, the mean and the variance of the change are

$$
\mathrm{E}[dx] = \left( T^+ - T^- \right) dt , \qquad \mathrm{Var}[dx] = \frac{T^+ + T^-}{N} \thinspace dt .
$$

Together they define a stochastic differential equation, the **Langevin equation** of the process (Traulsen, Claussen & Hauert 2005):

$$
dx = \underbrace{\left( T^+ - T^- \right)}_{\text{selection}} dt + \underbrace{\sqrt{ \frac{T^+ + T^-}{N} }}_{\text{chance}} dW .
$$

The random term is of order $N^{-1/2}$. For $N \to \infty$ it disappears, and a deterministic equation remains.

**Fermi process.** $T^\pm = x(1-x)/(1 + e^{\mp \beta h})$, so

$$
dx = x(1-x) \tanh \left( \frac{\beta h(x)}{2} \right) dt + \sqrt{ \frac{x(1-x)}{N} } \thinspace dW .
$$

The first term is the mean dynamic of Module 05. The noise does not depend on the game at all.

**Moran process** with fitness $1 - w + w\pi$. Here

$$
T^+ - T^- = x(1-x) \frac{f_A - f_B}{\bar f} ,
$$

the replicator equation divided by the mean fitness: Maynard Smith's *adjusted* version (Module 04, Section 6.5). For weak selection both agree up to a constant factor. The microscopic model decides which macroscopic equation is the right one.

![Finite populations and the diffusion approximation](../figures/fig05_diffusion.png)

**Figure 5.** (a, b) Six simulated Chicken populations each for $N = 50$ and $N = 2000$, with the mean dynamic. (c) Probability that a Stag Hunt population ends in cooperation, against the initial share: exact values (lines) and diffusion formula (circles).

## 6.2 Fixation in the diffusion approximation

For a process with drift $\mu(x)$ and variance $\sigma^2(x)$ per unit time the fixation probability solves $\mu \varphi' + \frac{1}{2} \sigma^2 \varphi'' = 0$ with $\varphi(0) = 0$ and $\varphi(1) = 1$. The solution is Kimura's (1962) formula

$$
\varphi(x_0) = \frac{\int_0^{x_0} G(y) \thinspace dy}{\int_0^1 G(y) \thinspace dy}, \qquad G(y) = \exp \left( - \int_0^y \frac{2 \mu(z)}{\sigma^2(z)} \thinspace dz \right) .
$$

For the Fermi process $2\mu/\sigma^2 = 2N \tanh(\beta h/2)$. Compare the exact result of Chapter 04, where the exponent is $-\beta \sum_j \Delta_j \approx -N \int \beta h \thinspace dz$. The two exponents are

$$
\text{exact: } \beta h \qquad \text{diffusion: } 2 \tanh \left( \frac{\beta h}{2} \right) .
$$

They agree for weak selection and differ for strong selection, where the approximation *underestimates* the power of selection. In Figure 5(c) the circles lie on the lines for $\beta = 0.1$ and depart from them for $\beta = 5$. The reason is general: the diffusion approximation keeps two moments of each step, and rare fluctuations against strong selection depend on all of them.

## 6.3 Which description when?

| Description | Use it for | Do not use it for |
|---|---|---|
| Markov chain, exact | up to a few hundred players, two or three strategies | many strategies or networks |
| Individual-based simulation | everything, with error bars | rare events, very long times |
| Rare-mutation chain | many strategies, slow mutation | pairs with stable coexistence |
| Langevin equation | large $N$, fluctuations around attractors | extinction under strong selection |
| Replicator or mean dynamic | large $N$, times much shorter than $e^{SN}$ | fixation, drift, cycles near the boundary |

## 6.4 What becomes of the old concepts?

| Infinite population | Finite population |
|---|---|
| strict Nash equilibrium | opposes invasion; opposes replacement only if also favoured by the one-third law (weak selection) or if $N$ is large |
| ESS | $\mathrm{ESS}_N$ with two conditions |
| stable mixture | metastable state with lifetime $e^{SN}$ |
| basin of attraction in a coordination game | probability of fixation from the initial state |
| closed orbits of Rock–Paper–Scissors | random walk between orbits, ends with one strategy after a time of order $N$ |
| rest point with equal payoffs | neutral drift, fixation after about $N$ generations |

The last two lines show where the deterministic picture is least reliable: wherever selection is absent in some direction, chance takes over.

## 6.5 Where this appears in the literature

- Du et al. (2014, paper 39) treat **aspiration dynamics** as a birth–death chain with the methods of this module. Its stationary distribution exists without mutation, because dissatisfied players switch spontaneously.
- Allen et al. (2017, paper 18) extend weak-selection fixation probabilities to **any graph** by following ancestries backwards in time (Module 01, Section 9.8; Module 08).
- Jusup et al. (2022, paper 6) place evolutionary games among the models of social physics in which macroscopic order emerges from noisy microscopic rules; the passage from Markov chains to Langevin and Fokker–Planck equations is common to all of them.

## Key takeaways

- $N \to \infty$ turns the Fermi process into the tanh dynamic and the Moran process into the adjusted replicator equation; the first correction is noise of order $N^{-1/2}$.
- The diffusion approximation of fixation is accurate for weak selection and too pessimistic about the power of strong selection.
- Match the description to the question: deterministic equations for typical behaviour, Markov chains for rare events.

**Code.** `finite.diffusion`. **Tests.** `test_mutation_and_diffusion.py` (diffusion formula, Langevin simulation).
