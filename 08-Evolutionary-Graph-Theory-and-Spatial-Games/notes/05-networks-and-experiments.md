# 05 · Heterogeneous and Changing Networks, and What Experiments Say

**Goal.** Replace the lattice by networks with hubs and by networks that change. We explain why hubs help cooperators when payoffs are added up and why the effect vanishes when they are averaged, derive the effective game of fast-changing links, and confront the models with two large experiments.

## 5.1 Three kinds of networks

| Network | Construction | Typical feature |
|---|---|---|
| random regular | every player gets $k$ random partners | no short cycles, all equal |
| small world (Watts & Strogatz 1998) | a lattice in which a few links are rewired | short paths, many triangles |
| scale-free (Barabási & Albert 1999) | new nodes prefer to link to nodes that already have many links | a few hubs with very many links |

On networks with unequal degrees two modelling choices, harmless on a lattice, become decisive:

- **total payoff**: add up the payoffs from all neighbours. A hub plays more games and earns more;
- **average payoff**: divide by the number of neighbours.

## 5.2 Why hubs help cooperators

Santos & Pacheco (2005) discovered that cooperation can dominate on scale-free networks under conditions where it dies out on lattices, if payoffs are added up. The mechanism has three steps.

1. **Hubs are copied.** Having many games, a hub usually has a higher total payoff than its neighbours, so they imitate it.
2. **A cooperating hub strengthens itself.** Its neighbours become cooperators, and its payoff rises to nearly $kR$.
3. **A defecting hub destroys itself.** Its neighbours become defectors, and its payoff falls to nearly $kP$. After a while a cooperating hub nearby looks better and takes it over.

Defection thus undermines its own success at exactly those places that control the rest of the network. Figure 5d in Chapter 04 shows the result: the scale-free network with total payoffs has the highest average cooperation ($0.685$) of all structures that we compared, on nearly the whole plane.

**The effect depends on the payoff rule.** If payoffs are averaged, a hub has no advantage, step 1 fails, and the average falls to $0.480$, slightly below the well-mixed baseline (Figure 5e). Masuda (2007) reached the same conclusion with a cost for taking part in games. Real situations lie in between: if each link costs time, hubs cannot do ten times as much as others. A paper should say why it adds or averages payoffs.

This agrees with the weak-selection theory of Chapter 03, where joined hubs lowered the critical ratio far below that of a regular graph, and where the type of the good (cost per neighbour or cost once) made a large difference.

## 5.3 Links that change

People choose their partners. If I can leave a defector, defection has a new cost. The simplest model is **active linking** (Pacheco, Traulsen & Nowak 2006).

- A missing link between two players appears with probability $\alpha$ when the pair is considered.
- An existing link between types $i$ and $j$ is cut with probability $\beta_{ij}$. Cooperators keep links to cooperators ($\beta_{CC}$ small), and links to defectors are cut quickly.

**Step 1: balance of links.** While strategies stay the same, a link between $i$ and $j$ exists for a share of the time

$$
\varphi_{ij} = \frac{\alpha}{\alpha+\beta_{ij}} .
$$

**Step 2: effective payoffs.** If links change much faster than strategies, a player meets a partner of type $j$ only during the share $\varphi_{ij}$ of the time, and missing links pay nothing. Imitation then sees the game

```math
\begin{pmatrix} R' & S' \\ T' & P' \end{pmatrix} = \begin{pmatrix} \varphi_{CC}R & \varphi_{CD}S \\ \varphi_{CD}T & \varphi_{DD}P \end{pmatrix} .
```

**Worked example.** Take the donation game with $b=3$, $c=1$, so $R=2$, $S=-1$, $T=3$, $P=0$, and let $\alpha=0.3$, $\beta_{CC}=0.1$, $\beta_{CD}=\beta_{DD}=0.7$. Then $\varphi_{CC}=0.75$ and $\varphi_{CD}=0.3$, and the effective game is $R'=1.5$, $S'=-0.3$, $T'=0.9$, $P'=0$. The Prisoner's Dilemma has become a Stag Hunt. Cooperation takes over if it starts above

$$
x^\ast = \frac{P'-S'}{R'-S'-T'+P'} = \frac{0.3}{0.9} = \frac13 .
$$

**How fast is fast enough?** We simulated 100 players that start with 50% cooperators and varied the number of pairs that reconsider their link before each imitation step ($K=10$, eight runs each):

| Link events per imitation step | 0 | 5 | 20 | 100 | 500 | 2000 |
|---|---|---|---|---|---|---|
| Final share of cooperators | 0 | 0 | 0 | 0.13 | 1 | 1 |

There are 4950 pairs, so at 500 events every pair is reconsidered about once in ten imitation steps. Slow networks behave like static ones, and the change is abrupt.

## 5.4 Experiment 1: dynamic networks (paper 12)

Rand, Arbesman & Christakis (2011, paper 12) tested this prediction with 785 participants in 40 sessions, on networks of about 20 people. Cooperating cost 50 units per neighbour and gave each of them 100 units. After every round there was another one with probability $0.8$. Four conditions were compared:

| Condition | Change of links | Cooperation over time |
|---|---|---|
| random | new random network every round | declines |
| fixed | none | declines |
| viscous | 10% of the pairs may change per round | declines |
| fluid | 30% of the pairs may change per round | stable |

Only fast rewiring kept cooperation stable. Participants preferred to break links with defectors and to form links with cooperators, and cooperators ended up with more connections. The threshold between 10% and 30% has the same meaning as the abrupt change in our table: leaving must be a credible answer *before* the defector has done too much damage.

In the fixed condition the average number of neighbours was larger than the benefit-to-cost ratio $b/c = 2$, so the rule $b/c\gt k$ predicts the observed decline. In a later experiment Rand et al. (2014) chose static networks with $b/c \gt k$ and found stable cooperation.

## 5.5 Experiment 2: static lattices and hubs (paper 14)

Gracia-Lázaro et al. (2012, paper 14) ran the largest experiment of its kind: 1229 people played at the same time, 625 on a $25\times25$ lattice with four neighbours and 604 on a network with 2 to 16 neighbours. Payoffs were 7 for mutual cooperation, 10 for a defector who meets a cooperator, and 0 against a defector.

**Prediction of imitation models.** With $T/R = 10/7$ our simulation of payoff-based imitation (3600 players, $K=0.1$) gives a clear prediction: no cooperation at all on the lattice, and *full* cooperation on a scale-free network with the same mean degree if total payoffs are compared. With average payoffs it is zero on both. So the two networks should differ as much as possible, or both should show no cooperation.

**Observation.** Cooperation started near 60%, fell quickly to about 40% and settled near 30%, *equally on both networks*. It was not higher than in a control condition with new random neighbours in every round.

**Why did theory fail?** The behaviour of the participants shows that they did not compare payoffs at all. The next action could not be predicted from the payoff differences that they saw. Instead it depended on two things: on their own last action, and on the number of cooperators around them if they had cooperated. This pattern is called **moody conditional cooperation**; it had been described before in a smaller lattice experiment (Grujić et al. 2010). Next to it there were some nearly unconditional cooperators and many near-defectors.

**A minimal model.** Let $f$ be the share of cooperating neighbours. A player cooperates with probability $a_0+a_1f$ after cooperating and $d_0+d_1f$ after defecting, whatever the payoffs are. If neighbours are roughly independent, the share $x$ of cooperators follows

$$
x' = x\thinspace(a_0+a_1x) + (1-x)\thinspace(d_0+d_1x) .
$$

The network does not appear in this equation. We simulated the rule with the illustrative values $a_0=a_1=0.35$, $d_0=0.25$, $d_1=-0.05$ (chosen by us, not estimated from the data): the long-run share is $0.303$ on the lattice and $0.303$ on the scale-free network, and the equation above gives $0.301$. Starting from 60% cooperators, the share falls to 42% after one round and to 32% after three. The same behaviour gives the same cooperation on every network, as in the experiment. Gracia-Lázaro et al. (2012b) had predicted this from a theory of such players.

**Lessons.**

1. The outcome of a spatial game depends on the update rule more than on the network. "Networks promote cooperation" is a statement about payoff imitation.
2. A model that is meant to describe people should start from measured behaviour (see also Module 05, Chapter 07).
3. The negative result concerns *static* networks. Changing partners works in theory and in the laboratory.

## 5.6 Summary: when does network reciprocity work?

| Condition | Effect on cooperation | Where |
|---|---|---|
| few neighbours, $b/c\gt k$ | helps under death-birth updating and in experiments | 2.3, 5.4 |
| payoff imitation with strong selection | helps in a narrow window | 4.2 |
| hubs with total payoffs or cheap fixed costs | helps strongly, creates inequality | 3.2, 5.2 |
| hubs with average payoffs | little or no help | 5.2 |
| conditional cooperation without payoff comparison | no effect of a static network | 5.5 |
| fast choice of partners | helps strongly | 5.3, 5.4 |

## Key takeaways

- On scale-free networks with total payoffs, defecting hubs undermine themselves and cooperating hubs grow. With average payoffs the advantage disappears.
- When links change faster than strategies, every payoff is multiplied by the lifetime of the corresponding link; a dilemma can become a coordination game.
- In experiments, static networks (with $b/c \lt k$) did not help, while networks that people could rewire quickly did.
- Participants reacted to the actions of their neighbours, not to their payoffs. This explains why lattice and scale-free network gave the same result.

**Code.** `simulate.imitation` (argument `average`), `simulate.active_linking`, `pair.active_linking_game`, `simulate.moody_conditional_cooperators` in `src/spatial/`. **Tests.** Total against average payoffs on a scale-free network, slow against fast linking, equality of lattice and network for conditional cooperators.
