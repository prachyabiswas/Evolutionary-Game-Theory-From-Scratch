# 01 · Selection on Graphs

**Goal.** Put a population on a graph and ask one question: does the structure help or hurt a better mutant? We prove the isothermal theorem, derive why a star squares the advantage of a mutant, show that the same star nearly removes selection when the update rule is reversed, and classify every small graph exactly.

## 1.1 The model

Module 06 studied well-mixed populations: anybody can replace anybody. On a graph, an individual can only replace its neighbours.

- $N$ individuals sit on the nodes of a connected graph with edge weights $w_{ij}$ (here $0$ or $1$).
- $p_{ij} = w_{ij}/\sum_k w_{ik}$ is the probability that a random step from $i$ goes to $j$.
- Residents have fitness $1$ and mutants fitness $r$. There is no game yet, so $r$ is constant.

One mutant appears at a random node. Without further mutation it finally takes over or disappears. The quantity of interest is its **fixation probability** $\rho(r)$.

**Two update rules.** Each step consists of one birth and one death. The order matters, and so does the event on which selection acts. Following Hindersin & Traulsen (2015, paper 16) we write the event under selection with a capital letter:

| Rule | Step 1 | Step 2 |
|---|---|---|
| Birth-death (**Bd**) | a parent is chosen from the whole population in proportion to fitness | its offspring replaces a random neighbour |
| death-Birth (**dB**) | a random individual dies | its neighbours compete for the empty node in proportion to fitness |

Under Bd competition is global, under dB it is local. This small difference decides almost everything below.

## 1.2 When does structure not matter? The isothermal theorem

Take the Bd rule and let $S$ be the set of nodes that are occupied by mutants. Let $F$ be the total fitness. The number of mutants goes up when a mutant parent replaces a resident neighbour, and down in the opposite case:

$$
T^{+}(S) = \frac{r}{F}\sum_{i\in S}\sum_{j\notin S} p_{ij}, \qquad
T^{-}(S) = \frac{1}{F}\sum_{i\notin S}\sum_{j\in S} p_{ij} .
$$

Call $T_j = \sum_i p_{ij}$ the **temperature** of node $j$: how often it is replaced when all are equal. The two double sums can be written as

$$
\sum_{i\in S}\sum_{j\notin S} p_{ij} = \lvert S\rvert - \sum_{i,j\in S}p_{ij}, \qquad
\sum_{i\notin S}\sum_{j\in S} p_{ij} = \sum_{j\in S}T_j - \sum_{i,j\in S}p_{ij},
$$

because the rows of $p$ sum to one and the columns sum to $T_j$. They are equal for every set $S$ exactly when $T_j = 1$ for all nodes. In that case

$$
\frac{T^{+}(S)}{T^{-}(S)} = r \quad\text{in every state},
$$

which is the ratio of the ordinary Moran process. The number of mutants then performs the same biased walk, and by the calculation of Module 06

$$
\rho(r) = \frac{1-1/r}{1-1/r^{N}} .
$$

This is the **isothermal theorem** (Lieberman et al. 2005): under Bd updating, a graph has the fixation probabilities of the well-mixed population for all $r$ if and only if all nodes have the same temperature. For an unweighted graph $T_j = \sum_{i\sim j}1/k_i$, so every regular graph is isothermal: cycles, lattices and complete graphs all give the same answer. The open circles in Figure 1a show this for a cycle.

Two warnings. First, the theorem is about fixation *probabilities*; the time to fixation is much longer on a cycle than in a well-mixed population. Second, it holds for Bd, not for dB, as the orange curve in Figure 1a shows.

![Fixation probabilities on a star and classification of all small graphs](../figures/fig01_amplifiers.png)

**Figure 1.** (a) Exact fixation probability of one mutant of fitness $r$ in a population of 10. Under birth-death updating the star amplifies selection, and the cycle equals the Moran process. Under death-birth updating both suppress selection. (b) All connected graphs with 4 to 7 nodes (up to isomorphism), compared with the well-mixed population of the same size and update rule. Under Bd most are amplifiers, under dB nearly all are suppressors.

## 1.3 The star amplifies selection under birth-death updating

A star has one hub and $n = N-1$ leaves. The temperatures are very uneven: the hub is replaced by every leaf that reproduces, while a leaf is replaced only when the hub reproduces and picks it. The hub is hot, the leaves are cold.

Let $i$ be the number of mutant leaves. The relevant rates, up to the common factor $1/F$, are

| Event | Hub is a mutant | Hub is a resident |
|---|---|---|
| hub replaces a leaf of the other type | $i\to i+1$ at rate $r(n-i)/n$ | $i\to i-1$ at rate $i/n$ |
| hub changes its type | rate $n-i$ | rate $r i$ |

For large $n$ the hub changes its type at a rate of order $n$, while the number of mutant leaves changes at a rate of order $1$. The hub therefore reaches its own balance for every value of $i$: it is a mutant for a share of the time

$$
h = \frac{r i}{r i + n - i} .
$$

The leaves then see averaged rates, and their ratio is

$$
\frac{\text{up}}{\text{down}} = \frac{h\thinspace r (n-i)/n}{(1-h)\thinspace i/n} = \frac{r i\cdot r(n-i)}{(n-i)\cdot i} = r^{2} .
$$

A mutant must win twice, once to occupy the hub and once to return to a leaf, and each time it has the advantage $r$. A large star behaves like a Moran process with fitness $r^2$ (Lieberman et al. 2005). For advantageous mutants the fixation probability rises, for harmful ones it falls. Such a graph is called an **amplifier of selection**; a graph with the opposite effect is a **suppressor**.

The function `star_fixation` solves the exact chain on the states (type of the hub, number of mutant leaves). For $r = 1.1$:

| Leaves | star, Bd | Moran with $r^2$ | Moran with $r$ |
|---|---|---|---|
| 10 | 0.1769 | 0.1979 | 0.1400 |
| 100 | 0.1703 | 0.1736 | 0.0909 |
| 1000 | 0.1732 | 0.1736 | 0.0909 |

## 1.4 The same star removes selection under death-birth updating

Now let a random individual die first. All leaves have a single neighbour, the hub. When a leaf dies it takes the type of the hub, whatever the fitness of the hub is. Selection acts only when the hub dies, which happens once in about $N$ steps. The following short calculation is our own; it shows how little selection remains.

**Step 1: between two deaths of the hub.** Measure time so that each node dies at rate $1$. The hub lives for an exponential time $t$ with mean $1$. During this time each leaf dies with probability $U = 1-e^{-t}$, which is uniformly distributed on $(0,1)$. Hence the share $x$ of mutant leaves jumps to $x + U(1-x)$ under a mutant hub, and to $x(1-U)$ under a resident hub.

**Step 2: the death of the hub.** The new hub is a mutant with probability $rx/(rx+1-x)$. Let $h(x)$ be the fixation probability just before the hub is replaced, with $G(x) = \int_0^x h$ and $I = G(1)$. Averaging over the uniform $U$ gives

$$
(rx+1-x)\thinspace G'(x) = \frac{rx}{1-x}\bigl(I-G(x)\bigr) + \frac{1-x}{x}\thinspace G(x) .
$$

**Step 3: solution.** This is a linear first-order equation. The solution with $h(0)=0$ and $h(1)=1$ is

$$
G(x) = I\thinspace\frac{r x^{2}}{1+(r-1)x}, \qquad I = \frac{r}{1+r} .
$$

Check: $G'(0)=0$, and $G'(1) = I(1+r)/r = 1$.

**Step 4: one mutant.** If the mutant starts at the hub, the first interval brings the share of mutant leaves from $0$ to $U$, so it fixes with probability $\int_0^1 h = I = r/(1+r)$. If it starts at a leaf, it must be picked by the empty hub before it dies itself. These events have the rates $r/n$ and $1$, so the probability is $(r/n)\thinspace I$. The average over all $N$ starting nodes is

$$
\rho = \frac{1}{N}\Bigl(I + n\cdot\frac{r}{n}I\Bigr) = \frac{(1+r)\thinspace I}{N} = \frac{r}{N} .
$$

On a large star with death-birth updating, a mutant that is twice as fit as the residents fixes with probability $2/N$ instead of about $1/2$. The exact chain confirms it: for 1000 leaves $N\rho = 1.0998$ at $r=1.1$ and $1.996$ at $r = 2$. The best amplifier for one rule is an extreme suppressor for the other.

## 1.5 Is the star special? All small graphs

Hindersin & Traulsen (2015, paper 16) asked how common amplifiers are. They computed exact fixation probabilities on random graphs and found that almost all undirected random graphs are amplifiers of selection for Bd updating, and that almost all of the same graphs are suppressors for dB updating.

We repeated the question for *every* connected graph with up to seven nodes. For each graph the program solves the linear system for the fixation probabilities on all $2^N$ states and compares the result with the complete graph of the same size and the same update rule, at $r = 1.1$ and $r = 1/1.1$:

| $N$ | Graphs | Bd: amplifier / equivalent / neither / suppressor | dB: amplifier / equivalent / neither / suppressor |
|---|---|---|---|
| 4 | 6 | 4 / 2 / 0 / 0 | 0 / 1 / 1 / 4 |
| 5 | 21 | 18 / 2 / 0 / 1 | 0 / 1 / 1 / 19 |
| 6 | 112 | 100 / 5 / 0 / 7 | 0 / 1 / 4 / 107 |
| 7 | 853 | 792 / 4 / 4 / 53 | 0 / 1 / 3 / 849 |

The equivalent graphs under Bd are exactly the regular ones, as the isothermal theorem demands. Under dB only the complete graph is equivalent to itself, and no amplifier appears at all.

**Why?** Under Bd selection acts on birth, and nodes of low degree are cold. A successful type survives in the cold nodes and is sent out again by the hubs, so more steps are under selection. Under dB many deaths are followed by a competition among few neighbours; a leaf has only one neighbour and therefore no competition at all. Local competition wastes part of the advantage.

## 1.6 What this means for games

- The word "structure" has no effect of its own. It acts only together with an update rule. A statement such as "networks help the better type" is incomplete without the rule.
- For games the fitness depends on the neighbours, which adds a second effect: types that spread locally also interact locally. This is the subject of the next chapters.
- The same warning returns there: under death-birth updating a graph can support cooperation, under birth-death updating it cannot.

## Key takeaways

- Under Bd updating, graphs with equal temperatures have the fixation probability of the Moran process (isothermal theorem). All regular graphs belong to this class.
- A large star acts like fitness $r^2$ under Bd and gives only $\rho = r/N$ under dB.
- Of the 853 connected graphs with seven nodes, most amplify selection under Bd and nearly all suppress it under dB, in agreement with the random graphs of paper 16.
- The update rule is part of the model. Report it, and test at least two rules.

**Code.** `exact.fixation`, `exact.mean_fixation`, `exact.star_fixation`, `exact.classify_graph` and `networks.connected_graphs` in `src/spatial/`. **Tests.** The isothermal theorem on three graphs, the star under both rules, and the classification of all 112 graphs with six nodes are checked in `tests/test_spatial.py`.
