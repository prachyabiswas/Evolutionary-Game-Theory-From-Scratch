# 04 · Pairwise comparison and the intensity of selection

**Goal.** Solve the finite-population version of the Fermi rule in closed form, and learn what "weak" and "strong" selection mean in numbers.

## 4.1 The process

In each step a random focal player and a random model player are drawn. The focal player copies the model with the Fermi probability (Module 05). With $i$ players of type $A$

$$
T_i^{\pm} = \frac{i (N-i)}{N(N-1)} \cdot \frac{1}{1 + e^{\mp \beta \Delta_i}} .
$$

The first factor is the probability that one $A$ and one $B$ are drawn in the right order. Because $\frac{1 + e^{-z}}{1 + e^{z}} = e^{-z}$, the ratio of the two rates is remarkably simple:

$$
\gamma_i = \frac{T_i^-}{T_i^+} = e^{-\beta \Delta_i} .
$$

This is the same ratio as in the Moran process with exponential fitness. **The two processes have identical fixation probabilities at every intensity of selection.** They differ in their speed: in the Fermi process half of the mixed encounters change nothing even without selection, and the neutral conditional time is $2(N-1)^2$ steps instead of $N(N-1)$.

## 4.2 The fixation probability in closed form

The payoff advantage is linear in $i$, $\Delta_i = u i + v$ with

$$
u = \frac{a - b - c + d}{N-1}, \qquad v = \frac{-a + bN - dN + d}{N-1} .
$$

So $\prod_{j=1}^{k} \gamma_j = \exp \left[ -\beta \left( u \frac{k(k+1)}{2} + v k \right) \right]$, and

$$
\rho_A = \left[ \sum_{k=0}^{N-1} e^{-\beta \left( u k(k+1)/2 + vk \right)} \right]^{-1} .
$$

For large $N$ the sum of these Gaussian terms can be replaced by error functions (Traulsen, Nowak & Pacheco 2006).

*Worked example: the donation game.* Cooperators pay $c$ to give $b$. In a population of $N$ the advantage of a cooperator is

$$
\Delta_i = \frac{(b-c)(i-1) - c(N-i) - b i}{N-1} = -\left( c + \frac{b}{N-1} \right) = -\kappa ,
$$

the same in every state. The sum is geometric:

$$
\rho_C = \frac{e^{\beta \kappa} - 1}{e^{\beta \kappa N} - 1}, \qquad \rho_D = \frac{1 - e^{-\beta \kappa}}{1 - e^{-\beta \kappa N}} .
$$

In the infinite population the benefit $b$ had disappeared from the equation (Module 04, Section 4.3). In a finite population it reappears **with the wrong sign**: a benefit given to one of the $N-1$ others improves the average competitor. The effect vanishes like $1/N$, and it is the reason why well-mixed populations are the worst place for cooperation.

## 4.3 What counts as weak

The product $\beta \Delta$ measures how strongly one comparison is influenced by payoffs. For *fixation* the relevant quantity is the accumulated influence over the whole path, of the order

$$
N \beta \lvert \Delta \rvert .
$$

- $N \beta \lvert \Delta \rvert \ll 1$: weak selection; the linear formulas of Chapter 02 apply; $\rho \approx 1/N$.
- $\beta \lvert \Delta \rvert \ll 1 \lesssim N \beta \lvert \Delta \rvert$: selection is weak in each comparison and strong in its result.
- $\beta \lvert \Delta \rvert \gtrsim 1$: strong selection; almost every comparison is decided by payoffs.

*Example.* $\beta = 0.1$ and payoff differences near $0.3$. In a population of 10 selection is weak ($0.3$), in a population of 1000 it is strong ($30$). A statement such as "for weak selection" without the population size is incomplete.

Wu et al. (2010) show that the first-order effect of selection has a universal form: all imitation processes with a smooth copying probability $g(\beta \Delta)$, $g'(0) \ne 0$, agree after a rescaling of $\beta$. The second order already depends on the details of $g$. This universality is the reason for the popularity of weak selection, and its limit is the reason for caution.

## 4.4 Between the limits

Figure 1(c) in Chapter 01 shows the fixation probability of one cooperator as a function of $\beta$ for $N = 50$. In the Prisoner's Dilemma and the Stag Hunt it falls, in Harmony it rises. In Chicken it first *rises* above the neutral level and then *falls* to zero: weak selection helps the rare cooperator, strong selection keeps the population near the mixture, from which all-C is hard to reach. Gokhale & Traulsen (2014, paper 31) quote the general theorem that the fixation probability in two-player games has at most one maximum or minimum as a function of the intensity of selection.

## 4.5 Checklist for the intensity of selection

1. Report $\beta$ (or $K = 1/\beta$), $N$ and the size of payoff differences.
2. Compute $N \beta \lvert \Delta \rvert$ and say in which regime you are.
3. If a result is derived for $\beta \to 0$, test it at one finite value.
4. Compare models at equal $\beta$ only if their fitness functions have the same slope; the Moran process with $f = e^{\beta \pi}$ and the Fermi rule with the same $\beta$ have equal fixation probabilities but different time scales.

## Key takeaways

- For the Fermi process $\gamma_i = e^{-\beta \Delta_i}$ exactly, which makes fixation probabilities explicit.
- In the donation game a small population punishes the giver twice: she pays $c$ and helps her competitors.
- The strength of selection for fixation is $N \beta \lvert \Delta \rvert$, not $\beta$.

**Code.** `finite.chains.fermi_process`, `finite.fixation.fixation_pair`. **Tests.** `test_fixation.py` (equality with the Moran process, neutral times).
