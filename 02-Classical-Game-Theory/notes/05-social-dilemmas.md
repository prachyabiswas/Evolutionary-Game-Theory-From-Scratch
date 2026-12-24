# 05 · Social Dilemmas

**Goal.** Define a social dilemma for two and for many players, analyse the linear public goods game, and see what changes when the players are not equal.

## 5.1 Two players

A social dilemma is a situation in which individual incentives and the common good point in different directions. For $2\times2$ games, Leibo et al. (2017, paper 42) use four inequalities:

1. $R \gt P$: mutual cooperation is better than mutual defection;
2. $R \gt S$: mutual cooperation is better than being exploited;
3. $2R \gt T + S$: mutual cooperation is better than an equal chance of exploiting and being exploited;
4. $T \gt R$ (greed) or $P \gt S$ (fear): there is some reason to defect.

In the units of Chapter 04 the third condition reads $D_g' - D_r' \lt 1$ and the fourth says that at least one of $D_g'$, $D_r'$ is positive. So the Prisoner's Dilemma, the Stag Hunt and (pure) Chicken are social dilemmas and Harmony is not. The Leader and Hero games of Section 4.2 fail the third condition.

## 5.2 Many players

Let $a_j$ be the payoff of a cooperator and $b_j$ the payoff of a defector when $j$ of the *other* $n - 1$ group members cooperate. Hilbe et al. (2014, paper 32) call the game a multiplayer social dilemma if

- everyone prefers the others to cooperate: $a_{j+1} \ge a_j$ and $b_{j+1} \ge b_j$;
- in every mixed group defectors do better than cooperators: $b_{j+1} \gt a_j$;
- mutual cooperation beats mutual defection: $a_{n-1} \gt b_0$.

The second condition compares two members of the *same* group: a defector sees one more cooperator than a cooperator does. For $n = 2$ the three conditions read $R \ge S$ and $T \ge P$; $T \gt S$; $R \gt P$. They hold for the Prisoner's Dilemma, but also for games such as the Snowdrift game and the volunteer's dilemma, where defecting is not always the better choice for an individual. A definition through dominance (Dawes 1980: each does better by defecting whatever the others do, yet all do better if all cooperate) is narrower and fits the Prisoner's Dilemma and the public goods game.

## 5.3 The linear public goods game

Each of $n$ players keeps an endowment of $1$ or puts it into a common pool. The pool is multiplied by $r$ and shared equally among all $n$ players. With $j$ other contributors:

```math
a_j = \frac{r(j+1)}{n}, \qquad b_j = \frac{rj}{n} + 1 .
```

**Step 1: the individual's choice.** Switching from D to C changes the payoff by $a_j - b_j = \frac rn - 1$, whatever the others do. One's own contribution returns only $r/n$ to oneself. So for $r \lt n$ defection is dominant.

**Step 2: the group's interest.** If everybody contributes, each gets $r$ instead of $1$. So for $r \gt 1$ full contribution is best for the group.

**Step 3.** The dilemma exists exactly for

```math
1 < r < n .
```

**Step 4: two players.** For $n = 2$, measured from mutual defection: $R - P = r - 1$ and $T - R = P - S = 1 - \frac r2$. Hence

```math
D_g' = D_r' = \frac{1 - r/2}{r - 1} = \frac{2 - r}{2(r - 1)} .
```

Greed equals fear, as in the donation game: contributing is a donation in disguise, with effective benefit $r/2$ to the other and effective cost $1 - r/2$ to oneself.

**The commons.** Hardin's (1968) *tragedy of the commons* describes taking instead of giving: each herder gains the full value of an extra animal and bears only a share of the damage. In the linear case, taking from a pool and giving to a pool are the same game up to a constant, so the analysis above applies. Real commons also recover and collapse over time, which requires a dynamic environment (papers 36 and 38; Module 01, Sections 5.7 and 6.7).

## 5.4 Unequal players (paper 34)

Hauser et al. (2019) let players differ in their endowments $e_i$ and in their productivities $r_i$. With $x_i$ the contributed fraction,

```math
u_i = \frac1n\sum_{j=1}^{n} r_j\,e_j\,x_j + (1 - x_i)\,e_i , \qquad 1 < r_j < n .
```

Played once, defection is still the only equilibrium. If the game is repeated with continuation probability $\delta$, they prove that full cooperation can be an equilibrium **if and only if** the strategy Grim (cooperate until somebody defects, then defect forever) is one, and that this holds when for every player with $e_i \gt 0$

```math
\frac{\delta}{n}\sum_{j \ne i} r_j\,e_j \;\ge\; \Bigl(1 - \frac{r_i}{n}\Bigr)e_i .
```

*Reading the condition.* The right side is what player $i$ gains now by keeping the endowment. The left side is what $i$ loses in every later round, discounted, once the others stop contributing. (Written out: cooperating forever is worth $\frac1n\sum_j r_je_j$ per round. Defecting gives one round of $\frac1n\sum_{j\ne i}r_je_j + e_i$ and $e_i$ afterwards. Comparing the two discounted sums gives the inequality.)

**Consequences.**

1. *Too much inequality kills cooperation.* If one player holds almost everything, the sum on the left is almost zero for that player, and no $\delta \le 1$ is enough.
2. *Equal endowments, different productivities.* The least productive player is the hardest to convince, and $\delta \ge (n - r_{\min})/(\sum_j r_j - r_{\min})$ is needed.
3. *Some inequality can help.* For two players the threshold is lowest when both are equally tempted. Setting the two bounds $\frac{(2 - r_1)e_1}{r_2e_2}$ and $\frac{(2 - r_2)e_2}{r_1e_1}$ equal gives

```math
\frac{e_1}{e_2} = \sqrt{\frac{r_2(2 - r_2)}{r_1(2 - r_1)}}, \qquad \delta_{\min} = \sqrt{\frac{(2 - r_1)(2 - r_2)}{r_1r_2}} .
```

The first formula is their Eq. 4; the second follows by substitution.

**Worked example.** $r_1 = 1.9$, $r_2 = 1.3$ (the values of their Figure 3b).

1. Equal endowments: $\delta_c = (2 - 1.3)/1.9 = 0.368$.
2. Best split: $e_1/e_2 = \sqrt{0.91/0.19} \approx 2.19$, so player 1 holds a share $0.686$, and $\delta_c = \sqrt{0.07/2.47} \approx 0.168$.
3. With equal productivities $r_1 = r_2 = 1.6$, the best split is the equal one, with $\delta_c = 0.4/1.6 = 0.25$ (Figure 3b in Chapter 06).

In the behavioural experiment of the same paper, welfare was highest when the more productive player also had the larger endowment, and cooperation broke down quickly when the two inequalities were misaligned.

## 5.5 Ways out of a dilemma

Defection in a one-shot dilemma is not a mistake of reasoning, so better reasoning does not help. Something about the situation has to change:

| Change | Example | Where it is treated |
|---|---|---|
| repeat the game | direct reciprocity | Chapter 06, Module 07 |
| let reputations travel | indirect reciprocity | Module 07 |
| choose partners or neighbours | networks, assortment, kinship | Modules 07 and 08 |
| change the payoffs | punishment, reward, guilt | Modules 09 and 10 |
| allow people not to play | the loner strategy, exit | Module 09 |

## 5.6 Where this appears in the literature

- **Sequential social dilemmas (paper 42).** Leibo et al. (2017) call a Markov game a sequential social dilemma when the empirical payoffs of its cooperative and defecting policies satisfy the four inequalities of Section 5.1.
- **Social goods on networks (paper 20).** McAvoy, Allen & Nowak (2020) ask whether the benefits and the costs of a cooperative act are fixed or grow with the number of neighbours who receive it. When everybody has equally many neighbours the distinction is a mere rescaling. When some have many more neighbours than others it changes the outcome (Module 08).

## Key takeaways

- A social dilemma needs a common interest in cooperation and an individual reason to defect: greed, fear or both.
- In the linear public goods game one's own contribution returns only $r/n$; the dilemma exists for $1 \lt r \lt n$.
- Among unequal players, cooperation in the repeated game is feasible only if the future loss outweighs the present gain for every single player. Moderate inequality that matches productivity can make this easier; extreme inequality makes it impossible.

**Code.** `classical.publicgoods`: `payoffs`, `is_social_dilemma`, `feasibility_threshold`, `most_cooperative_split`. **Tests.** `test_public_goods_payoffs_and_dilemma`, `test_feasibility_threshold_for_equal_players`, `test_feasibility_threshold_with_unequal_productivities`, `test_most_cooperative_split`.
