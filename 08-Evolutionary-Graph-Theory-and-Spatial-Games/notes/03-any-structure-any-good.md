# 03 · Any Structure, Any Social Good

**Goal.** Leave regular graphs behind. We derive one condition for weak selection that covers arbitrary networks, one-way relationships and arbitrary social goods, check it against exact chains, and use it to answer three questions: what do hubs do, do one-way relationships hurt, and how does mutation change the picture?

## 3.1 The general condition

**Who gives what.** A producer at node $l$ gives the benefit $b\thinspace\beta_{lk}$ to node $k$ and pays the total cost $c\thinspace\gamma_l$. Other players give nothing and pay nothing. All payoffs are added up. The donation game with averaged payoffs of Chapter 02 is the special case $\beta_{lk} = w_{lk}/w_k$ and $\gamma_l = 1$.

**Who replaces whom.** Death-birth updating: a random player $i$ dies, and $j$ fills the vacancy with probability $p_{ij}F_j/\sum_k p_{ik}F_k$, where $F_j = 1+\delta\thinspace f_j$ and $f_j$ is the payoff of $j$. The matrix $p_{ij}$ may be asymmetric, so that $i$ can copy $j$ although $j$ never copies $i$.

**Step 1: reproductive values.** Without selection a type that starts at node $i$ takes over with probability $\pi_i$, the solution of $\pi = \pi p$ with $\sum_i\pi_i = 1$. On undirected graphs $\pi_i$ is proportional to the degree.

**Step 2: similarity.** Let $\tau_{ij}$ be the expected meeting time of two ancestral lines that start at $i$ and $j$ (Module 01, Section 9.8):

```math
\tau_{ij} = 1 + \tfrac12\sum_k\bigl(p_{ik}\tau_{kj} + p_{jk}\tau_{ik}\bigr) \quad (i\ne j), \qquad \tau_{ii} = 0 .
```

Players with a small $\tau_{ij}$ are likely to be alike.

**Step 3: first order in** $\delta$. To first order, $j$ fills the vacancy at $i$ with probability $p_{ij}\bigl[1+\delta(f_j-\sum_k p_{ik}f_k)\bigr]$. The expected change of the share of producers, weighted by reproductive values, is therefore proportional to

$$
\sum_i\pi_i\sum_j p_{ij}\Bigl(U_{jj} - \sum_k p_{ik}U_{jk}\Bigr),
$$

$$
U_{jk} = c\thinspace\tau_{jk}\gamma_k - b\sum_l\tau_{jl}\beta_{lk} .
$$

Here $U_{jk}$ is, up to a constant that cancels, the payoff of $k$ given that $j$ is a producer: the cost counts if $k$ is similar to $j$, and a donation from $l$ counts if $l$ is similar to $j$. In words: **a producer next to a vacancy must do better than a random competitor for the same vacancy.** Producers are favoured, $\rho_A \gt \rho_B$, if and only if the sum is positive. It is linear in $b$ and $c$, so it defines a critical ratio $(b/c)^\ast$.

McAvoy, Allen & Nowak (2020, paper 20) prove such a condition for a very general class of update rules; Allen et al. (2017, paper 18) treat the averaged donation game, and Su, Allen & Plotkin (2022, paper 22) treat directed graphs. The function `critical_ratio(P, B, C)` implements the death-birth case for all of them.

**Check.** We compared the formula with exact fixation probabilities (all $2^7$ states) on random graphs with seven nodes, at $\delta = 10^{-4}$:

| Graph and good | Formula | Exact chain |
|---|---|---|
| random graph 1, benefit and cost per neighbour | 5.356 | 5.357 |
| random graph 1, benefit and cost fixed | 2.520 | 2.520 |
| random graph 2, half of the edges one-way, downstream | 24.96 | 24.97 |
| random graph 2, half of the edges one-way, upstream | 18.38 | 18.38 |

Section 3.4 explains the last two rows. The linear system has $N(N-1)/2$ unknowns. We solve it iteratively, which takes about a second for 300 nodes.

## 3.2 Social goods on unequal networks (paper 20)

On a regular graph it does not matter whether a cooperator pays once or once per neighbour, because all have the same number of neighbours. On other networks it matters a lot. Paper 20 distinguishes

| Good | Benefit | Cost | Example |
|---|---|---|---|
| pp | $b$ to every neighbour | $c$ per neighbour | helping each friend separately |
| ff | $b$ divided among the neighbours | $c$ once | donating a fixed sum |
| pf | $b$ to every neighbour | $c$ once | open-source software, information |

**When does production create wealth?** If everybody produces, the sum of all payoffs is positive for pp and ff goods when $b \gt c$. A pf good creates wealth already when $b/c$ exceeds one over the mean degree.

**When does it evolve?** Figure 3a shows critical ratios on 100 scale-free networks (100 nodes, mean degree near 4). The medians are $4.89$ for pp, $1.84$ for ff and $0.68$ for pf goods. On networks with hubs, goods with a fixed cost spread much more easily.

![Social goods on heterogeneous networks](../figures/fig03_social_goods.png)

**Figure 3.** (a) Critical ratio of three kinds of social goods on 100 scale-free networks; black bars are medians. (b) Payoffs on two joined stars with ten leaves each when everybody produces, at 1.2 times the critical ratio. (c) The critical ratio on two joined stars falls with the number of leaves. For fixed goods it falls far below one.

**Selection can favour a waste of wealth.** Join two stars at their hubs. With ten leaves each, the critical ratio of an ff good is $0.461$ (Figure 3c). Producers win although every unit of benefit costs more than two units. The payoffs show how this is possible (Figure 3b, $b/c = 0.55$): the two hubs earn $4.58$ each, and the twenty leaves *lose* $0.95$ each. The total is negative. The hubs are the ones who are imitated, and their neighbours pay for it.

McAvoy et al. call a state in which the poorest are worse off than without any production **harmful prosociality**. They show that heterogeneous networks strongly promote producers and at the same time create large inequality. For pp goods the first effect is milder: the critical ratio stays above one.

**The rich club.** Let $m$ members form a complete graph and connect each of them to all of $n$ poor players, who have no other links. For $n\to\infty$ paper 20 (Figure 4) gives the critical ratios under death-birth updating

$$
\mathrm{ff}:\ \frac{4m(2m-1)}{m-1}, \qquad \mathrm{pf}:\ -\frac{4(2m-1)}{3(m-1)}, \qquad \mathrm{pp}:\ -\infty .
$$

Our solver approaches these limits: for $m=2$ and $n=400$ it gives $24.8$ (limit $24$), $-3.97$ (limit $-4$) and $-537$. A negative critical ratio means that no benefit is large enough, and that selection can even favour spite. The same club helps producers under other update rules, so the rule matters again.

One general fact is worth remembering: whether a structure can support a good at all depends only on how the *benefits* are distributed. The costs change the size of the critical ratio but not its sign.

## 3.3 What makes a structure good for cooperation?

The condition of Section 3.1 suggests a simple reading: help should flow between players who are similar, and competition should take place between players who are not. This favours

- few neighbours per player (large similarity between neighbours);
- hubs that are connected to each other. A single star can never support the averaged donation game (Module 01), two joined stars can;
- pairwise ties that are strong compared with the rest of the network (paper 18);
- goods with a fixed cost, which hubs can produce cheaply.

## 3.4 One-way relationships (paper 22)

Real relationships are often one-way: one person can help another who cannot return the favour, and people copy strangers who do not know them. Su, Allen & Plotkin (2022, paper 22) let donations flow along the edges of a directed network. Strategies spread in one of two ways:

- **downstream**, along the donation: I copy those who help me. This resembles generalised reciprocity;
- **upstream**, against it: I copy those whom I help when I see them helping somebody else. This resembles indirect reciprocity.

One would expect one-way edges to destroy cooperation, since nobody can pay back directly. The paper finds the opposite. On a random $k$-regular network with a share $p$ of one-way edges and large $k$ and $N$, the condition is, for both cases,

$$
\frac bc > \frac{(2-p)^{2}}{4-3p}\thinspace k .
$$

At $p=0$ and $p=1$ this is $k$. It has a minimum of $8k/9$ at $p = 2/3$: **an intermediate share of one-way relationships is best.** One-way edges raise the similarity between neighbours, while two-way edges are needed to return the benefit.

Figure 2c in Chapter 02 shows our exact solutions for $k=10$ and $N=300$. The minimum lies at intermediate $p$ in both cases. The curves lie above the formula because $k$ and $N$ are finite, most clearly for upstream spreading.

**Strictly one-way networks: a closer look.** For $p=1$ every player has $d = k/2$ donors and $d$ receivers. The paper gives $b/c \gt k-1$ (downstream) and $b/c \gt k(k-1)/(k-2)$ (upstream) for large $N$. Our solver converges to slightly larger values, so we derived the limit directly. This is our own calculation.

*Similarity along an edge.* Let $l$ be a donor of $j$, and let players copy their donors. Trace the last change in the pair. If $j$ changed last (probability $1/2$), it copied $l$ with probability $1/d$; otherwise it copied another donor of its own. On a large one-way network two donors of the same player have no recent common ancestor, because ancestral lines run away from $j$ and never meet again. If $l$ changed last, it copied a donor two steps upstream of $j$. With $\lambda_m$ for the similarity over $m$ edges in one direction,

$$
\lambda_m = \frac12\cdot\frac1d\lambda_{m-1} + \frac12\lambda_{m+1}
\quad\Longrightarrow\quad \lambda_m = \lambda^{m}, \qquad \lambda = 1-\sqrt{1-1/d} .
$$

*Downstream.* A producer next to a vacancy earns $-cd + bd\lambda$. Its competitor is another donor of the same player, who is unrelated to it. So the producer must simply have a positive payoff:

$$
\frac bc > \frac1\lambda .
$$

*Upstream.* Now the competitors for a vacancy at $i$ are receivers of $i$. Both receive from $i$, which cancels one of the $d$ benefits, and

$$
\frac bc > \frac{1}{\lambda\thinspace(1-1/d)} .
$$

| $k$ | Case | Solver, $N=250$ | $N = 500$ | $N=1000$ | Our limit | Formula in the paper |
|---|---|---|---|---|---|---|
| 4 | downstream | 3.500 | 3.454 | 3.435 | 3.414 | 3 |
| 4 | upstream | 7.053 | 6.938 | 6.879 | 6.828 | 6 |
| 6 | downstream | 5.672 | 5.562 | 5.504 | 5.449 | 5 |
| 6 | upstream | 8.542 | 8.381 | 8.296 | 8.174 | 7.5 |

The formulas of the paper are recovered if one sets $\lambda = 1/(k-1)$, the value of pair approximation, which treats two donors of the same player as if they were similar. The difference tends to $1/2$ for large $k$. It does not change any conclusion of the paper, but it is a useful example of an approximation that is exact for two-way trees and slightly off for one-way networks.

**Where to place one-way edges.** The paper also identifies two motifs that help: three-person cycles $i\to j\to l\to i$ for downstream spreading, and pairs of edges that point to the same node for upstream spreading. Turning edges around to create these motifs can lower the critical ratio by orders of magnitude.

## 3.5 Mutation on graphs (paper 13)

So far mutants appeared once and then disappeared or took over. Allen et al. (2012, paper 13) let every offspring mutate with probability $u$ to a random strategy. Now both strategies are always present, and cooperation is favoured if its long-run average share exceeds $1/2$.

**Identity by descent.** Two players are identical by descent if no mutation occurred since their last common ancestor. Let $q_m$ be the probability of identity for the two ends of an $m$-step random walk on a vertex-transitive graph. For different nodes the last event was a birth without mutation, so

```math
q_{ij} = \frac{1-u}{2}\sum_k\bigl(p_{ik}q_{kj} + p_{jk}q_{ik}\bigr), \qquad q_{ii} = 1 .
```

Averaging over neighbours, and over the ends of two-step walks that do not return to the start (they return with probability $1/k$), gives

$$
q_1 = (1-u)\thinspace q_2, \qquad q_2-\frac1k = (1-u)\Bigl(q_3-\frac{q_1}{k}\Bigr) .
$$

**Condition.** Under DB updating competitors are two steps apart, exactly as in Chapter 02:

$$
-c\thinspace(1-q_2) + b\thinspace(q_1-q_3) > 0
\quad\Longleftrightarrow\quad \frac bc > \frac{1-q_2}{q_1-q_3} .
$$

One number, the identity $q_1$ of neighbours, determines everything. For small graphs we solve the linear system. On an infinite tree $q_m = \lambda^m$ with $\lambda = (1-u)\bigl[1/k+(k-1)\lambda^2/k\bigr]$, a quadratic equation. Some values:

| $u$ | 0 | 0.01 | 0.05 | 0.1 | 0.2 | 0.5 |
|---|---|---|---|---|---|---|
| $(b/c)^\ast$, $k=3$ | 3 | 3.09 | 3.42 | 3.82 | 4.66 | 8.47 |
| $(b/c)^\ast$, $k=4$ | 4 | 4.08 | 4.40 | 4.82 | 5.74 | 10.14 |
| $(b/c)^\ast$, $k=6$ | 6 | 6.09 | 6.47 | 6.97 | 8.11 | 13.88 |

**Mutation makes cooperation harder**, because it breaks up clusters of relatives. We checked the condition against the exact stationary distribution on all $2^8$ states: for the cube at $u = 0.1$ the formula gives $10.000$ and the chain $10.001$. Under BD updating the critical ratio is negative for every $u$ that we tried, in agreement with the paper: cooperation is never favoured.

## 3.6 What is exact here, and what is not

| Statement | Status |
|---|---|
| Condition of Section 3.1 | exact for weak selection, any finite graph |
| Rules $k$ and $k+2$, mixed one-way networks | limits for large graphs, pair approximation |
| Limit for strictly one-way networks | our derivation for large random networks, confirmed numerically to about 1% |
| Results at strong selection | not covered: use simulation (Chapters 04 and 05) |

## Key takeaways

- One linear condition decides whether producers of any social good are favoured on any network, for weak selection.
- Hubs help producers and create inequality. For goods with a fixed cost, production can evolve although it destroys wealth.
- A moderate share of one-way relationships lowers the critical ratio; it is lowest near $p = 2/3$.
- Mutation raises the critical ratio; identity by descent between neighbours is the only quantity needed.

**Code.** `weak.critical_ratio`, `weak.social_good`, `weak.directed_critical_ratio`, `weak.one_way_limits`, `weak.identity_by_descent`, `weak.tree_identity` in `src/spatial/`. **Tests.** Agreement with exact chains for three goods, for directed graphs and for mutation; the limits of the rich club; harmful prosociality on two joined stars.
