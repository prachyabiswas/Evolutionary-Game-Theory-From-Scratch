# 05 · Learning in Social Dilemmas

**Goal.** Bring learning agents into the dilemmas of Module 07. Define dilemmas that unfold over time, derive when care for the future dissolves them, and see what envy, guilt and noise do.

## 5.1 Cooperation as a policy, not an action (papers 42 and 46)

In a matrix game cooperation is a button. In real dilemmas, and in the video games used to train agents, it is a way of behaving over many steps. Leibo et al. (2017, paper 42) therefore define a **sequential social dilemma** in two steps.

1. Choose a set of policies called cooperative and a set called defecting, by a measured behaviour such as aggressiveness.
2. Let them play each other and average the returns. The result is an empirical payoff matrix $(R, S, T, P)$. The Markov game is a dilemma if $R \gt P$, $R \gt S$, $2R \gt T + S$, and defection is tempting because of greed ($T \gt R$) or fear ($P \gt S$).

They train deep Q-networks in two grid worlds. In *Gathering*, players collect apples and can remove the rival for a while with a beam. Aggression is learned when apples are scarce. In *Wolfpack*, two wolves hunt a prey and earn more if they are close together when they catch it. Both games contain Prisoner's Dilemmas in their empirical matrices. Yet larger networks defect more in Gathering and less in Wolfpack, because in the first game defection is the policy that is harder to learn, and in the second it is cooperation. A matrix cannot show that. **Which behaviour is easier to learn matters as much as which one pays.**

For more than two players Hughes et al. (2018, paper 46) use a **Schelling diagram** (Schelling 1973): the payoff of a cooperator, $R_c(\ell)$, and of a defector, $R_d(\ell)$, against the number $\ell$ of others who cooperate. The dilemma has *greed* if the defector's curve is above for large $\ell$, and *fear* if it is above for small $\ell$. The dilemma is **intertemporal** if defection is best in the short run.

## 5.2 A resource that can tip

Deep networks are not needed to see the logic. We use a small environment that Barfuss et al. (2020) proposed for collective action under the risk of collapse; a recent perspective article uses it as the guiding example for learning agents (Barfuss et al. 2025). It has two states.

- **Prosperous.** $N$ players play a public goods game: a contribution costs $c$, is multiplied by $r$ and shared, with $1 \lt r \lt N$. Every defector raises the probability of collapse by $q_c/N$.
- **Degraded.** Everybody receives $m \lt 0$ per round, whatever they do, until the environment recovers with probability $q_r$ per round.

**When is it worth contributing?** Let $k$ players contribute, $u_k = rck/N$ minus $c$ for a contributor, and $p_k = q_c(N - k)/N$.

1. A contribution now costs $(1 - \gamma)\thinspace c\thinspace(1 - r/N)$ more than it returns.
2. It lowers the probability of collapse by $q_c/N$, which is worth $\gamma\frac{q_c}{N}\Delta$ with $\Delta = V_{\text{prosperous}} - V_{\text{degraded}}$.
3. Subtract the two value equations of Section 4.1. When all players behave the same, with $u$ and $p$ constant:

```math
\Delta = \frac{(1 - \gamma)(u - m)}{1 - \gamma\thinspace(1 - p - q_r)} .
```

4. The gain exceeds the cost if $\gamma\thinspace q_c(u - m) \ge c\thinspace(N - r)\bigl[1 - \gamma(1 - p - q_r)\bigr]$. Solve for $\gamma$, first when all cooperate ($u = c(r - 1)$, $p = 0$), then when all defect ($u = 0$, $p = q_c$):

```math
\boxed{\;\gamma_C = \frac{1}{A + 1 - q_r}, \quad A = \frac{q_c\thinspace[c(r - 1) - m]}{c(N - r)}; \qquad \gamma_D = \frac{1}{B + 1 - q_c - q_r}, \quad B = \frac{q_c\thinspace(-m)}{c(N - r)}\;}
```

- $\gamma \lt \gamma_C$: **tragedy**. Full cooperation is not an equilibrium.
- $\gamma_C \lt \gamma \lt \gamma_D$: **coordination**. Both full cooperation and full defection are equilibria.
- $\gamma \gt \gamma_D$: **comedy**. Even among defectors it pays to contribute.
- If $A \le q_r$ no care for the future is enough, and the same holds for $\gamma_D$ if $B \le q_c + q_r$.

The formulas are our derivation. They agree with the statements in the abstract of Barfuss et al. (2020): care for the future can turn the tragedy into coordination and even into a comedy; sometimes it cannot; and in large groups the condition depends only on the impact per actor. The last point follows by putting $m = -\nu N$ and letting $N \to \infty$: then $A \to q_c\nu/c$, and the factor $r$ of the public good has disappeared.

**Worked example.** $N = 2$, $r = 1.2$, $c = 5$, $m = -5$, $q_c = 0.2$, $q_r = 0.01$. Then $A = 0.2\cdot6/4 = 0.3$ and $B = 0.2\cdot5/4 = 0.25$, so $\gamma_C = 1/1.29 = 0.775$ and $\gamma_D = 1/1.04 = 0.962$.

## 5.3 The future moves the game through the plane

For two players the discounted values from the prosperous state form an ordinary matrix $(R, S, T, P)$ that depends on $\gamma$. We can follow it in the plane of dilemma strengths of Module 02 (Figure 5b).

| $\gamma$ | $R$ | $S$ | $T$ | $P$ | $D_g'$ | $D_r'$ | Game |
|---|---|---|---|---|---|---|---|
| 0 | 1 | −2 | 3 | 0 | 2 | 2 | Prisoner's Dilemma |
| 0.5 | 1 | −2.27 | 2.28 | −0.83 | 0.70 | 0.79 | Prisoner's Dilemma |
| 0.9 | 1 | −3.36 | −0.62 | −3.11 | −0.39 | 0.06 | Stag Hunt |
| 0.97 | 1 | −4.13 | −2.68 | −4.15 | −0.71 | −0.004 | Harmony |

Greed vanishes at $\gamma_C$ and fear at $\gamma_D$. **The same environment is a different game for players with different patience.** This is the sequential version of the idea in Module 07 that a mechanism is a payoff transformation.

## 5.4 Do learners find the equilibrium?

We let pairs of actor-critic learners start from random policies (Figure 5c). Below $\gamma_C$ all end in defection. Above $\gamma_D$ all cooperate. In between the outcome depends on the start, and the share of cooperating pairs rises with $\gamma$. So the thresholds of Section 5.2, derived for equilibria, are also the thresholds of learning. In the bistable region a group of learners faces the problem of the Stag Hunt, and leniency (Section 3.5) or temperature (Section 3.3) can be used to help.

![Learners in social dilemmas](../figures/fig05_dilemmas.png)

**Figure 5.** (a) Schelling diagram of the tipping environment with five players and $m = -20$, for impatient and patient players. (b) Path of the two-player game through the plane of dilemma strengths as $\gamma$ grows. (c) Cooperation learned from 30 random starts, for selfish players and for players with guilt; dashed: $\gamma_C$ of the two cases, dotted: $\gamma_D$. (d) Pairs of learners that remember the last round of a repeated dilemma; dashed lines: shares reached without sampling noise.

## 5.5 Envy and guilt (paper 46)

Module 01, Section 10.8, introduced the inequity-averse utility: a player suffers from having less than others (envy, coefficient $\alpha_e$) and from having more (guilt, $\beta_g$). In the prosperous state a defector has exactly $c$ more than a contributor. Hence:

- A single defector among contributors loses $\beta_gc$. In the cost of cooperation, $1 - r/N$ becomes $1 - r/N - \beta_g$.
- A single contributor among defectors loses $\alpha_ec$. There, $1 - r/N$ becomes $1 - r/N + \alpha_e$.

```math
A = \frac{q_c\thinspace[c(r - 1) - m]}{c\thinspace(N - r - N\beta_g)}, \qquad B = \frac{q_c\thinspace(-m)}{c\thinspace(N - r + N\alpha_e)} .
```

**Guilt makes the future less necessary.** With $\beta_g = 0.2$ the first threshold falls from $0.775$ to $0.629$; with $\beta_g \ge 1 - r/N = 0.4$ cooperation is an equilibrium even for players who do not care about tomorrow. Guilt hurts now, collapse hurts later. Hughes et al. call inequity aversion an early warning system for this reason, and they show that delaying the internal signal destroys its effect. **Envy blocks the way out.** With $\alpha_e = 0.05$ the second threshold rises to $0.988$, with $\alpha_e = 0.1$ it disappears: whoever starts to contribute alone feels exploited.

Our small world has no punishment. In the richer worlds of paper 46 players can fine each other, and envy then has a second, useful effect: envious cooperators punish defectors at the moment of the offence. The authors report that guilt works best in public goods problems and needs many guilty players, while envy works best in commons problems and can succeed with a single envious player out of five.

## 5.6 Who gets what?

A high average can hide exploitation. A common measure of **equality** is one minus the Gini coefficient of the returns,

```math
E = 1 - \frac{\sum_{i}\sum_{j}\lvert r_i - r_j\rvert}{2N\sum_ir_i} .
```

It is 1 if all earn the same and $1/N$ if one player takes everything. Three cases from this module:

- Two players who take turns (Section 4.4) are unequal in every round, $E = 0.5$, and equal over time, $E = 1$. Fairness needs a time scale.
- In a Snowdrift equilibrium all earn the same, but less than they could (Module 07, Chapter 04).
- A pair in which one learner always exploits the other can have a higher sum than a pair of mutual defectors. Efficiency alone would recommend it.

Reports on learning agents should therefore contain at least two numbers, the sum and the equality of the returns.

## 5.7 Learners with memory: noise helps

Now let two learners play an ordinary repeated Prisoner's Dilemma and remember the last round. The four outcomes CC, CD, DC, DD are the states, and a policy is a memory-one strategy (Module 07, Chapter 05). Sandholm & Crites (1996) began this line of work and found that two Q-learners cooperate only with difficulty.

**Which strategies can be learned?** For learners with a small exploration rate, three symmetric pairs are stable: always defect, GRIM (cooperate only after CC), and Win-Stay Lose-Shift (cooperate after CC and DD) (Meylahn & Janssen 2022; Barfuss & Meylahn 2023). Without errors their conditions follow from one deviation:

- GRIM: $R \ge (1 - \gamma)T + \gamma P$, so $\gamma \ge \dfrac{T - R}{T - P}$.
- Win-Stay Lose-Shift: after a defection there is one round of punishment, so $R(1 + \gamma) \ge T + \gamma P$ and $\gamma \ge \dfrac{T - R}{R - P}$.
- Tit-for-Tat is not among them. Against a Tit-for-Tat player a patient learner does best if it never retaliates, so the pair dissolves.

**Which ones are learned?** Barfuss & Meylahn study patient learners ($\gamma = 0.99$) with $\varepsilon$-greedy choice. In the noise-free limit at most 40 to 50% of the starts lead to Win-Stay Lose-Shift. With finite batches the share rises above 80%. We rebuilt the model with $R = 1$, $S = -0.25$, $T = 1.25$, $P = 0$, learning rate $0.3$, exploration $0.1$ and 4096 rounds per update (Figure 5d):

| | always defect | GRIM | Win-Stay Lose-Shift | other |
|---|---|---|---|---|
| no sampling noise, 250 starts | 56% | 2% | 31% | 11% |
| 4096 rounds per update, after 100 updates, 400 pairs | 0% | 0% | 98% | 2% |

The noise shakes the learners out of defection, but not out of Win-Stay Lose-Shift. This is the logic of **stochastic stability** (Module 06, Chapter 05): in the long run a noisy system sits in the state that is hardest to leave. Our version of the batch algorithm differs in details from the published one, and the conclusion is the same.

One caution: the good news took $4\times10^5$ rounds. A method that cooperates only after that long may be of little use in practice, as the authors point out.

## Key takeaways

- In sequential dilemmas cooperation is a policy. Payoffs and learnability both matter.
- In an environment that can tip, two thresholds $\gamma_C$ and $\gamma_D$ separate tragedy, coordination and comedy. Learners obey them.
- Changing the patience moves the game from the Prisoner's Dilemma through the Stag Hunt to Harmony.
- Guilt acts early and lowers $\gamma_C$; envy without punishment raises $\gamma_D$.
- Learners that remember one round end in defection, GRIM or Win-Stay Lose-Shift, and sampling noise selects the last.

**Code.** `learners.social`: `tipping_game`, `tipping_thresholds`, `inequity_averse`, `discounted_payoffs`, `schelling`, `equality`, `memory_one_learners`, `memory_one_limit`, `equilibrium_discount`. **Tests.** `tests/test_learners.py`.
