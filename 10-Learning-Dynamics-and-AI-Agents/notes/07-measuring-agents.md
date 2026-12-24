# 07 · Measuring Agents

**Goal.** Go from recorded play to a game that can be analysed. Build payoff tables for groups and for unequal roles, find out how many games are needed, read strategies from transcripts, and apply this to language models.

## 7.1 Empirical games

Nobody can write down the payoff matrix of two trading programs or two trained networks. **Empirical game-theoretic analysis** measures it (Module 01, Section 10.7):

1. Choose a few complete behaviours as strategies: programs, checkpoints of a network, prompts, or people of a certain type.
2. Let them play in all combinations and average the results.
3. Analyse the table with replicator dynamics, equilibria and basins of attraction.

Tuyls et al. (2018a, paper 45) apply this to versions of the Go program AlphaGo, to the Colonel Blotto game played by people on Facebook, and to poker. They find, for example, a cycle: the version with the value network beats the version with the policy network, that one beats an older program, and the older program beats the first. A rating with a single number per player cannot show a cycle. A payoff table can.

## 7.2 Tables for groups: average per group or per player?

Suppose $p$ players meet at a time and there are $k$ strategies. Since only the numbers matter, the table needs one row for each composition $N = (N_1, \dots, N_k)$ with $\sum_iN_i = p$. That is $\binom{p + k - 1}{p}$ rows, for six players and three strategies $28$ instead of $3^6 = 729$. Entry $U_{N,i}$ is the mean payoff of an $i$-player in composition $N$.

To use the table in the replicator equation we need the payoff of strategy $i$ in a large population $x$. Paper 45 (following earlier work) draws $p$ players at random, weights the rows with the multinomial probability $P(N \mid x)$, and divides by the probability that strategy $i$ occurs at all:

```math
r_i(x) = \frac{\sum_NP(N \mid x)\thinspace U_{N,i}}{1 - (1 - x_i)^p} .
```

**This is an average over groups that contain the strategy.** In evolutionary game theory fitness is an average over **players**. A group with three $i$-players contains three of them and should count three times. The average per player puts one focal $i$-player into the group and draws only the other $p - 1$ at random:

```math
f_i(x) = \sum_{N'}P_{p-1}(N' \mid x)\thinspace U_{N' + e_i,\thinspace i} .
```

For $p = 2$ this is the familiar $(Ax)_i$. The two formulas give different numbers.

**Worked example.** Snowdrift game with $R = 2$, $S = 1$, $T = 3$, $P = 0$, so $x^\ast = \frac{1}{2}$.

1. Average per player at $x = \frac{1}{2}$: both strategies earn $1.5$. The state is at rest.
2. Average per group: cooperators occur in the pair CC (probability $\frac{1}{4}$, payoff 2) and in CD (probability $\frac{1}{2}$, payoff 1). This gives $\frac{0.5 + 0.5}{0.75} = 1.33$. Defectors get $\frac{0 + 1.5}{0.75} = 2$. The state is not at rest.
3. The dynamics with $r_i$ come to rest where $6x^2 - 10x + 2 = 0$, at $x = 0.232$ instead of $0.5$ (Figure 7a).

Pure equilibria are the same for both averages, but mixed equilibria and basin boundaries move. We therefore recommend the average per player whenever the result is to be compared with the replicator equation of a given game, and suggest that every report states which average it uses.

## 7.3 Unequal roles

In many interactions the two sides are different: buyer and seller, attacker and defender, human and machine. Then two populations are needed, and phase portraits become hard to draw. A result of Tuyls et al. (2018b), used in paper 45, reduces the work. Let $(x, y)$ be an equilibrium of the bimatrix game $(A, B)$ and let $x$ and $y$ use the same set of strategies. Then

- $y$ is a symmetric equilibrium of the one-population game with matrix $A$,
- $x$ is a symmetric equilibrium of the one-population game with matrix $B^\top$,

and conversely such a pair of equilibria with equal supports gives an equilibrium of $(A, B)$.

*Why?* In equilibrium every strategy that $x$ uses is a best reply to $y$ in $A$. Since $y$ uses the same strategies, $y$ is a best reply to itself in $A$. The same argument works for the other player. $\square$

**Worked example.** Battle of the Sexes with $A = \mathrm{diag}(3, 2)$ and $B = \mathrm{diag}(2, 3)$. The game $A$ alone has the mixed equilibrium $y = (\frac{2}{5}, \frac{3}{5})$, the game $B^\top$ alone $x = (\frac{3}{5}, \frac{2}{5})$. Together they are the mixed equilibrium of the original game. Equilibria carry over in this way; whether they are stable has to be checked in the full two-population dynamics.

## 7.4 How many games are enough?

Paper 45 gives a guarantee. If every entry of the estimated table is within $\varepsilon$ of the truth, every equilibrium of the table is a $2\varepsilon$-equilibrium of the real game (proof in Module 01, Section 10.7). Hoeffding's inequality tells how many games achieve this with probability $1 - \delta$. We checked the two published numbers with `foundations.learning.hoeffding_samples` and the formula:

- **Go.** Three pairs of programs with 63, 65 and 133 games and $\varepsilon = 0.15$: confidence at least $0.78$. We get $0.784$.
- **Poker.** Payoffs between $-13$ and $13$, three strategies per player, $\varepsilon = 0.05$ and confidence $0.95$: $886{,}000$ games per entry. We get the same.

The second number is discouraging, but it is the price for a guarantee that holds for *any* distribution and *all* entries at the accuracy $\varepsilon$. Often one only wants to know which strategy is the best reply. That is a question about the sign of a difference:

```math
P(\text{right best reply}) = \Phi\Bigl(\frac{\text{gap}}{\sigma}\sqrt{\frac{n}{2}}\Bigr)
```

for two strategies whose payoffs differ by *gap*, with standard deviation $\sigma$ per game and $n$ games per entry; $\Phi$ is the normal distribution function.

**Worked example.** A Prisoner's Dilemma with payoffs $R = 0.6$, $S = 0$, $T = 1$, $P = 0.2$ has gaps of $0.4$ and $0.2$. With $\sigma = 0.5$, $34$ games per entry identify both best replies with probability $0.95$, with $\sigma = 0.2$ only $6$. The guarantee with $\varepsilon = 0.1$, half the smaller gap, asks for $253$ (Figure 7b). A good practice is to compute both numbers: the guarantee for planning, and a bootstrap or simulation with the measured variance for the result. Near a boundary between two types of games no number of samples is comfortable, and the honest answer is "the game is close to neutral".

![Measuring games and strategies](../figures/fig07_measuring.png)

**Figure 7.** (a) Replicator dynamics from the same payoff table with an average per player and per group. (b) Probability that all best replies are identified, against the number of games per entry, and the guaranteed confidence from Hoeffding's inequality; dotted: games needed for the guarantee at 95%. (c) Memory-one strategy of a simulated agent estimated from 200 rounds with two different partners; numbers: visits to the context. (d) Cooperation between two copies of the same strategy when actions sometimes slip.

## 7.5 Reading a strategy from a transcript

A repeated game leaves a transcript. How does the agent decide? The simplest useful model is a **memory-one strategy** $(p_{CC}, p_{CD}, p_{DC}, p_{DD})$, the probabilities to cooperate after the four outcomes of the previous round (own action first).

**Estimate.** Count how often each context occurs, $n_s$, and how often the agent then cooperates, $k_s$. With the Jeffreys prior $\mathrm{Beta}(\frac{1}{2}, \frac{1}{2})$ the posterior is $\mathrm{Beta}(k_s + \frac{1}{2},\thinspace n_s - k_s + \frac{1}{2})$, with mean $\frac{k_s + 1/2}{n_s + 1}$ and exact credible intervals.

**The partner decides what can be learned.** We simulated an agent with $p = (0.97, 0.05, 0.10, 0.03)$ for 200 rounds (Figure 7c).

| Partner | visits CC, CD, DC, DD | estimate of $p_{CD}$ | 95% interval |
|---|---|---|---|
| always cooperates | 138, 0, 61, 0 | none | 0.00 to 1.00 |
| always defects | 0, 5, 0, 194 | 0.08 | 0.00 to 0.38 |
| random | 23, 17, 71, 88 | 0.08 | 0.01 to 0.24 |

A friendly partner never shows how the agent reacts to defection. A **random partner** visits all contexts. For an interval of about $\pm0.05$ around a small probability one needs some 70 visits to that context, so the rarest context determines the length of the experiment. Many short conversations are better than a long one, because each starts afresh and the rounds within one conversation are not independent repetitions.

**What follows from the estimate.** From posterior draws of $p$ one gets, with the Markov chain of Module 01, Chapter 09, a distribution for the long-run payoff and the cooperation rate against any partner. The uncertainty is carried along. For the agent above and a Tit-for-Tat partner, 200 rounds with a random partner give a cooperation rate between $0.04$ and $0.40$; the true value is $0.09$.

**Is memory one enough?** Compare the estimate from the first and the second half of the transcripts, and test whether the outcome two rounds ago still changes the probabilities. If it does, the model is too simple for this agent.

## 7.6 Language models as players (paper 48)

Akata et al. (2025) let five language models play $2\times2$ games of ten rounds with each other, with simple strategies and with 195 people. The rules and the history of play were given as text, with neutral names for the actions. Findings, in the vocabulary of these notes:

- **Prisoner's Dilemma** with payoffs $8, 0, 10, 5$, that is $D_g' = 0.67$ and $D_r' = 1.67$. GPT-4 earned the highest scores of the five models in this family of games. Against a player who defects once and then always cooperates it never returned to cooperation. This is the behaviour of **GRIM**, $p = (1, 0, 0, 0)$.
- **It can be changed by words.** When the prompt said that the other player can make mistakes, GPT-4 cooperated again.
- **Battle of the Sexes.** With a partner who alternates between the two agreements, GPT-4 kept choosing its own favourite and coordinated in half of the rounds. It was able to predict the partner. When asked to predict first and choose afterwards ("social chain of thought"), it coordinated better, also with people.
- **Robustness.** The authors varied labels, order, currency, cover story and horizon, and the unforgiving behaviour remained.

**What would a society of such agents look like?** An unforgiving strategy looks strong in a ten-round game against a stranger. In long relations with occasional slips it is a disaster. Figure 7d and the table show the long-run cooperation of an agent with a copy of itself:

| Probability of a slip | GRIM | Tit-for-Tat | generous, forgives $\frac{1}{3}$ | Win-Stay Lose-Shift |
|---|---|---|---|---|
| 0.001 | 0.001 | 0.50 | 0.997 | 0.997 |
| 0.01 | 0.015 | 0.50 | 0.971 | 0.971 |
| 0.05 | 0.073 | 0.50 | 0.875 | 0.864 |

A single slip ends cooperation for ever if nobody forgives. A test of an AI agent in repeated games should therefore include errors and long horizons, not only clean short games. Two remarks on interpretation. In a game with a known last round, defection is also the equilibrium of rational players, so defecting is no sign of a defect of the model. And the results describe particular model versions at a particular time; they are measurements, not constants.

## 7.7 A protocol for experiments with learning agents

1. **Fix and archive** the versions, parameters, prompts and random seeds.
2. **Randomise** labels, order of the options and starting player, and report whether they matter.
3. **State the horizon**, and whether the agents know it.
4. **Choose partners that visit all contexts**: random, defect-once, alternating, and copies of the agent.
5. **Repeat conversations, not rounds.** The conversation is the independent unit.
6. **Plan the sample size** for the closest comparison (Section 7.4).
7. **Report** the payoff table with uncertainties, the average used (Section 7.2), and the sum and the equality of the returns (Section 5.6).
8. **Then use theory**: position in the plane of dilemma strengths, equilibria, basins, response to errors.

Barfuss et al. (2025) describe how the two communities complement each other: complex-systems research brings analysis of dynamics, multi-agent learning brings realistic cognition and environments. The steps above are one practical meeting point.

## Key takeaways

- An empirical payoff table turns recorded play into a game, including cycles that ratings hide.
- An average per group is not the fitness of evolutionary game theory; in our example it moves the mixed equilibrium from $0.5$ to $0.23$.
- Equilibria of unequal roles with equal supports can be found from two symmetric games.
- Guarantees need many games, decisions about signs need far fewer. Compute both.
- A strategy can only be learned in contexts that occur. Choose the partner accordingly.
- An agent that never forgives does well in short clean games and fails with its own copies when actions can slip.

**Code.** `learners.empirical`: `compositions`, `expected_payoffs`, `focal_payoffs`, `counterparts`, `chance_of_right_replies`, `transcript`, `estimate_memory_one`, `long_run_cooperation`, `posterior_cooperation`. **Tests.** `tests/test_learners.py`.
