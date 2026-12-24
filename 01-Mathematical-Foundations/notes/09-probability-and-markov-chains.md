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
2. Rearrange: $T_i^+(\phi_{i+1} - \phi_i) = T_i^-(\phi_i - \phi_{i-1})$. With $y_i = \phi_i - \phi_{i-1}$ and $\gamma_i = T_i^-/T_i^+$, this reads $y_{i+1} = \gamma_i\thinspace y_i$.
3. So $y_{k+1} = y_1\prod_{j=1}^{k}\gamma_j$ and $1 = \phi_N = \sum_{k=1}^{N} y_k = y_1\bigl(1 + \sum_{k=1}^{N-1}\prod_{j=1}^k\gamma_j\bigr)$.
4. The probability that a single cooperator takes over is $\rho_C = \phi_1 = y_1$:

```math
\boxed{\;\rho_C = \frac{1}{1 + \sum_{k=1}^{N-1}\prod_{j=1}^{k}\dfrac{T_j^-}{T_j^+}}\;}
```

Checks: under neutral drift $\gamma_j = 1$ and $\rho_C = 1/N$. With constant relative fitness $r$ (so $\gamma_j = 1/r$), $\rho_C = \frac{1 - 1/r}{1 - 1/r^N}$, the classical Moran result. Selection favours cooperators when $\rho_C \gt 1/N$ (Nowak et al. 2004). Both checks are in the tests.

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

This is the Fermi function with the model's payoff replaced by the aspiration level. Players who fall short ($\pi_x \lt \alpha$) switch with probability above $1/2$, and the selection intensity $\omega$ sets how sharply. In a population of $N$:

```math
T_i^+ = \frac{N-i}{N}\,g\bigl(\alpha - \pi_D(i)\bigr), \qquad T_i^- = \frac{i}{N}\,g\bigl(\alpha - \pi_C(i)\bigr).
```

Switching never stops, because even satisfied players switch with a small probability. So the chain has no absorbing states, and its stationary law follows from Section 9.3. Du et al. show that under weak selection cooperation is more abundant than defection, $\langle x_C\rangle \gt 1/2$, if and only if

```math
\sum_{k=0}^{d-1}\binom{d-1}{k}\,(a_k - b_k) > 0 ,
```

a condition that does not depend on the aspiration level. For pairwise games ($d = 2$) it reads $R + S \gt T + P$, a risk-dominance-type condition. For $d \gt 2$ it differs from the corresponding condition under imitation dynamics. A strategy favoured by imitation can therefore be disfavoured by aspiration, without any population structure. The test `test_aspiration_condition_two_player_games` confirms the $d = 2$ condition for the four example games.

![Fermi rule and aspiration dynamics](../figures/fig07_fermi_aspiration.png)

**Figure 7.** (a) The Fermi rule for three noise levels. (b) Stationary distribution of aspiration dynamics in a Stag Hunt with $R + S \gt T + P$ ($N = 50$, aspiration $0.5$). Under weak selection ($\omega = 0.1$) the distribution is centred near $1/2$, and its mean is slightly above it. Under strong selection ($\omega = 8$) it becomes bimodal, with most mass near full cooperation.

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

## 9.7 Zero-determinant strategies (papers 23, 24)

Press & Dyson (2012, paper 23) found that a memory-one player can force a linear relation between the two long-run payoffs, whatever the co-player does. Call the focal player X, with strategy $\mathbf p$, and the co-player Y, with $\mathbf q$. Take the chain of Section 9.6 without errors, with transition matrix $M$ and stationary row vector $v$, and write the payoff vectors over the states $(CC, CD, DC, DD)$, seen from X, as

```math
S_X = (R, S, T, P), \qquad S_Y = (R, T, S, P).
```

**Step 1: a determinant formula.** Because $v(M - I) = 0$, the matrix $M - I$ is singular, and every row of its adjugate is proportional to $v$. Press & Dyson add the first column of $M - I$ to the second and third. This does not change the determinant, and afterwards the second column depends only on X:

```math
\tilde{\mathbf p} = (p_{CC} - 1,\; p_{CD} - 1,\; p_{DC},\; p_{DD}),
```

and the third only on Y. Replacing the fourth column by any vector $f$ gives a determinant $D(\mathbf p, \mathbf q, f)$ with $v\cdot f \propto D(\mathbf p, \mathbf q, f)$.

**Step 2: payoffs as a ratio of determinants.** The long-run payoffs are $s_X = v\cdot S_X/(v\cdot\mathbf 1)$ and $s_Y = v\cdot S_Y/(v\cdot\mathbf 1)$. Since $D$ is linear in its last column, for any numbers $\alpha$, $\beta$, $\gamma$

```math
\alpha s_X + \beta s_Y + \gamma = \frac{D(\mathbf p, \mathbf q, \alpha S_X + \beta S_Y + \gamma\mathbf 1)}{D(\mathbf p, \mathbf q, \mathbf 1)} .
```

**Step 3: make the determinant vanish.** If X chooses $\mathbf p$ with $\tilde{\mathbf p} = \alpha S_X + \beta S_Y + \gamma\mathbf 1$, the second and fourth columns are equal, the numerator is zero, and

```math
\alpha s_X + \beta s_Y + \gamma = 0 \quad\text{for every } \mathbf q .
```

These are the **zero-determinant (ZD) strategies**. Two families stand out.

**Equalizers** ($\alpha = 0$) fix the co-player's score. Solving the four equations for $\beta$ and $\gamma$ in terms of $p_{CC}$ and $p_{DD}$ gives

```math
\begin{aligned}
p_{CD} &= \frac{p_{CC}(T-P) - (1+p_{DD})(T-R)}{R-P},
\\ p_{DC} &= \frac{(1-p_{CC})(P-S) + p_{DD}(R-S)}{R-P},
\\ s_Y &= \frac{(1-p_{CC})P + p_{DD}R}{(1-p_{CC}) + p_{DD}} .
\end{aligned}
```

Any score between $P$ and $R$ can be imposed. Press & Dyson note that X cannot fix its own score in the same way.

**Extortioners** set $\tilde{\mathbf p} = \phi\bigl[(S_X - P\mathbf 1) - \chi(S_Y - P\mathbf 1)\bigr]$ with $\chi \ge 1$, which enforces $s_X - P = \chi\thinspace (s_Y - P)$. Every unit that Y gains above mutual defection gives X $\chi$ units. Written out,

```math
\begin{aligned}
p_{CC} &= 1 - \phi(\chi-1)(R-P), & p_{CD} &= 1 - \phi\bigl[(P-S) + \chi(T-P)\bigr],
\\ p_{DC} &= \phi\bigl[(T-P) + \chi(P-S)\bigr], & p_{DD} &= 0.
\end{aligned}
```

Here $\phi$ must be small enough that all four are probabilities. `zd_phi_max` computes the bound.

**Worked example** (Press & Dyson's numbers, $T = 5$, $R = 3$, $P = 1$, $S = 0$, $\chi = 3$).

1. The direction is $(S_X - 1) - 3(S_Y - 1) = (2, -1, 4, 0) - 3(2, 4, -1, 0) = (-4, -13, 7, 0)$, so $\mathbf p = (1 - 4\phi,\ 1 - 13\phi,\ 7\phi,\ 0)$.
2. $p_{CD} \ge 0$ requires $\phi \le 1/13$. Halfway, $\phi = 1/26$, gives $\mathbf p = (11/13,\ 1/2,\ 7/26,\ 0)$.
3. Against an unconditional cooperator only $CC$ and $DC$ occur, with $\Pr(CC) = p_{DC}/(1 - p_{CC} + p_{DC}) = 7/11$. So $s_X = 3\cdot\tfrac{7}{11} + 5\cdot\tfrac{4}{11} = 41/11 \approx 3.73$ and $s_Y = 3\cdot\tfrac{7}{11} = 21/11 \approx 1.91$. Indeed $3.73 - 1 = 3\thinspace (1.91 - 1)$.
4. With $\chi = 1$ and $\phi = 1/(T - S) = 1/5$ the formula gives $\mathbf p = (1, 0, 1, 0)$: Tit-for-Tat is the ZD strategy that enforces $s_X = s_Y$.

Figure 10a shows both families against 300 random co-players. Every extortioner point lies on the line of slope 3 through $(P, P)$, and every equalizer point on the vertical line $s_Y = 2$.

**Step 4: what evolution does with them.** Stewart & Plotkin (2013, paper 24) ask whether ZD strategies survive in a population of size $N$ under weak selection. Write $s_{ab}$ for the payoff of $a$ against $b$. A resident Y resists a mutant X, in the sense that the mutant's fixation probability is at most $1/N$, if and only if

```math
s_{xx}(N-2) + s_{xy}(2N-1) \le s_{yx}(N+1) + 2s_{yy}(N-2)
```

(their Eq. 1; `weak_selection_robust`). In the donation game ($R = B - C$, $S = -C$, $T = B$, $P = 0$) they write the ZD relation enforced by Y as $s_{xy} - \kappa = \chi(s_{yx} - \kappa)$ with $0 \le \chi \le 1$. Note the orientation: their $\chi$ is $1/\chi$ in the form used above. $\kappa = P = 0$ gives the extortioners. $\kappa = R = B - C$ gives the **generous** strategies: if the co-player falls short of mutual cooperation, the generous player falls further short. Their findings are that extortioners are unsuccessful except in very small populations, and that a generous ZD resident ($\kappa = B - C$) is robust against every mutant if and only if

```math
\chi \ge \frac{N+1}{2N-1},
```

which is $11/19 \approx 0.58$ for $N = 10$ and tends to $1/2$ in large populations. In their simulations, populations move from extortion to generosity.

The threshold can be checked against one natural class of mutants. Let X cooperate fully with its own kind ($s_{xx} = R$), and substitute $s_{xy} = R + \chi(s_{yx} - R)$. The criterion reduces to $(s_{yx} - R)\bigl[(2N-1)\chi - (N+1)\bigr] \le 0$. A mutant that costs the resident something ($s_{yx} \lt R$) is therefore resisted exactly when $\chi \ge (N+1)/(2N-1)$. (This one-line check is ours; the paper proves the threshold against all mutants.) One caution for numerical work: a generous strategy has $p_{CC} = 1$, so mutual cooperation can be an absorbing state. Long-run payoffs may then depend on the opening moves, and an error rate or an explicit first move must be specified.

![ZD strategies and multiplayer gain functions](../figures/fig10_zd_and_multiplayer.png)

**Figure 10.** (a) Long-run payoffs of a ZD player against 300 random memory-one co-players ($T = 5$, $R = 3$, $P = 1$, $S = 0$). The grey region is the set of feasible payoff pairs and the dotted line is $s_X = s_Y$. Extortioner ($\chi = 3$, $\mathbf p = (11/13, 1/2, 7/26, 0)$): points on $s_X - 1 = 3(s_Y - 1)$. Equalizer ($\mathbf p = (0.9, 0.7, 0.2, 0.1)$): points on $s_Y = 2$. (b) Gain functions of three multiplayer games (Chapter 02, Section 2.6); filled circles are stable interior rest points, open circles unstable.

## 9.8 Games on any graph: coalescence times (paper 18)

Allen et al. (2017, paper 18) give an exact condition for cooperation on any population structure, under weak selection. Individuals sit on the vertices of a graph with edge weights $w_{ij}$. Each plays with its neighbours and keeps the edge-weighted average payoff $f_i$, which sets its reproductive rate $F_i = 1 + \delta f_i$. Under **Death–Birth updating**, a random individual dies, and a neighbour $j$ is chosen with probability proportional to $w_{ij}F_j$ to place its offspring (or its strategy) in the vacancy.

**Step 1: random walks.** A step from $i$ goes to $j$ with probability $p_{ij} = w_{ij}/w_i$, where $w_i = \sum_k w_{ik}$. The stationary distribution of this walk is $\pi_i = w_i/\sum_k w_k$.

**Step 2: coalescence times.** Tracing ancestry backwards, two lineages move like random walks until they meet. The expected meeting time $\tau_{ij}$ of walks started at $i$ and $j$ solves

```math
\tau_{ij} = 1 + \tfrac12\sum_k\bigl(p_{ik}\tau_{kj} + p_{jk}\tau_{ik}\bigr) \quad (i \ne j), \qquad \tau_{ii} = 0 ,
```

one linear system with $N(N-1)/2$ unknowns, since $\tau_{ij} = \tau_{ji}$ (`coalescence_times`). The paper shows that $\tau_{ij}$ also equals the expected total time during which $i$ and $j$ hold different strategies. Let $t_n = \sum_{i,j}\pi_i\thinspace p^{(n)}_{ij}\thinspace \tau_{ij}$ be the coalescence time of the two ends of an $n$-step walk started from $\pi$.

**Step 3: the condition.** In the donation game (cooperators pay $c$ and give $b$), cooperation is favoured over defection, $\rho_C \gt 1/N \gt \rho_D$, if and only if

```math
-c\,(T - t_0) + b\,(T - t_1) > -c\,(T - t_2) + b\,(T - t_3),
```

where $T$ is the time to absorption and $t_0 = 0$. In words, a cooperator must earn more than an individual two steps away, because two-step neighbours compete with it for each vacancy. $T$ cancels, leaving $b(t_3 - t_1) \gt c\thinspace t_2$. If $t_3 \gt t_1$,

```math
\frac bc > \left(\frac bc\right)^{\!\ast} = \frac{t_2}{t_3 - t_1}.
```

A negative value ($t_3 \lt t_1$) means that cooperation cannot be favoured and only spite can. An infinite value ($t_3 = t_1$) means neither can. This happens on stars and complete bipartite graphs, where all walks of odd length are equivalent.

**Step 4: graphs with symmetry.** On a vertex-transitive graph the result simplifies to

```math
\left(\frac bc\right)^{\!\ast} = \frac{N - 2}{N/\kappa - 2},
```

where $\kappa = 1/\sum_j p_{ij}^2$ is the Simpson degree, equal to the degree $k$ for unweighted regular graphs (their Eq. 45). For large $N$ this tends to $k$: the well-known rule $b/c \gt k$. A cycle ($k = 2$) gives $2(N-2)/(N-4)$, and a complete graph gives $-(N-1)$, so a well-mixed population never favours cooperation. `critical_benefit_cost` reproduces both formulas exactly (Figure 11b).

**Worked examples**, computed with `critical_benefit_cost`:

| Graph | $(b/c)^\ast$ here | Paper |
|---|---|---|
| triangle | $-2$ | $-2$ |
| path of 3 (a star) | $\infty$ | $\infty$ |
| path of 4 | $4$ | the only size-4 graph with a positive value |
| star with 3 leaves; cycle of 4 | $\infty$; $\infty$ | two size-4 graphs with infinite value |
| triangle with a pendant; diamond; complete graph of 4 | $-6.80$; $-3.99$; $-3$ | three size-4 graphs with negative values |
| two stars joined at their hubs | $2.67$, $2.54$, $2.52$ for 10, 40, 80 leaves each | $5/2$ for many leaves |
| three stars whose hubs form a triangle | $2.31$, $2.08$, $2.04$ for 10, 40, 80 leaves each | $(3m-1)/(2m-2) = 2$ for many leaves |

A star on its own cannot support cooperation, but joining stars at their hubs can (Figure 11a). Allen et al. explain this with the probability $p_i = \sum_j p_{ij}p_{ji}$ that a neighbour chosen by $i$ chooses $i$ back: cooperation does best where such pairwise ties are strong.

![Cooperation on graphs](../figures/fig11_graphs.png)

**Figure 11.** (a) The critical benefit-to-cost ratio of joined stars approaches the limits reported by Allen et al. (dashed) as the number of leaves grows. (b) Cycle graphs: the exact coalescence-time result (dots) agrees with the transitive formula $(N-2)/(N/2-2)$ (line) and tends to $k = 2$.

## Key takeaways

- Stationary distributions solve $\pi = \pi P$; for birth–death chains, detailed balance gives them in closed form.
- Fixation probability: $\rho = 1/\bigl(1 + \sum_k\prod_{j\le k}T_j^-/T_j^+\bigr)$, equal to $1/N$ under neutrality.
- The Fermi rule compares with a model, the aspiration rule with a target; both are logistic functions.
- Repeated games between memory-one strategies are four-state Markov chains.
- A zero-determinant strategy makes $\alpha s_X + \beta s_Y + \gamma = 0$ hold against every co-player; evolution favours the generous ones over extortioners.
- On any graph, Death–Birth updating favours cooperation when $b/c \gt t_2/(t_3 - t_1)$, computed from coalescence times of random walks.

**Code.** `foundations.markov`: `stationary_distribution`, `fixation_probability`, `birth_death_stationary`, `fermi`, `aspiration_switch`, `pairwise_comparison_rates`, `aspiration_rates`, `memory_one_payoffs`, `zd_strategy`, `zd_phi_max`, `equalizer_strategy`, `equalizer_score`, `weak_selection_robust`; `foundations.graphs`: `coalescence_times`, `walk_coalescence_time`, `critical_benefit_cost`, `transitive_benefit_cost`. **Tests.** `tests/test_markov_learning.py`, `tests/test_zd_multiplayer.py` (ZD part), `tests/test_feedback_graphs.py` (graph part).
