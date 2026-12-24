# 01 · The Moran process: selection meets chance

**Goal.** Set up the standard model of evolution in a finite population, derive the probability that a single mutant takes over, and compare the strength of selection with the strength of chance.

## 1.1 Why finite populations are different

The replicator equation has three habits that no real population shares. A strategy never disappears completely, a population at a mixed equilibrium stays there for ever, and a mutant with the slightest advantage always wins. In a population of $N$ individuals the state is a *number* $i \in \lbrace 0, 1, \dots, N \rbrace$ of players of type $A$, and it moves at random. New questions replace the old ones: *how likely* is it that a mutant takes over, and *how long* does it take?

## 1.2 The process

In every step of the Moran process (Moran 1958)

1. one individual is chosen for reproduction, with probability proportional to its fitness;
2. its offspring replaces an individual chosen uniformly at random.

The population size stays constant and the number of $A$ players changes by at most one. With $i$ players of type $A$ with fitness $f_A$ and $N - i$ players of type $B$ with fitness $f_B$ the transition probabilities are

$$
T_i^+ = \frac{i f_A}{i f_A + (N-i) f_B} \cdot \frac{N-i}{N}, \qquad
T_i^- = \frac{(N-i) f_B}{i f_A + (N-i) f_B} \cdot \frac{i}{N} .
$$

The states $0$ and $N$ are **absorbing**: without mutation a lost type never returns. Sooner or later one type has taken over. This event is called **fixation**.

## 1.3 The fixation probability

Let $\varphi_i$ be the probability that $A$ takes over from $i$ players. After one step the process is in $i+1$, $i - 1$ or still in $i$, so

$$
\varphi_i = T_i^+ \varphi_{i+1} + T_i^- \varphi_{i-1} + (1 - T_i^+ - T_i^-) \varphi_i , \qquad \varphi_0 = 0, \quad \varphi_N = 1 .
$$

*Step 1.* Rearrange in terms of the differences $y_i = \varphi_i - \varphi_{i-1}$:

$$
T_i^+ y_{i+1} = T_i^- y_i, \qquad \text{so} \qquad y_{i+1} = \gamma_i y_i \quad \text{with} \quad \gamma_i = \frac{T_i^-}{T_i^+} .
$$

*Step 2.* Hence $y_{k+1} = y_1 \prod_{j=1}^{k} \gamma_j$ and $y_1 = \varphi_1$.

*Step 3.* The differences add up to $\varphi_N - \varphi_0 = 1$, which fixes $\varphi_1$. The fixation probability of a single $A$ player is

$$
\rho_A = \varphi_1 = \frac{1}{1 + \sum_{k=1}^{N-1} \prod_{j=1}^{k} \gamma_j} .
$$

The formula holds for every process that moves in steps of one, whatever the origin of $T^+$ and $T^-$. Only the ratios $\gamma_j$ matter, so steps in which nothing happens have no influence on *who* wins. They do influence how long it takes.

For the Moran process $\gamma_j = f_B / f_A$, the ratio of the fitnesses.

## 1.4 Constant fitness

Let $A$ have relative fitness $r$, so $\gamma_j = 1/r$ in every state. The geometric series gives

$$
\rho = \frac{1 - 1/r}{1 - 1/r^N} .
$$

| Mutant | Fixation probability |
|---|---|
| neutral, $r = 1$ | $1/N$ |
| advantageous, large $N$ | $1 - 1/r$ |
| disadvantageous, large $N$ | about $(1/r - 1) \thinspace r^{N}$, exponentially small |

*Worked example.* $N = 100$. A mutant with a 10 % advantage takes over with probability $0.0909/(1 - 1.1^{-100}) = 0.0909$. It is *lost* in 91 of 100 cases, although it is the better type. A neutral mutant succeeds with probability $0.01$ and a mutant with a 1 % disadvantage with probability $0.0058$.

![Fixation probabilities](../figures/fig01_fixation.png)

**Figure 1.** (a) Constant fitness: theory (lines) and simulation (circles, $N = 10$). (b) Coordination games under weak selection: scaled advantage over the neutral level against the unstable equilibrium (Chapter 02). (c) Fixation probability of a single cooperator in four games against the intensity of selection (Chapter 04).

Two lessons are worth keeping in mind for the rest of the module.

- **The neutral level $1/N$ is the yardstick.** A mutant is *favoured by selection* if $\rho \gt 1/N$. This does not mean that it is likely to win.
- **Chance dominates when a type is rare.** An advantageous mutant is most at risk in the first few steps. Once it has reached a moderate number, its victory is almost certain: from $i$ copies it wins with probability close to $1 - r^{-i}$.

## 1.5 Where this appears in the literature

The Moran process is the reference case of evolutionary graph theory. A population structure **amplifies** selection if, compared with this well-mixed case, it raises the fixation probability of advantageous mutants and lowers that of disadvantageous ones. Hindersin & Traulsen (2015, paper 16) show that most small undirected random graphs do this under birth–death updating and the opposite under death–birth updating; Module 08 reproduces the calculation. Traulsen & Glynatsi (2023, paper 7) describe the step from infinite to finite populations as one of the major extensions of the field.

## Key takeaways

- In a finite population without mutation one type always takes over; the interesting quantities are probabilities and times.
- $\rho_A = 1/(1 + \sum_k \prod_{j \le k} \gamma_j)$ with $\gamma_j = T_j^-/T_j^+$ is exact for all birth–death processes.
- Even clearly advantageous mutants are usually lost; compare with $1/N$, not with 1.

**Code.** `finite.chains.moran`, `finite.fixation`. **Tests.** `test_fixation.py` (full Markov chain, constant fitness, neutral case).
