# 03 · Group Games in Finite Populations

**Goal.** Repeat the programme of Module 06 for groups: payoffs without replacement, weak-selection rules that generalise the one-third law, and long-run distributions. We then see why small groups solve the collective-risk dilemma more easily than large ones.

## 3.1 Drawing groups without replacement

In a population of $N$ players with $i$ cooperators, a player's co-players are drawn from the other $N-1$. The number $j$ of cooperators among them is hypergeometric:

$$
\pi_C(i) = \sum_j\frac{\binom{i-1}{j}\binom{N-i}{n-1-j}}{\binom{N-1}{n-1}}\thinspace a_j, \qquad
\pi_D(i) = \sum_j\frac{\binom{i}{j}\binom{N-1-i}{n-1-j}}{\binom{N-1}{n-1}}\thinspace b_j .
$$

A cooperator cannot meet itself, so it finds slightly fewer cooperators than a defector does.

**Worked example: the public goods game.** The expected number of cooperating co-players is $(n-1)\frac{i-1}{N-1}$ for a cooperator and $(n-1)\frac{i}{N-1}$ for a defector. The difference of payoffs is therefore independent of $i$:

$$
\pi_D-\pi_C = c-\frac{rc}{n}+\frac{rc}{n}\cdot\frac{n-1}{N-1} = c\Bigl(1-\frac rn\cdot\frac{N-n}{N-1}\Bigr) .
$$

Cooperation pays only if

$$
r > n\thinspace\frac{N-1}{N-n} ,
$$

which is stricter than $r\gt n$. If the whole population forms one group ($n=N$), contributing never pays: helping the group cannot give an advantage *relative to* the others in the same group. For $N=50$, $n=5$ the limit is $5.44$.

## 3.2 Weak selection: the one-third law for groups

In Module 06 we found for large $N$ and weak selection that a single cooperator fixes with probability above $1/N$ if and only if $\int_0^1(1-x)\thinspace g(x)\thinspace dx \gt 0$, and that cooperators are more abundant than defectors under rare mutations if and only if $\int_0^1g(x)\thinspace dx \gt 0$. Those arguments used only the payoff difference as a function of $x$, so they hold for groups.

For a Bernstein polynomial the integrals are elementary, because of the beta function:

$$
\int_0^1\binom{n-1}{j}x^{j}(1-x)^{n-1-j}dx = \frac1n, \qquad
\int_0^1(1-x)\binom{n-1}{j}x^{j}(1-x)^{n-1-j}dx = \frac{n-j}{n(n+1)} .
$$

This gives two rules that can be checked by mental arithmetic (paper 31 reports the corresponding results for general group games):

$$
\rho_C > \frac1N \Longleftrightarrow \sum_{j=0}^{n-1}(n-j)\thinspace d_j > 0, \qquad\qquad
\text{cooperators more abundant} \Longleftrightarrow \sum_{j=0}^{n-1}d_j > 0 .
$$

For $n=2$ the first rule is $2(S-P)+(R-T)\gt0$, the one-third law. The weights $n, n-1, \dots, 1$ show that situations with few cooperators count most, because every successful mutant has to pass through them.

**Worked example.** In the dinner example of Chapter 01, $d = (-2, 4, -2)$ and $n=3$. The first sum is $3(-2)+2\cdot4+1(-2) = 0$: exactly neutral. The second sum is $0$ as well. If four friends could share the benefit of a dinner cooked by two, $d = (-2,4,-2,-2)$, both sums would be negative ($4(-2)+3\cdot4+2(-2)+(-2) = -2$ and $-2$).

**Collective risk.** With $d_{M-1} = r-c$ and $-c$ elsewhere, the two conditions become

$$
\frac cr < \frac{2(N-M+1)}{N(N+1)} \quad\text{and}\quad \frac cr < \frac1N
$$

(here $N$ is the group size, as in paper 29). For $N=6$, $M=3$ these are $0.190$ and $0.167$. They are stricter than the condition $c/r \lt 0.346$ for the mere existence of a cooperative equilibrium: being possible is not the same as being favoured.

## 3.3 Exploration and the long run

Santos & Pacheco (2011, paper 29) study 50 players who imitate with the Fermi rule and explore a random strategy with probability $\mu = 0.01$. The number of cooperators is then a birth-death chain with a unique stationary distribution (Module 06). Our calculation with $\beta = 5$ (Figure 2c in Chapter 02) gives the mean share of cooperators:

| Risk $r$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|
| Mean cooperation | 0.041 | 0.056 | 0.542 | 0.679 | 0.718 |

In a large population the outcome at high risk depends on the starting point, because the unstable equilibrium separates two basins. In a finite population with exploration the barrier can be crossed by chance. The population spends most of its time near the *stable mixture*, wherever it started. This is one of the main messages of paper 29: noise makes the coordination barrier irrelevant when the risk is high.

## 3.4 Why small groups do better

Figure 2d shows the mean cooperation at full risk for different group sizes:

- With a fixed threshold $M=2$ cooperation falls with the group size. This is no surprise, because the share of contributors that is needed also falls.
- With a proportional threshold $M=N/2$ cooperation is high up to groups of eight and then *collapses* between 12 and 16.

The collapse can be read off the critical ratio $\bar\gamma$ of Section 2.4. For $M = N/2$ it falls like $1/\sqrt N$ (it is the height of a binomial distribution near its maximum): a single member becomes less and less likely to be pivotal. When $\bar\gamma$ comes close to $c/r$, the cooperative equilibrium loses its basin and finally disappears.

Paper 29 draws a political conclusion: a set of local agreements within small groups can work better than a single global summit. It also finds that diversity helps. If groups of different sizes overlap in a heterogeneous network, coordination becomes easier.

## 3.5 Checklist: infinite or finite?

| Question | Use |
|---|---|
| Which equilibria exist, and which are stable? | gain function (Chapters 01, 02) |
| Is a single innovator favoured? | $\sum(n-j)d_j$ |
| Which strategy dominates in the long run with rare mutations? | $\sum d_j$ for weak selection, fixation probabilities otherwise |
| How is time distributed with frequent exploration? | stationary distribution (`gain.stationary`) |
| Is the population hardly larger than the group? | hypergeometric payoffs are essential |

## Key takeaways

- Sampling without replacement makes contributing slightly worse: the public goods game needs $r \gt n(N-1)/(N-n)$.
- For weak selection, $\sum(n-j)d_j\gt0$ generalises the one-third law, and $\sum d_j\gt 0$ decides about abundance.
- With exploration a finite population crosses coordination barriers; at high risk it stays near the cooperative mixture.
- Being pivotal is less likely in large groups, so cooperation under collective risk collapses beyond a certain size.

**Code.** `gain.finite_payoffs`, `gain.fermi_steps`, `gain.stationary`, `gain.fixation`, `gain.weak_selection_sums` in `src/groups/`. **Tests.** The payoff difference of the public goods game, the two integrals, the sign of $\rho_C-1/N$ for random games, and the effect of risk for 50 players.
