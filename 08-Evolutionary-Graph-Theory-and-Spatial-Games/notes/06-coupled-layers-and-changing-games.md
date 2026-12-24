# 06 · Coupled Layers and Changing Games

**Goal.** People live in several networks at once, and their actions change the games they play. We couple two lattices in a simulation, reproduce an exact result for two coupled rings, and derive in two lines how transitions between games lower the critical benefit.

## 6.1 Two networks, one success

A person has colleagues and friends. Success at work can raise her influence among friends, although the two groups never play with each other. Wang et al. (2015, paper 4) review such **multilayer** models. In most of them strategies spread only within a layer, and the layers are coupled through the **utility** that decides who is imitated.

Let player $x$ in layer 1 have a partner $x'$ in layer 2 (possibly the same person). With payoffs $\Pi$ and a coupling strength $\alpha$,

$$
U_x = (1-\alpha)\thinspace\Pi_x + \alpha\thinspace\Pi_{x'} .
$$

At $\alpha=0$ the layers are independent, at $\alpha=1/2$ both payoffs count equally.

**What should we expect?** Coupling makes a player's success depend on something its neighbours cannot see. One could guess that this blurs selection and hurts cooperators. The simulation shows the opposite.

![Coupled lattices and cyclic dominance](../figures/fig06_layers_and_cycles.png)

**Figure 6.** (a) Two coupled lattices of 10,000 players each ($R=1$, $S=P=0$, Fermi rule, $K=0.1$). Coupling extends the range of temptation in which cooperators survive. If the partners are drawn anew in every sweep, the coupling remains but the advantage is mostly lost (dashed). (b) Three species in cyclic competition on a lattice of 25,600 sites (Chapter 07). (c) Rewiring a share of the links makes the whole population oscillate; the curves show the standard deviation of one density over time.

| Coupling | Cooperators survive up to about | Share of cooperators at $T=1.05$ |
|---|---|---|
| none ($\alpha=0$) | $T = 1.03$ | 0 |
| $\alpha=0.25$ | $T = 1.08$ | 0.47 |
| $\alpha=0.5$ | $T = 1.155$ | 0.62 |
| $\alpha=0.5$, partners shuffled | $T = 1.07$ | 0.15 |

The range of temptation in which cooperators survive becomes five times as wide (Figure 6a).

**The mechanism.** Wang, Szolnoki & Perc (2013, paper 15) studied the same question for the public goods game, with a utility that also contains the payoffs of the neighbours in both networks. They found that coupling keeps cooperation alive under very unfavourable conditions, and they traced it to **interdependent network reciprocity**: clusters of cooperators form at the *same places* in both layers. A cooperator inside such a double cluster has high payoffs in both layers and is copied in both. A defector at its border can exploit one layer, but its partner in the other layer does not benefit.

The authors tested this idea by destroying the coordination: if strategies in one network are constantly mixed, cooperation breaks down in both. Our shuffled partners are a milder version of this test, with the same result. The gain comes from the coordination between layers, not from the coupling as such.

**More is not always better.** According to the review (paper 4), the best cooperation is reached when only a part of the players has a link to the other layer, and a strong bias in the utility can lead to different levels of cooperation in two identical layers.

## 6.2 An exact result for weak selection (paper 21)

Su, McAvoy, Mori & Plotkin (2022, paper 21) solved the coupled problem for weak selection and any pair of networks. Every person has one node in each layer, plays a donation game with averaged payoffs in both, and may use different strategies in the two layers. Success is the sum of both payoffs. In each time step one random player per layer copies a neighbour (death-birth updating).

The condition for cooperation in layer 1 has the same form as in Chapter 03: a cooperative neighbour of a vacancy must do better than a random competitor. Now payoffs from both layers count, so similarity is needed not only within a layer but also *between* layers:

$$
b_1(\theta_1-\theta_3) + b_2(\phi_{0,1}-\phi_{2,1}) > c\thinspace(\theta_0-\theta_2) + c\thinspace(\phi_{0,0}-\phi_{2,0}) .
$$

Here $\theta_n$ is the probability, relative to neutral drift, that both ends of an $n$-step walk in layer 1 cooperate, and $\phi_{n,m}$ the same for a walk of $n$ steps in layer 1 followed by $m$ steps in layer 2. All of them follow from linear equations, which `two_layer_condition` solves.

**Reproduction.** Take two rings of ten people who have the same neighbours in both layers. Initially one person cooperates in layer 1 and a direct neighbour of hers cooperates in layer 2. The paper reports that the critical ratio in layer 1 falls from $8/3$ without coupling to $1.74$ when $b_2/c = 10$. Our solver gives $2.6667$ and $1.7446$.

**The starting positions matter.** We varied the distance $d$ between the two first cooperators, again with $b_2/c=10$:

| Distance $d$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Critical $b_1/c$ | 1.94 | 1.74 | 2.43 | 3.29 | 3.27 | 3.27 |

A cooperator in the other layer helps if it is close. If it sits on the opposite side of the ring, it supports the *competitors* of the first cooperator, and the coupling raises the critical ratio above $8/3$. The weak-selection theory thus confirms the lesson of the simulations: coupling helps when the layers are coordinated.

The paper also contains a surprising existence result. There are networks, such as the star, on which cooperation can never be favoured. If two of them are coupled in the right way, cooperation can be favoured in both.

## 6.3 Games that change with behaviour (paper 19)

Overgrazing destroys the pasture, and restraint restores it. Su et al. (2019, paper 19) let every pair of neighbours play one of two donation games with benefits $b_1 \gt b_2$. **Only mutual cooperation leads to the better game 1**; after any other outcome the pair plays game 2.

**Derivation in two lines.** In a graph with slow strategy change, every pair soon plays the game that belongs to its actions. Two cooperators play game 1 and earn $b_1-c$. A mixed pair plays game 2, where the cooperator gets $-c$ and the defector $b_2$. The pair therefore plays the effective game

$$
R = b_1-c, \qquad S = -c, \qquad T = b_2, \qquad P = 0,
$$

and the rule $\sigma R+S \gt T+\sigma P$ of Section 2.5 with $\sigma = (k+1)/(k-1)$ gives, writing $\Delta b = b_1-b_2$,

$$
\frac{b_1}{c} > k - \frac{k-1}{2}\thinspace\frac{\Delta b}{c} .
$$

This is the condition of the paper. The first term is the known rule; the second is the gain from transitions. It grows with the number of neighbours:

| $k$ | $\Delta b/c$ | Critical $b_1/c$ |
|---|---|---|
| 4 | 0 | 4 |
| 4 | 0.9 | 2.65 |
| 10 | 1 | 5.5 |
| 100 | 1 | 50.5 |

A small difference between two games halves the critical ratio in a dense population. The same recipe with $\sigma=1$ gives the result for birth-death updating and pairwise comparison: cooperation is favoured if

$$
\Delta b > 2c .
$$

The benefits themselves do not matter, only their difference. This is remarkable, because in a constant game cooperation is never favoured under these rules. With imitation, $\sigma = (k+3)/(k+1)$, the condition becomes $b_1/c \gt k+2-\frac{k+1}{2}\Delta b/c$.

**Interpretation.** If $\Delta b \gt c$, the effective game has $R \gt T$. It is no longer a Prisoner's Dilemma but a Stag Hunt. Transitions act like reciprocity: a defector is not punished by its partner but by the loss of the better game. Module 07 (Chapter 06) treated the same idea for players who also remember past actions, and Module 01 (Section 6.7) for a common environment.

## 6.4 From pairs to groups

All results so far concern games between two players. In a group of five, players who are not neighbours of each other still share a public good. Perc et al. (2013, paper 1) stress that group interactions cannot be reduced to pairs: they create effective links between players who are not directly connected, and the details of the lattice matter less. Module 09 takes up group games, with and without space.

## Key takeaways

- Coupling two networks through the success of the players can preserve cooperation far beyond the limit of a single network, if clusters form at the same places.
- For weak selection the condition remains linear and exact. We reproduced the published critical ratio $1.74$ for two rings and found that a badly placed partner makes cooperation harder.
- If only mutual cooperation leads to the better game, the critical benefit falls by $\frac{k-1}{2}\Delta b$. The derivation needs only the structure coefficient.

**Code.** `simulate.coupled_layers` (argument `shuffle`), `weak.two_layer_condition`, `weak.critical_ratio_with_second_layer`, `pair.with_game_transitions`, `pair.critical_benefit_with_transitions` in `src/spatial/`. **Tests.** The two coupled rings, the harmful distance, and the transition formula for several $k$ and $\Delta b$.
