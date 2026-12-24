# 02 · Games on Regular Graphs

**Goal.** Derive the rules $b/c \gt k$ and $b/c \gt k+2$, and the failure of cooperation under birth-death updating, from one calculation. Extend them to finite graphs, to all $2\times2$ games and to players with unequal costs, and state clearly where weak selection ends.

## 2.1 Setting

Every node of a graph has $k$ neighbours. Players meet their neighbours in a donation game: a cooperator pays $c$ and gives the benefit $b$. Payoffs are averaged over the $k$ games, so a player with $m$ cooperating neighbours earns $b\thinspace m/k$, minus $c$ if it cooperates. A payoff $\Pi$ gives the fitness $1+\delta\thinspace\Pi$ with small $\delta$ (weak selection). Three update rules are compared:

- **DB** (death-birth): a random player dies and its neighbours compete for the place in proportion to fitness;
- **BD** (birth-death): a player is chosen for reproduction in proportion to fitness and replaces a random neighbour;
- **IM** (imitation): a random player keeps its strategy or copies a neighbour, in proportion to fitness, so its own strategy competes too.

Ohtsuki et al. (2006) found the critical ratios $k$, $\infty$ and $k+2$ with pair approximation. The derivation below follows the logic of coalescing random walks (Allen et al. 2017, paper 18; Module 01, Section 9.8) in its simplest setting and obtains all three from one table. Taylor, Day & Wild (2007) gave an exact treatment of finite homogeneous graphs.

## 2.2 How similar are neighbours?

Without selection, strategies spread only by copying, so two players are alike when they have a recent common ancestor. Let $\lambda_m$ be the **similarity** of two players at distance $m$, scaled such that $\lambda_0 = 1$ and $\lambda = 0$ for a random pair in a large population.

On a large graph with few short cycles, think of the last change in the pair: one of the two copied a random neighbour. With probability $1/k$ this neighbour lies on the path between them (distance $m-1$), otherwise it lies further away (distance $m+1$):

$$
\lambda_m = \frac1k\lambda_{m-1} + \frac{k-1}{k}\lambda_{m+1}.
$$

The solution that vanishes at large distance is

$$
\lambda_m = \Bigl(\frac{1}{k-1}\Bigr)^{m} .
$$

Neighbours have similarity $1/(k-1)$: the fewer neighbours, the stronger the clusters.

Let $g_m$ be the mean similarity between a player and the end of a random walk of $m$ steps that starts at the player. Then $g_0 = 1$, $g_1 = \lambda_1$, and with the walk's chance $1/k$ to step back

$$
g_2 = \frac1k + \frac{k-1}{k}\lambda_2 = \lambda_1 = g_1, \qquad
g_3 = \frac{2}{k(k-1)} .
$$

The first equality is the recursion itself. It says something important: *the end of a two-step walk is exactly as similar to me as my direct neighbour.*

## 2.3 One table, three rules

A cooperator pays $c$ and receives $b$ from each similar neighbour. In units of similarity, the payoff at the end of an $m$-step walk that starts at a cooperator is

$$
W_m = -c\thinspace g_m + b\thinspace g_{m+1} .
$$

Cooperation spreads if the cooperator itself ($m=0$) does better than those **with whom it competes**. This is where the update rule enters.

**BD.** The offspring replaces a neighbour. The competitors are the direct neighbours, one step away:

$$
W_0 - W_1 = -c\thinspace(1-g_1) + b\thinspace(g_1-g_2) = -c\thinspace\frac{k-2}{k-1} < 0 .
$$

The benefits cancel because $g_1 = g_2$. Whatever $b$ is, cooperation loses.

**DB.** Two neighbours of an empty place compete with each other, and they are two steps apart:

$$
W_0 - W_2 = -c\thinspace(1-g_2) + b\thinspace(g_1-g_3) = \frac{k-2}{k-1}\Bigl(\frac{b}{k}-c\Bigr) .
$$

Cooperation is favoured if and only if $b/c \gt k$.

**IM.** The focal player competes as well. The parent and its competitor are both drawn from the $k+1$ players around the focal one, so the competitor sits at the end of zero, one or two steps with weights $1$, $2k$ and $k^2$:

$$
2k\thinspace(W_0-W_1) + k^{2}\thinspace(W_0-W_2) = \frac{k-2}{k-1}\bigl(-2kc + kb - k^{2}c\bigr) > 0
\quad\Longleftrightarrow\quad \frac bc > k+2 .
$$

| Rule | Who competes with a cooperator? | Condition |
|---|---|---|
| BD | neighbours (one step) | never |
| DB | neighbours of neighbours (two steps) | $b/c \gt k$ |
| IM | a mixture of both | $b/c \gt k+2$ |

The message of the table: clustering alone does not help, because in a cluster the benefits go to the same individuals who compete for space. Cooperation needs a scale of interaction that is smaller than the scale of competition.

![Critical benefit-to-cost ratios on regular graphs](../figures/fig02_regular_graphs.png)

**Figure 2.** (a) Critical ratio for cooperation. For a population of 60 the exact values on random regular graphs (dots) lie on the finite-size formula of Section 2.4 (dashed). (b) Mutation raises the critical ratio (Chapter 03); lines: infinite tree, dots: random regular graphs with 600 nodes. (c) Networks in which a share $p$ of the edges is one-way (Chapter 03): the critical ratio is lowest at intermediate $p$.

## 2.4 Finite graphs

On a finite graph relatives meet again through cycles, and the population average is not zero. The exact condition for a vertex-transitive graph under DB updating (paper 18; derived in Module 01) is

$$
\frac bc > \frac{N-2}{N/k-2} .
$$

For $N = 60$ and $k = 10$ this is $14.5$, not $10$. The exact solution on random regular graphs gives the same value up to rounding (Figure 2a). When $N \le 2k$ no benefit is large enough: a graph in which everybody is connected to half of the population is almost well-mixed.

## 2.5 All two-strategy games: the structure coefficient

Take a general game with payoffs $R, S, T, P$. Tarnita et al. (2009) proved that for weak selection every structured population is described by a single number $\sigma$: the first strategy is favoured over the second if and only if

$$
\sigma R + S > T + \sigma P .
$$

In a well-mixed population $\sigma = 1$ (exactly $1-2/N$), and the condition is risk dominance. Structure that lets equal players meet more often has $\sigma \gt 1$. For the donation game the condition becomes

$$
\frac bc > \frac{\sigma+1}{\sigma-1},
$$

and with the results of Section 2.3 we can read off

| Rule | $\sigma$ for large $N$ | $\sigma$ for finite $N$ |
|---|---|---|
| DB | $(k+1)/(k-1)$ | $\bigl((k+1)N-4k\bigr)/\bigl((k-1)N\bigr)$ |
| BD | $1$ | $1-2/N$ |
| IM | $(k+3)/(k+1)$ | |

**Check.** Section 2.4 with $\sigma = (x+1)/(x-1)$ and $x = (N-2)/(N/k-2)$ gives the finite-size entry for DB. As an independent test we computed $\sigma$ from exact fixation probabilities on all $2^8$ states: the cycle of eight nodes gives $2.000$ (formula $2$) and the cube $1.250$ (formula $5/4$) under DB, and both give $0.750$ under BD.

**Worked example (Stag Hunt).** Let $R=4$, $S=0$, $T=3$, $P=2$. In a large well-mixed population $R+S = 4 \lt T+P = 5$, so the safe strategy is favoured. On a graph with $k=4$ and DB updating $\sigma = 5/3$, and $\sigma R+S = 6.67 \gt T+\sigma P = 6.33$: the same game now favours the efficient strategy.

## 2.6 The replicator equation on graphs

Pair approximation describes a population by the frequency $x$ of a strategy and the frequency of neighbouring pairs. Under weak selection the pairs reach their balance quickly, and only $x$ evolves slowly. Ohtsuki & Nowak (2006) showed that the result has the form of a replicator equation with a changed payoff matrix $A + M$. For two strategies only the off-diagonal entries change, $S \to S + H$ and $T \to T - H$, with

| Rule | $H$ |
|---|---|
| DB | $\dfrac{(k+1)R+S-T-(k+1)P}{(k+1)(k-2)}$ |
| BD, and pairwise comparison | $\dfrac{R+S-T-P}{k-2}$ |
| IM | $\dfrac{(k+3)R+3S-3T-(k+3)P}{(k+3)(k-2)}$ |

This is the term $H$ used for network reciprocity in Module 07. The matrix $M$ is antisymmetric: what one strategy gains at the boundary between clusters the other loses. The function `graph_payoff_shift` implements it for any number of strategies, and the tests confirm for random games that $A+M$ is risk dominant exactly when $\sigma R+S \gt T+\sigma P$.

**Worked example (Snowdrift).** With $R=1$, $S=1-r$, $T=1+r$, $P=0$ the well-mixed population settles at $x^\ast = 1-r$. For pairwise comparison $H = (1-2r)/(k-2)$, hence on a graph

$$
x^\ast = 1-r+\frac{1-2r}{k-2} .
$$

Structure helps cooperators when $r \lt 1/2$ and *hurts* them when $r \gt 1/2$. For $k=4$ this is $x^\ast = 1.5-2r$: cooperation is complete for $r \lt 1/4$ and disappears for $r \gt 3/4$. Chapter 04 compares this line with simulations on a lattice.

## 2.7 Unequal players

So far all cooperators had the same $b$ and $c$. McAvoy & Hauert (2015, paper 17) studied two kinds of inequality on large regular networks under weak selection.

- **Differences between places.** The payoff matrix depends on the locations $i$ and $j$. For DB, BD, imitation and pairwise comparison the dynamics are those of a symmetric game with the *average* matrix over all edges. Rich and poor places do not change the condition, only the averages count.
- **Differences between persons.** Under cultural updating a person copies the strategy of a neighbour but keeps her own abilities, so abilities behave like places. If player $i$ has the benefit $b_i$ and the cost $c_i$, cooperation spreads under imitation if and only if

$$
\sum_i b_i > (k+2)\sum_i c_i .
$$

- Under genetic updating the offspring inherits both. Then cooperators of different quality are different strategies that compete with each other, and the condition for one type depends on how common the others are. Under BD updating a type of cooperator increases if its cost is below the average cost paid in the population.

The averaging rule holds for weak selection only. The paper shows a case with stronger selection in which mixed costs give a different result from the average of the two pure cases.

## 2.8 Where weak selection ends

The conditions of this chapter compare fixation probabilities in the limit $\delta\to0$. They are exact there, and they have three limits that are easy to forget.

1. **They say who is favoured, not how much cooperation there is.** Close to neutrality both strategies fix with probability near $1/N$.
2. **Strong selection can reverse them.** Pairwise comparison behaves like BD under weak selection, so cooperation should always lose on regular graphs. With strong selection the same rule lets cooperators survive on a lattice (Chapter 04), because the borders of clusters become sharp.
3. **Regular graphs are special.** With unequal degrees the averages over places no longer factorise. Chapter 03 gives the general condition.

## Key takeaways

- Similarity decays as $(k-1)^{-m}$ with distance on large regular graphs.
- The update rule decides who competes with whom: one step (BD: never), two steps (DB: $b/c\gt k$), or both (IM: $b/c \gt k+2$).
- One structure coefficient $\sigma$ describes any $2\times2$ game under weak selection; the replicator equation on graphs is an ordinary replicator equation with $S+H$ and $T-H$.
- Structure can hurt cooperation, as in the Snowdrift game with costly cooperation, and it does nothing for the donation game when $N \le 2k$.

**Code.** `pair.structure_coefficient`, `pair.critical_ratio_from_sigma`, `pair.graph_payoff_shift` in `src/spatial/`. **Tests.** Structure coefficients from exact Markov chains, the three rules, and the agreement of the replicator equation on graphs with $\sigma$ for random games.
