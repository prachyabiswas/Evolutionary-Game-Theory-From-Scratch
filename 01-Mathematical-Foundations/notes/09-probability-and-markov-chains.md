# 09 · Probability and Markov Chains

**Goal.** Model finite populations and repeated games as Markov chains, and derive the formulas used most often: stationary distributions, fixation probabilities, the Fermi and aspiration rules, and the payoffs of memory-one strategies.

## 9.1 Expected payoffs are expectations

If a player uses mixed strategy $x$ and the opponent independently uses $y$, the pure-strategy pair $(i,j)$ occurs with probability $x_iy_j$. The expected payoff is

```math
u(x, y) = \sum_{i,j} x_i\, a_{ij}\, y_j = x^\top A y .
```

In a $d$-player game with two strategies, a focal player meets $d-1$ co-players drawn from a large population with cooperator fraction $x$. The number $k$ of cooperating co-players is binomial, so

```math
\pi_C(x) = \sum_{k=0}^{d-1}\binom{d-1}{k}x^k(1-x)^{d-1-k}\,a_k, \qquad \pi_D(x) = \sum_{k=0}^{d-1}\binom{d-1}{k}x^k(1-x)^{d-1-k}\,b_k ,
```

where $a_k$ and $b_k$ are the payoffs of a cooperator and a defector facing $k$ cooperators. This is the payoff structure used by Du et al. (2014, paper 39) and in the multi-player literature (Module 09).

## 9.2 Markov chains in one page

A Markov chain on states $\lbrace 1, \dots, m\rbrace$ moves from $i$ to $j$ with probability $P_{ij}$. Each row of $P$ sums to one. A distribution over states, written as a row vector $\pi_t$, evolves as $\pi_{t+1} = \pi_t P$.

- A **stationary distribution** solves $\pi = \pi P$, $\sum_i \pi_i = 1$. It is a left eigenvector of $P$ for eigenvalue 1.
- If the chain is **irreducible** (every state can reach every other) and **aperiodic** on a finite state space, the stationary distribution is unique and $\pi_t \to \pi$ from any start. Time averages along one long run also converge to $\pi$ (ergodicity).
- An **absorbing state** has $P_{ii} = 1$. Chains with absorbing states (for example "all C" and "all D" without mutation) end in one of them. The interesting quantity is then the probability of each ending.

**Worked example.** Two states with

```math
P = \begin{pmatrix}1-a & a\\ b & 1-b\end{pmatrix}.
```

Solve $\pi_1 a = \pi_2 b$ with $\pi_1 + \pi_2 = 1$: $\pi = \bigl(\frac{b}{a+b}, \frac{a}{a+b}\bigr)$. The chain spends more time in the state that is harder to leave.

## 9.3 Birth–death chains

In a population of $N$ individuals with $i$ cooperators, most update rules change $i$ by at most one per step:

```math
P(i \to i+1) = T_i^+, \qquad P(i \to i-1) = T_i^-, \qquad P(i \to i) = 1 - T_i^+ - T_i^- .
```

**Fixation probability (absorbing case).** Without mutation, $T_0^\pm = T_N^\pm = 0$. Let $\phi_i$ be the probability of reaching $N$ from $i$, so $\phi_0 = 0$ and $\phi_N = 1$.

1. Condition on the first step: $\phi_i = T_i^-\phi_{i-1} + T_i^+\phi_{i+1} + (1 - T_i^+ - T_i^-)\phi_i$.
2. Rearrange: $T_i^+(\phi_{i+1} - \phi_i) = T_i^-(\phi_i - \phi_{i-1})$. With $y_i = \phi_i - \phi_{i-1}$ and $\gamma_i = T_i^-/T_i^+$, this reads $y_{i+1} = \gamma_i\, y_i$.
3. So $y_{k+1} = y_1\prod_{j=1}^{k}\gamma_j$ and $1 = \phi_N = \sum_{k=1}^{N} y_k = y_1\bigl(1 + \sum_{k=1}^{N-1}\prod_{j=1}^k\gamma_j\bigr)$.
4. The probability that a single cooperator takes over is $\rho_C = \phi_1 = y_1$:

```math
\boxed{\;\rho_C = \frac{1}{1 + \sum_{k=1}^{N-1}\prod_{j=1}^{k}\dfrac{T_j^-}{T_j^+}}\;}
```

Checks: under neutral drift $\gamma_j = 1$ and $\rho_C = 1/N$. With constant relative fitness $r$ (so $\gamma_j = 1/r$), $\rho_C = \frac{1 - 1/r}{1 - 1/r^N}$, the classical Moran result. Selection favours cooperators when $\rho_C > 1/N$ (Nowak et al. 2004). Both checks are in the tests.

**Stationary law (non-absorbing case).** If both strategies can always reappear, the chain is irreducible. For birth–death chains the balance holds edge by edge (*detailed balance*): $\psi_{j}T_j^+ = \psi_{j+1}T_{j+1}^-$. Hence

```math
\psi_j = \psi_0\prod_{l=0}^{j-1}\frac{T_l^+}{T_{l+1}^-}, \qquad \text{normalised so that } \sum_{j=0}^{N}\psi_j = 1 .
```

No eigenvector computation is needed. `birth_death_stationary` computes this formula in log space for numerical safety.

## 9.4 How individuals switch: the Fermi rule

In **pairwise comparison** a focal individual $x$ meets a model $y$ and copies $y$'s strategy with probability

```math
p(x \leftarrow y) = \frac{1}{1 + \exp\bigl[-(\pi_y - \pi_x)/K\bigr]},
```

the **Fermi rule** of Szabó & Tőke (1998). $K$ measures noise. For $K \to 0$ the better strategy is always copied; for $K \to \infty$ copying is a coin flip. Note that $p(z) + p(-z) = 1$.

**From the chain to the replicator equation.** In a large population, a defector picks a cooperator as its model with probability about $x(1-x)$ per step, and a cooperator picks a defector with the same probability. Therefore

```math
T^+ - T^- \propto x(1-x)\Bigl[p(\Delta\pi) - p(-\Delta\pi)\Bigr] = x(1-x)\tanh\!\left(\frac{\Delta\pi}{2K}\right),
```

using $\frac{1}{1+e^{-z}} - \frac{1}{1+e^{z}} = \tanh(z/2)$. For small payoff differences, $\tanh(z) \approx z$ and the drift becomes $x(1-x)\Delta\pi/(2K)$. This is the replicator equation with a rescaled time. The step from finite to infinite populations is made precise by Traulsen, Claussen & Hauert (2005). The test `test_pairwise_comparison_mean_field_is_tanh` checks the identity exactly for $N = 200$.

## 9.5 How individuals switch: aspiration dynamics (paper 39)

In aspiration-driven updating, individuals do not look at others at all. They compare their own payoff $\pi_x$ with an aspiration level $\alpha$ and switch with probability (Du et al. 2014)

```math
g(\alpha - \pi_x) = \frac{1}{1 + e^{-\omega(\alpha - \pi_x)}} .
```

This is the Fermi function with the model's payoff replaced by the aspiration level. Players who fall short ($\pi_x < \alpha$) switch with probability above $1/2$, and the selection intensity $\omega$ sets how sharply. In a population of $N$:

```math
T_i^+ = \frac{N-i}{N}\,g\bigl(\alpha - \pi_D(i)\bigr), \qquad T_i^- = \frac{i}{N}\,g\bigl(\alpha - \pi_C(i)\bigr).
```

Switching never stops, because even satisfied players switch with a small probability. So the chain has no absorbing states, and its stationary law follows from Section 9.3. Du et al. show that under weak selection cooperation is more abundant than defection, $\langle x_C\rangle > 1/2$, if and only if

```math
\sum_{k=0}^{d-1}\binom{d-1}{k}\,(a_k - b_k) > 0 ,
```

a condition that does not depend on the aspiration level. For pairwise games ($d = 2$) it reads $R + S > T + P$, a risk-dominance-type condition. For $d > 2$ it differs from the corresponding condition under imitation dynamics. A strategy favoured by imitation can therefore be disfavoured by aspiration, without any population structure. The test `test_aspiration_condition_two_player_games` confirms the $d = 2$ condition for the four example games.

![Fermi rule and aspiration dynamics](../figures/fig07_fermi_aspiration.png)

*Figure 7. (a) The Fermi rule for three noise levels. (b) Stationary distribution of aspiration dynamics in a Stag Hunt with $R + S > T + P$ ($N = 50$, aspiration $0.5$). Under weak selection ($\omega = 0.1$) the distribution is centred near $1/2$, and its mean is slightly above it. Under strong selection ($\omega = 8$) it becomes bimodal, with most mass near full cooperation.*

## 9.6 Repeated games as Markov chains (papers 34, 48)

In a repeated Prisoner's Dilemma, a **memory-one strategy** cooperates with probabilities $\mathbf p = (p_{CC}, p_{CD}, p_{DC}, p_{DD})$ that depend on the last round's outcome (own move, co-player's move). Two such strategies define a Markov chain on the four outcomes $\lbrace CC, CD, DC, DD\rbrace$:

```math
M_{s,s'} = \Pr(\text{player 1's next move}\mid s)\cdot\Pr(\text{player 2's next move}\mid s),
```

where player 2 reads the state from its own side ($CD$ for player 1 is $DC$ for player 2). With implementation errors at rate $\varepsilon$ (each intended move flipped with probability $\varepsilon$), the chain is irreducible. The long-run payoff is $v\cdot(R, S, T, P)$, where $v$ is the stationary distribution. Hauser et al. (2019, paper 34) compute payoffs in exactly this way, as the normalised left eigenvector of the transition matrix.

**Worked example** ($R = 3$, $S = 0$, $T = 5$, $P = 1$, $\varepsilon = 0.01$), computed with `memory_one_payoffs`:

| Strategy pair | Cooperation rate | Payoff each |
|---|---|---|
| ALLC vs ALLC | 0.99 | 2.99 |
| WSLS vs WSLS | 0.971 | 2.951 |
| TFT vs TFT | 0.50 | 2.25 |
| GRIM vs GRIM | 0.015 | 1.04 |
| ALLD vs ALLD | 0.01 | 1.03 |

A single error sends two Tit-for-Tat players into alternating retaliation. Two Grim players fall into permanent defection, while Win-Stay Lose-Shift returns to cooperation after one round. This is why error-correcting strategies dominate in noisy evolutionary simulations. It also explains the behaviour Akata et al. (2025, paper 48) observe in GPT-4. In finitely repeated Prisoner's Dilemma games over ten rounds, GPT-4 does well because it is unforgiving, defecting permanently after a single defection. In the Battle of the Sexes it fails to coordinate on an alternating pattern. In memory-one terms, its play resembles Grim: profitable against exploiters, but costly when the other side errs.

## Key takeaways

- Stationary distributions solve $\pi = \pi P$; for birth–death chains, detailed balance gives them in closed form.
- Fixation probability: $\rho = 1/\bigl(1 + \sum_k\prod_{j\le k}T_j^-/T_j^+\bigr)$, equal to $1/N$ under neutrality.
- The Fermi rule compares with a model, the aspiration rule with a target; both are logistic functions.
- Repeated games between memory-one strategies are four-state Markov chains.

**Code.** `foundations.markov`: `stationary_distribution`, `fixation_probability`, `birth_death_stationary`, `fermi`, `aspiration_switch`, `pairwise_comparison_rates`, `aspiration_rates`, `memory_one_payoffs`. **Tests.** `tests/test_markov_learning.py`.
