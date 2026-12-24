# 05 · Punishment

**Goal.** Punishment is the most discussed remedy for free riding, and the most ambiguous one. We derive when punishers can hold defectors down, show why they are undermined by their own allies, and reproduce the result that punishment stops working as soon as *everybody* may punish.

## 5.1 Experiments and the puzzle

In public goods experiments many participants pay to reduce the income of free riders, even in the last round and among strangers, and contributions rise (Fehr & Gächter 2000, 2002). This raises two questions.

1. Punishing costs something. Why should selection favour it?
2. If players may punish, why should they punish only defectors? In a study with 16 participant pools around the world, Herrmann, Thöni & Gächter (2008) found that in some societies many participants punished those who contributed *more* than themselves. This is called **antisocial punishment**.

## 5.2 Peer punishment in a large population

Consider three strategies in a compulsory public goods game: cooperators ($x$), defectors ($y$) and **punishers** ($z$). Punishers contribute, and then fine every defector in their group. Each fine costs the punisher $\gamma$ and the punished player $\beta$. With $k = n-1$ co-players,

$$
P_C = B-c\Bigl(1-\frac rn\Bigr), \qquad P_D = B-\beta kz, \qquad P_P = B-c\Bigl(1-\frac rn\Bigr)-\gamma ky,
$$

where $B = \frac{rc}{n}k(x+z)$ is what everybody receives from the contributions of the others.

**When are defectors held down?** $P_D \lt P_C$ requires enough punishers:

$$
z > z^\ast = \frac{c\thinspace(1-r/n)}{\beta\thinspace(n-1)} .
$$

For $n=5$, $r=3$, $c=\beta=1$ this is $z^\ast = 0.1$: one punisher among ten players is enough.

**Who undermines punishers?** Compare the two kinds of contributors:

$$
P_C-P_P = \gamma\thinspace k\thinspace y \ge 0 .
$$

As long as there are any defectors, cooperators who do not punish do better. They are **second-order free riders**: they enjoy the discipline that others pay for. When all defectors are gone, the two do equally well, and random drift can slowly replace punishers by cooperators. Once $z$ falls below $z^\ast$, defectors return.

Figure 4a shows both faces. Orbits that start with many punishers end on the edge without defectors (green), at a point where punishers are still common. Orbits with few punishers first gain cooperators and then collapse into defection (red). And punishment cannot start from scratch: a few punishers among defectors pay a lot and change little.

![Punishment in optional public goods games](../figures/fig04_punishment.png)

**Figure 4.** (a) Peer punishment in a compulsory game ($n=5$, $r=3$, $\gamma=0.3$, $\beta=1$); above the dashed line defectors do worse than cooperators. (b) Long-run shares in the optional game with rare mutations, for three sets of strategies; dark: strategies that punish, pale: strategies that do not. (c) The nine most frequent strategies if everybody may punish everybody (after Rand & Nowak 2011; $N=100$, $\sigma=1$, $w=0.7$).

## 5.3 Freedom helps punishers to start

Hauert et al. (2007) combined punishment with the option to stay away. Their finite-population analysis with rare mutations gives a clear picture, which our program reproduces. With the four strategies cooperator, defector, loner and punisher ($N=100$, $n=5$, $r=3$, $c=1$, $\sigma=1$, $\gamma=0.3$, $\beta=1$, fitness $e^{0.7\cdot\text{payoff}}$):

| | cooperators | defectors | loners | punishers |
|---|---|---|---|---|
| without punishers | 26.5% | 13.5% | 60.0% | – |
| with punishers | 6.1% | 3.1% | 6.9% | 84.0% |

The cycle C, D, L leads again and again through a state of loners. From there cooperators *or punishers* can start afresh. When punishers win, the cycle stops, because defectors cannot invade them; the population leaves this state only by slow neutral drift towards cooperators. Voluntary participation opens the door, and punishment closes it behind the cooperators.

## 5.4 If everybody may punish: antisocial punishment (paper 28)

The result of Section 5.3 rests on a hidden assumption: only cooperators may punish, and only defectors are punished. Rand & Nowak (2011, paper 28) removed it. A strategy now consists of an action (cooperate, defect, stay away) and of a decision for each action whether to punish it. This makes $3\cdot2^{3} = 24$ strategies. A cooperator that punishes only defectors is written C-NPN (no, punish, no).

**Reproduction.** We solved the chain between all 24 homogeneous states exactly. The main text of the paper does not give the strength of selection. With $w=0.7$ our frequencies agree with those printed in its Figure 1 within four percentage points, most of them within one.

| Set of strategies | Cooperation | Most frequent strategies |
|---|---|---|
| no punishment | 26.5% | loners 60% |
| only C may punish D | 90.0% | C-NPN 84% |
| all 24 | 32.3% | C-NPN 22.0%, L-PNN 21.6%, D-NNP 21.4% |

**Punishment no longer helps cooperation.** Look at the three leading strategies. Each punishes exactly the type that would invade it in the cycle:

- cooperators are invaded by defectors, so the successful cooperator punishes **defectors**;
- defectors are invaded by loners, so the successful defector punishes **loners**;
- loners are invaded by cooperators, so the successful loner punishes **cooperators**.

Punishment is not a tool of cooperation but a tool of *self-defence*, available to all. The cycle returns, only with better armed players.

**Robustness.** The paper repeats the calculation for 100,000 random parameter sets and finds mean cooperation of 34%, 87% and 34% in the three cases. Our own sample of 300 sets from the same ranges ($w=0.7$) gives 26%, 81% and 31%. The numbers depend somewhat on the strength of selection, the pattern does not.

## 5.5 Who punishes the non-punishers?

Several solutions of the second-order problem have been proposed.

| Idea | Mechanism | Source |
|---|---|---|
| Institution instead of peers | everybody pays into a fund in advance; voluntary participation makes small fines sufficient | Chapter 04, paper 30 |
| Space | punishers and cooperators form separate clusters, and the clusters that hold back defectors better grow | Chapter 07, paper 33 |
| Inspection | an authority detects violators with some probability | Chapter 06, paper 37 |
| Reputation | punishers are preferred partners | Module 07 |

The spatial solution contains a twist. If defectors may punish as well, one would expect cooperation to suffer. Szolnoki & Perc (2017, paper 33) find a regime in which it does not, precisely because *antisocial* punishers also have second-order free riders: ordinary defectors, who leave the cost of punishing cooperators to others. Two problems cancel each other. Chapter 07 comes back to this.

## 5.6 Lessons for modelling

1. **Do not restrict the strategy set without need.** An asymmetry built into the strategies returns as a "result".
2. **Compare with the neutral case.** Without defectors, punishers and cooperators are neutral. Statements about "stable punishment" hide this drift.
3. **Count the costs.** Punishment can raise contributions and still lower the average income, because both sides pay.

## Key takeaways

- Defectors are held down when the share of punishers exceeds $c(1-r/n)/(\beta(n-1))$.
- Cooperators who do not punish earn more than punishers as long as defectors exist: the second-order free-rider problem.
- With voluntary participation, punishers can take over; without it, they cannot start.
- If all strategies may punish, every type defends itself, and the average level of cooperation falls back to the value without punishment.

**Code.** `punishment.peer_payoffs`, `punishment.punisher_threshold`, `punishment.strategies`, `punishment.rare_mutation_shares`, `punishment.cooperation` in `src/groups/`. **Tests.** The threshold $z^\ast$, the advantage of second-order free riders, and the contrast between restricted and complete strategy sets.
