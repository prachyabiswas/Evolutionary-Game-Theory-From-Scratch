# 04 · Spatial Games on Lattices

**Goal.** Follow cooperators and defectors on a lattice: first with a deterministic rule, where all thresholds can be derived with pencil and paper, then with noise. We see how clusters survive, when space hurts cooperation, and how to run such simulations correctly.

## 4.1 Copy the best: the model of Nowak and May

Nowak & May (1992) started the field with the simplest model one can think of. Every site of a square lattice is a cooperator or a defector. In each round a player meets its eight neighbours and itself, with the payoffs $R=1$, $T=b$, $S=P=0$. Then all players look at their neighbourhood at the same time and copy the player with the highest score.

There is no chance in this model, so we can derive its thresholds by counting. A cooperator scores the number of cooperators in its $3\times3$ block, a defector scores $b$ times that number.

**One defector in a sea of cooperators.** It scores $8b$. Its neighbours score $8$, but behind them there are cooperators with the full score $9$. The neighbours therefore copy the defector only if $8b \gt 9$, that is $b \gt 9/8$.

**A block of defectors.** A $3\times3$ block of defectors is attacked at its edges. A corner defector sees $5$ cooperators and scores $5b$, a defector in the middle of an edge scores $3b$. The best cooperators near a corner score $9$. Corners grow if

$$
5b > 9 \quad\Longleftrightarrow\quad b > \tfrac95 .
$$

**A straight front.** Cooperators at a flat boundary score $6$ (three in their own row, three behind), the defectors opposite score $3b$. The front moves in favour of cooperators if

$$
6 > 3b \quad\Longleftrightarrow\quad b < 2 .
$$

So there are three regimes. For $b \lt 9/5$ defectors survive only in small islands and lines. For $b \gt 2$ cooperators cannot spread. In between, $9/5 \lt b \lt 2$, **both can invade each other**: cooperators win along straight fronts, defectors win at corners. The result is a pattern that never comes to rest. A single defector creates a growing symmetric "kaleidoscope" (Figure 4a), and a random start leads to a turbulent mosaic (Figure 4b) in which the share of cooperators settles near $0.318$. Nowak & May explained this number as $12\ln 2-8$ for the symmetric pattern. Our random start gives $0.316$ for all $b$ between $1.8$ and $2$ (Figure 4c).

In a well-mixed population the same game has a single outcome: defection. The lattice needs no memory, no reputation and no punishment to change that.

![Spatial Prisoner's Dilemma and Snowdrift game](../figures/fig04_lattices.png)

**Figure 4.** (a, b) The deterministic model of Nowak and May; blue: cooperators, red: defectors. (c) Long-run share of cooperators from a random start. (d) Asynchronous imitation with the Fermi rule on a square lattice ($S=P=0$, $R=1$). Cooperators survive up to a threshold that depends on the noise $K$. (e) Time course on a lattice of 90,000 players at $K=0.1$: cooperation first drops, then clusters expand, or not. (f) In the Snowdrift game space raises cooperation when it is cheap and lowers it when it is expensive. The dashed line is the weak-selection result of Chapter 02.

## 4.2 Noise: the Fermi rule on a lattice

Real players do not compare all neighbours at once, and they make mistakes. The standard model of the physics literature (Szabó & Fáth 2007) is asynchronous:

1. choose a random player $x$ and one of its four neighbours $y$;
2. add up the payoffs of both from their games with all neighbours;
3. $x$ copies $y$ with probability $1/(1+e^{-(\Pi_y-\Pi_x)/K})$.

$N$ such elementary steps are one **sweep** (also called Monte Carlo step). The noise $K$ measures how often a worse strategy is copied (Module 05).

Figure 4d shows the weak Prisoner's Dilemma ($S=P=0$, $T\gt 1$). In a well-mixed population cooperators die out for every $T \gt 1$. On the lattice they survive up to a critical temptation:

| Noise $K$ | Last $T$ with cooperators | First $T$ without |
|---|---|---|
| 0.02 | 1.004 | 1.008 |
| 0.1 | 1.032 | 1.036 |
| 0.4 | 1.072 | 1.076 |

For $K = 0.1$ this agrees with the value $1.0358$ that Szabó & Tőke (1998) found in much larger simulations. Two observations:

- **The window is narrow.** On a lattice with four neighbours, network reciprocity protects cooperators only when the temptation is a few percent. Statements such as "spatial structure solves the Prisoner's Dilemma" overstate the effect.
- **Noise can help.** Without noise ($K\to0$) the threshold tends to $1$ on this lattice, and it grows with $K$ in the range shown. The best noise level depends on the lattice. Triangles matter: on lattices with overlapping triangles cooperators survive even without noise, as Perc et al. (2013, paper 1) review for pairwise and for group games.

**Exploration.** Players may also try a random strategy. With probability $\mu$ per step we replace imitation by a random choice (square lattice, $K=0.1$):

| $T$ | $\mu=0$ | $0.001$ | $0.01$ | $0.05$ | $0.2$ | $0.5$ |
|---|---|---|---|---|---|---|
| 1.00 | 0.64 | 0.61 | 0.49 | 0.23 | 0.27 | 0.40 |
| 1.02 | 0.40 | 0.37 | 0.22 | 0.10 | 0.24 | 0.39 |
| 1.10 | 0 | 0.00 | 0.01 | 0.03 | 0.18 | 0.36 |

A little exploration is bad for cooperators where they survive by clustering: single defectors appear inside the clusters and dissolve them from within. Already 5% random moves cut cooperation to less than half. Very frequent exploration raises the numbers again, but this is no success of cooperation: the state then approaches the value $1/2$ of pure chance. Where cooperators cannot survive ($T=1.10$), exploration only keeps a few of them alive. Network reciprocity needs faithful copying.

## 4.3 First endure, then expand

Figure 4e shows a typical time course. In a random start cooperators are scattered and get exploited, so their share falls. Those who survive stand in compact clusters. From then on the clusters grow, until growth and invasion balance.

Wang et al. (2013, paper 8; we could read only the abstract) call the two phases the **enduring** (END) and the **expanding** (EXP) period. According to the abstract the final level of cooperation depends on whether perfect clusters of cooperators exist at the end of the first period and on the way in which they grow in the second: smooth boundaries under a deterministic rule let cooperators take over, rough boundaries under stochastic rules do not. This view has practical value. A simulation that ends during the enduring period reports the wrong result.

## 4.4 Space can hurt: the Snowdrift game

In the Snowdrift game ($R=1$, $S=1-r$, $T=1+r$, $P=0$) the best reply to a defector is to cooperate. A well-mixed population keeps the share $1-r$ of cooperators. Hauert & Doebeli (2004) reported that spatial structure often *reduces* cooperation in this game. Figure 4f confirms it: on our lattice all players cooperate up to $r = 0.15$, but from $r=0.25$ on there is less cooperation than without space, and for $r\ge0.75$ cooperators disappear, although a quarter would survive in a well-mixed population.

The reason lies in the geometry. In the Prisoner's Dilemma cooperators need company, and compact clusters give it to them. In the Snowdrift game a cooperator does best *next to* defectors. Copying neighbours, however, creates patches of equals and removes the profitable mixed pairs.

The weak-selection formula of Section 2.6, $x^\ast = 1.5-2r$ for $k=4$, predicts both effects and gives the correct extinction point $r = 3/4$, even though the simulation uses strong selection. In between, the lattice shows plateaus that come from the small number of possible neighbourhoods and that no smooth approximation can reproduce.

## 4.5 The whole plane of dilemmas

Single games can mislead. Tanimoto and co-workers therefore average over the square of all $2\times2$ games with $R=1$, $P=0$, greed $D_g' = T-1$ and fear $D_r' = -S$ between $-1$ and $1$ (Module 02). In Module 04 we proved that a well-mixed population that starts with equal shares reaches an average cooperation of exactly $1/2$ over this square. Every deviation from $1/2$ is an effect of structure.

![Cooperation in the plane of dilemma strengths](../figures/fig05_dilemma_plane.png)

**Figure 5.** Long-run cooperation for all games with $R=1$, $P=0$ under the Fermi rule ($K=0.1$, four neighbours on average, 3600 players, start with equal shares). Upper right quadrant: Prisoner's Dilemma; lower right: Chicken; upper left: Stag Hunt; lower left: Harmony. The number above each panel is the mean over the square; for the well-mixed population it is $1/2$ on a fine grid.

| Population | Mean over the square | Prisoner's Dilemma quadrant | Chicken quadrant | Stag Hunt quadrant |
|---|---|---|---|---|
| well-mixed (exact) | 0.501 | 0 | 0.500 | 0.505 |
| random regular | 0.496 | 0.000 | 0.432 | 0.550 |
| square lattice | 0.514 | 0.000 | 0.401 | 0.660 |
| scale-free, total payoff | 0.685 | 0.138 | 0.970 | 0.585 |
| scale-free, average payoff | 0.480 | 0.000 | 0.397 | 0.515 |

The averages tell a sober story.

- **On the lattice gains and losses nearly cancel.** Cooperation rises in the Stag Hunt, where compact clusters lower the critical mass, and falls in the Chicken game (Snowdrift), where patches destroy the profitable mixed pairs. The mean moves only from $0.501$ to $0.514$.
- **The Prisoner's Dilemma stays dark.** The window of survival found in Section 4.2 is so narrow that it falls between the grid points, which are $0.1$ apart.
- **Only one structure stands out**: the scale-free network with total payoffs, with a mean of $0.685$. Chapter 05 explains why, and why the effect disappears with average payoffs.

(The value $0.501$ of the well-mixed population differs from $1/2$ because of the coarse grid.)

## 4.6 How to simulate spatial games

Perc et al. (2017, paper 5) devote a chapter to simulation methods. Its advice, together with our own experience, fits into a short checklist.

1. **State the elementary step and the time unit.** Asynchronous or synchronous updating can give different results; one sweep is $N$ elementary steps.
2. **Relax first, then measure.** Discard the transient, and check with a run that is several times longer. Near a threshold the relaxation time grows strongly. Paper 5 mentions lattices with sides from 400 to 7200 and relaxation times of $10^3$ to $10^6$ sweeps.
3. **Vary the size.** In a small system a strategy can die out by chance and never return. An absorbing state in a small lattice proves nothing about a large one.
4. **Do not trust random initial states with more than two strategies.** Some strategies can survive only together with others, and such alliances need time to form. In a small system the wrong one may win before the right one exists. Paper 5 shows a public goods game in which a random start misses the most stable solution. The remedy is to let candidate solutions form separately, each in its own half of the lattice, and then to let them compete.
5. **Report the number of runs, the seeds and the averaging window.** In this module all of them are arguments of the functions.

Jusup et al. (2022, paper 6) review the same models in the wider context of social physics.

## Key takeaways

- With deterministic imitation and nine interactions, the thresholds $9/8$, $9/5$ and $2$ follow from counting neighbours; between $9/5$ and $2$ both strategies invade each other for ever.
- With noise, cooperators survive on a square lattice only for a small temptation: up to about $1.035$ at $K = 0.1$.
- Clusters first endure and then expand; short simulations see only the first phase.
- Space favours cooperators in games of company and harms them in games of role division such as Snowdrift.
- Averages over the plane of dilemma strengths, compared with the exact baseline $1/2$, give a fair summary of a structure.

**Code.** `lattice.nowak_may`, `simulate.imitation`, `networks.square_lattice` in `src/spatial/`; the stored simulation results are in `data/`. **Tests.** Symmetry of the kaleidoscope, the frequency $12\ln2-8$, survival of cooperators on the lattice and their extinction without structure.
