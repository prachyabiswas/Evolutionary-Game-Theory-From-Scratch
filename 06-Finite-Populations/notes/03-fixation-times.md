# 03 · How long does it take?

**Goal.** Compute the time until one strategy takes over, see how it scales with the population size in the four game classes, and decide when a mixed equilibrium is a meaningful prediction.

## 3.1 Mean times of a birth–death chain

Let $t_i$ be the mean number of steps until absorption from state $i$. One step costs one unit of time:

$$
t_i = 1 + T_i^+ t_{i+1} + T_i^- t_{i-1} + (1 - T_i^+ - T_i^-) t_i , \qquad t_0 = t_N = 0 .
$$

The method of Chapter 01 works again. With $z_i = t_i - t_{i-1}$ one finds $z_{i+1} = \gamma_i z_i - 1/T_i^+$, and summation gives the **unconditional** time from one mutant

$$
t_1 = \rho_A \sum_{k=1}^{N-1} \sum_{l=1}^{k} \frac{1}{T_l^+} \prod_{m=l+1}^{k} \gamma_m .
$$

Most mutants are lost quickly, so this average hides the interesting cases. The time **conditional on fixation** follows from the same equation for $\varphi_i t_i^A$ (Antal & Scheuring 2006; quoted by Gokhale & Traulsen 2014, paper 31):

$$
t_1^A = \sum_{k=1}^{N-1} \sum_{l=1}^{k} \frac{\varphi_l}{T_l^+} \prod_{m=l+1}^{k} \gamma_m .
$$

`absorption_times` evaluates both double sums with a single loop: the inner sum $S_k$ obeys $S_k = \gamma_k S_{k-1} + w_k/T_k^+$.

*Neutral case.* For the Moran process $T_l^+ = l(N-l)/N^2$ and $\varphi_l = l/N$, so every term of the inner sum is $N/(N-l)$ and

$$
t_1^A = \sum_{l=1}^{N-1} (N - l) \frac{N}{N - l} = N (N-1) .
$$

A neutral mutant that takes over needs about $N$ generations of $N$ steps each.

## 3.2 Four games, four scalings

![Fixation times](../figures/fig02_times.png)

**Figure 2.** Fermi process with $\beta = 1$. (a) Mean time to fixation, given that the mutant takes over, in units of $N$ steps. (b) Two runs of a Chicken game with stable mixture $0.4$: the small population loses the cooperators early, the large one keeps them during the whole run. (c) Lifetime of the coexistence for three Chicken games: exact values (circles) and the predicted slope (lines).

| Situation | Time in generations ($N$ steps) | Reason |
|---|---|---|
| neutral | $\sim N$ | random walk over the distance $N$ |
| dominance (defector among cooperators) | $\sim \ln N$ | exponential growth from one copy, exponential decay to zero |
| bistability, given success | $\sim \ln N$ | successful mutants cross the barrier fast or not at all |
| stable coexistence | $\sim e^{SN}$ | escape from an attractor |

The third line surprises many readers. A cooperator in a Stag Hunt fights uphill, so one expects a long struggle. But the *successful* histories are the lucky ones that ran straight through; the unsuccessful ones, which are almost all, are not counted. In our example the conditional time at $N = 100$ is $51$ generations for a cooperator in the Stag Hunt and $49$ for a defector in the Prisoner's Dilemma.

## 3.3 The lifetime of coexistence

In a Chicken game the population fluctuates around $x^\ast$ until a rare large fluctuation carries it to the boundary. The stationary weight of a state in the quasi-stationary phase is $\prod_j \gamma_j^{-1}$, which for large $N$ is $\exp(N \beta \int h \thinspace dx)$. The probability of finding the population at the boundary, and with it the rate of escape, is smaller than at $x^\ast$ by the factor $e^{-N S}$ with

$$
S_0 = \beta \int_0^{x^\ast} h(x) \thinspace dx \quad \text{(loss of } C), \qquad S_1 = -\beta \int_{x^\ast}^1 h(x) \thinspace dx \quad \text{(loss of } D) .
$$

With $h(x) = \lvert D_r \rvert (1-x) - D_g x$ both integrals are areas of triangles:

$$
S_0 = \frac{\beta}{2} \cdot \frac{D_r^2}{D_g + \lvert D_r \rvert}, \qquad S_1 = \frac{\beta}{2} \cdot \frac{D_g^2}{D_g + \lvert D_r \rvert} .
$$

The smaller exponent wins: **cooperators are lost first if $\lvert D_r \rvert \lt D_g$**, that is if $x^\ast \lt \frac{1}{2}$. The lifetime grows like $e^{N \min(S_0, S_1)}$ (we derived the exponents for these notes; Antal & Scheuring 2006 derive the scaling laws of all four classes).

*Worked example.* $D_g = 0.6$, $D_r = -0.4$, $\beta = 1$: $S_0 = 0.08$ and $S_1 = 0.18$. Between $N = 260$ and $N = 320$ the exact lifetimes grow with the exponent $0.0817$. Each additional 100 players multiply the lifetime by $e^{8} \approx 3000$.

**When is the mixed equilibrium a sensible prediction?** When $N \min(S_0, S_1)$ is clearly larger than 1. For $\beta = 1$ and the example above $N = 30$ gives $2.4$, and in Figure 2(b) such a population loses its cooperators after 31 generations; $N = 300$ gives $24$, and coexistence lasts far longer than any experiment. Weak selection reduces the exponent: with $\beta = 0.01$ even $N = 1000$ gives only $0.8$.

## 3.4 Consequences for simulations

- **Run length.** Starting from a mixture, a run must be long compared with $\ln N$ generations to see dominance, and can never be long enough to see the end of a coexistence in a large population. Reports of "stationary" cooperation levels are statements about the metastable state.
- **Small lattices** lose strategies by chance. In spatial models with cyclic dominance a system that is too small ends with a single strategy, although all of them coexist in a large one. Szolnoki et al. (2014, paper 3) stress this point for spatial Rock–Paper–Scissors, and Perc et al. (2017, paper 5) for public goods games with several strategies.
- **Generations, not steps.** Always state time in units of $N$ elementary steps, usually called a Monte Carlo step.

## Key takeaways

- Fixation times are exact double sums; the neutral conditional time of the Moran process is $N(N-1)$ steps.
- Dominance and successful barrier crossings take $\ln N$ generations, drift takes $N$, coexistence lasts $e^{SN}$.
- The exponent $S$ is the area under the payoff difference between the mixture and the nearer boundary, times $\beta$.

**Code.** `finite.fixation.absorption_times`, `finite.diffusion.lifetime_exponents`. **Tests.** `test_fixation.py` (times against the full chain), `test_mutation_and_diffusion.py` (exponential growth of the lifetime).
