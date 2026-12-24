# 05 · Study C: Freedom and Exploration

**Goal.** Find out whether the right to stay away still helps cooperators when players sometimes choose at random, in a mixed population and on a lattice. A control experiment is needed to give a fair answer.

## 5.1 The question and what is known

**Loners** do not take part in a game and live on a small safe income (Module 09, Chapter 04). They open a cycle: cooperators do better than loners, defectors better than cooperators, loners better than defectors.

- Szabó & Hauert (2002) studied the optional Prisoner's Dilemma. On a square lattice all three strategies coexist for every temptation that they considered; in a mixed population loners win.
- In groups, exit options and punishment interact in many ways (Szolnoki & Perc 2017, paper 33; Shen et al. 2021, paper 35; Module 09, Chapter 07). Perc et al. (2013, paper 1) review group games on structured populations, in which such cycles are common.
- Most lattice models contain no exploration, but people explore. Traulsen et al. (2009) added it to public goods games with punishers and loners in mixed populations. According to their abstract, cooperation needs voluntary interactions if exploration is rare, while moderate rates can produce much cooperation even in compulsory games.
- Jeong et al. (2014) compared optional games on one-dimensional cycles and in mixed populations for rare mutations. They found little evidence that freedom and structure reinforce each other.
- Shen et al. (2025) recommend very small exploration rates as a cure for effects of small lattices.

**Our question.** How large may the exploration rate $\mu$ be before the advantage of voluntary participation on a lattice is lost? And do freedom and structure act together or side by side?

## 5.2 The model and the control

| Item | Choice |
|---|---|
| Game | $R=1$, $T=b$, $S=P=0$; if one of two players is a loner, both receive $\sigma=0.3$ |
| Payoff | sum over four co-players: the neighbours on a $100\times100$ lattice |
| Update | with probability $1-\mu$ copy a random neighbour (Fermi rule, $K=0.1$), with probability $\mu$ take one of the strategies at random |
| Runs | 2500 sweeps, average over the last 30%, two runs per point |
| Mixed population | the same rule; the four co-players and the role model are drawn anew for every update; equations for an infinite population, integrated until the shares are constant |

What should the voluntary game be compared with? The obvious choice is the same game without loners. But exploration supplies cooperators: one third of all random choices with three strategies, one half with two. Even without any payoffs the two games would contain different shares of cooperators.

The **fair control** has three strategies as well: cooperate, defect, and a second name for defect. It is a compulsory game with the same supply of cooperators as the voluntary game. We report the difference to this control as the **gain from freedom**.

## 5.3 The mixed population

Let $x,y,z$ be the shares of cooperators, defectors and loners. The average payoffs per meeting are

$$
\pi_C=x+z\sigma,\qquad \pi_D=bx+z\sigma,\qquad \pi_L=\sigma .
$$

Three differences tell the story.

- $\pi_D-\pi_C=(b-1)x\gt0$: among those who take part, cooperators always lose ground.
- $\pi_L-\pi_D=\sigma(x+y)-bx$: loners beat defectors as soon as less than the fraction $\sigma/b$ of the participants cooperate.
- $\pi_L-\pi_C=\sigma(x+y)-x$: a cooperator needs a share of cooperators above $\sigma$ among the participants to beat a loner. A single cooperator among loners meets nobody who plays, and has no advantage.

So the share of cooperators among the participants falls, then the loners take over, and nothing brings cooperators back. For $b=1.3$ and nearly equal shares at the start, loners make up 87% of the population after 20 sweeps and 99.6% after 100.

Exploration brings the missing strategies back. In the voluntary game with $b=1.3$ the share of cooperators grows from 2% at $\mu=10^{-4}$ to 8% at $\mu=0.01$ and 29% at $\mu=0.3$. But the fair control shows nearly the same growth: for $b\ge1.1$ the gain from freedom is at most $0.02$ up to $\mu=0.03$, and it reaches $0.08$ only at the smallest temptation and the highest rate. **In a mixed population the freedom not to play is worth almost nothing here.** (In *groups* with a multiplication factor above 2 it is worth something, because there two cooperators who find each other in an otherwise empty group do well; Module 09, Section 4.2.)

## 5.4 The lattice

![Voluntary participation with exploration](../figures/fig05_exploration.png)

**Figure 5.** Optional Prisoner's Dilemma with exploration ($\sigma=0.3$, $K=0.1$). (a) Shares on the lattice for rare and frequent exploration. (b) Share of cooperators at $b=1.3$ in the voluntary game, in the fair control and in the game with two strategies. (c) Gain from freedom on the lattice: voluntary game minus fair control. (d) Mean payoff per meeting in the voluntary game; means and 95% intervals of six runs.

On the lattice the picture is reversed (Figure 5a). For $\mu=0.001$ cooperators hold between 34% at $b=1.1$ and 24% at $b=2$, while without loners they disappear above $b\approx1.04$. Raising the temptation mainly converts defectors into loners.

**Why space helps.** A look at the neighbours at $b=1.3$ and $\mu=0.001$ explains it. The population contains 33% cooperators, but 74% of the neighbours of a cooperator cooperate. Mean payoffs per meeting are $0.76$ for cooperators, $0.26$ for defectors and $0.30$ for loners. Two cooperators side by side in a region of loners earn more than their surroundings and spread; defectors follow them and exhaust the region; loners replace the defectors. Every step of the cycle happens somewhere all the time.

**Exploration weakens the effect slowly** (Figure 5b, $b=1.3$):

| $\mu$ | 0.0001 | 0.001 | 0.01 | 0.03 | 0.1 | 0.3 |
|---|---|---|---|---|---|---|
| voluntary game | 0.335 | 0.324 | 0.283 | 0.244 | 0.199 | 0.222 |
| fair control | 0.000 | 0.000 | 0.003 | 0.010 | 0.037 | 0.125 |
| gain from freedom | 0.335 | 0.324 | 0.279 | 0.234 | 0.162 | 0.097 |
| *game with two strategies* | *0.000* | *0.000* | *0.005* | *0.016* | *0.060* | *0.221* |

- Up to $\mu\approx10^{-3}$ the results change by about 3%. In this range exploration can be used as a technical aid, in line with the advice of Shen et al.
- At $\mu=0.1$, when every tenth decision is random, half of the gain is left.
- **The last column shows why the control matters.** Compared with the two-strategy game the gain at $\mu=0.3$ is zero, and one would report that strong exploration makes freedom useless. The fair comparison finds ten percentage points.

Frequent exploration also *creates* cooperators, which is why the voluntary curve rises again at the end. An increase of cooperation with $\mu$ is not evidence for a mechanism. It has to be compared with the control.

Figure 5b contains a surprise. In the compulsory game the lattice does not help the cooperators supplied by exploration, it harms them: at $\mu=0.1$ they hold 3.7% on the lattice, but 16% in the mixed population. A lone cooperator among fixed defectors never has a lucky draw.

## 5.5 Together or side by side?

At $b=1.3$ and $\mu=0.01$ the lattice alone gives no cooperation, freedom alone adds one percentage point to the supply, and both together give 28%. The two mechanisms need each other.

This looks like the opposite of what Jeong et al. (2014) report. The studies are not directly comparable. They consider rare mutations, so that the population is uniform most of the time, and ask for which costs cooperators are more common than defectors. We measure the share of cooperators while all strategies are present. Two checks narrow the difference down.

*Is it the dimension?* No. On rings with 10,000 players the gain from freedom is as large as on the square lattice:

| Gain from freedom at $b=1.3$ | $\mu=0.001$ | $\mu=0.01$ | $\mu=0.1$ |
|---|---|---|---|
| ring, 2 neighbours | 0.29 | 0.26 | 0.16 |
| ring, 4 neighbours | 0.42 | 0.32 | 0.15 |
| square lattice, 4 neighbours | 0.33 | 0.28 | 0.16 |

*Is it the strength of selection?* In part. The next table shows the **synergy**, the gain from freedom on the square lattice minus the gain in the mixed population:

| Noise $K$ | 0.1 | 0.3 | 1 | 3 | 10 |
|---|---|---|---|---|---|
| $\mu=0.01$ | 0.27 | 0.26 | 0.21 | 0.17 | 0.15 |
| $\mu=0.1$ | 0.15 | 0.14 | 0.09 | 0.06 | 0.02 |

(Both tables: one run on the lattice for each entry.) The synergy shrinks when payoffs matter less, compared with noise and exploration, but it does not vanish quickly. The remaining candidates are the coexistence of all three strategies, which needs a large population with a steady supply, and the different quantity that is measured. A direct comparison would let the population size and the mutation rate go down together.

## 5.6 What the population earns

In the optional public goods game of a mixed population every strategy earns $\sigma$ on average, as if nobody had ever played (Module 09, Section 4.3). On the lattice this is not true (Figure 5d):

| Mean payoff | $b=1.1$ | $1.4$ | $1.6$ | $2.0$ |
|---|---|---|---|---|
| $\mu=0.001$ | 0.414 | 0.444 | 0.404 | 0.414 |
| $\mu=0.01$ | 0.403 | 0.400 | 0.376 | 0.386 |
| $\mu=0.1$ | 0.353 | 0.343 | 0.342 | 0.350 |

(Half-widths of the 95% intervals are at most $0.006$.)

The population earns more than $\sigma=0.3$ everywhere. Three observations:

1. Clusters of cooperators produce more than the loners' income, and this surplus is not completely consumed.
2. Beyond $b=1.1$ the mean payoff hardly depends on the temptation. Stronger temptation creates fewer defectors, not more, because the loners replace them.
3. Exploration costs income: it breaks clusters.

A higher income of the population is not visible in the share of cooperators alone. It is worth reporting both.

## 5.7 What we may conclude

- For this game and lattice, voluntary participation supports cooperation up to exploration rates of 10% and more. The effect does not depend on perfectly imitating players.
- In a mixed population the same freedom is worth almost nothing for pairwise games. Structure and freedom work together, more strongly the more payoffs matter.
- The choice of the control changed one of our conclusions.

**Known and new.** Coexistence on the lattice without exploration is the result of Szabó & Hauert. We did not find the scan of exploration for the pairwise game with a control of equal supply; the group game with rare mutation was studied by Shen et al. As in Study B, a thorough search has to come before a claim.

**Limits of this study.** One lattice, one value of $\sigma$ and one noise level for the main scan; two runs per point; exploration that is blind to payoffs.

**Next steps:** (1) vary $\sigma$; (2) random networks, where Szabó & Hauert (2002) and paper 35 found oscillations; (3) exploration that is directed, for example towards strategies seen elsewhere; (4) a theory for small $\mu$; (5) optional group games with the same control.

## Key takeaways

- Without structure, optional pairwise dilemmas end with loners. Exploration brings cooperators back, but it does so with or without the freedom to stay away.
- On a lattice freedom keeps cooperators alive, and half of this gain survives when every tenth decision is random.
- Comparing games with different numbers of strategies under exploration mixes two effects. A control with a duplicated strategy separates them.
- The lattice population earns more than the income of loners, for all temptations that we tested.

**Code.** `exploration.dilemma`, `exploration.lattice`, `exploration.expected_payoffs`, `exploration.mean_dynamics`, `exploration.mixed_population`, `exploration.welfare` in `src/projects/`. **Tests.** The payoff matrix of game and control, the gain on the lattice and on a ring, its absence in the mixed population, and the victory of loners without exploration.
