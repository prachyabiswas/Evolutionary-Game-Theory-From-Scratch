# 07 · Group Games in Space

**Goal.** Put groups on a lattice. We see where cooperation survives without any further mechanism, how loners extend this range, what an exit option does in space, and how one kind of free rider can protect cooperation from another.

## 7.1 The spatial public goods game

Perc et al. (2013, paper 1) review the standard model. Players sit on a square lattice with periodic boundaries. Each site is the centre of a group of five: the player and its four neighbours. Every player therefore takes part in **five overlapping groups**, its own and those of its neighbours, with the same strategy in all of them. The payoff is the sum over the five games. Strategies spread by the Fermi rule: a random player compares itself with a random neighbour and copies it with probability $1/(1+e^{-(\Pi_y-\Pi_x)/K})$.

**Groups are not sums of pairs.** Two players who are not neighbours can still sit in the same group and share a public good. The group creates effective links between them. Paper 1 reports a clear consequence. For pairwise games the best noise level depends on whether the lattice contains overlapping triangles (Module 08, Section 4.2). For group games this difference between lattices disappears: there the best level is always $K\to0$.

## 7.2 Space alone

In a well-mixed population cooperators need $r \gt n = 5$. On the lattice they survive earlier (Figure 6a, dashed line). In our simulations on $120\times120$ sites with $K=0.1$:

| $r$ | $\le3.4$ | 3.6 | 3.8 | 4.2 | 4.6 | 5.0 |
|---|---|---|---|---|---|---|
| Share of cooperators | 0 | 0.22 | 0.55 | 0.69 | 0.84 | 0.96 |

So space lowers the critical factor from $5$ to about $3.6$. The reason is the same as for pairs: cooperators in the middle of a cluster share all groups with other cooperators. With $K=0.5$ we find cooperators at $r=3.8$ but not at $r=3.6$ or $3.0$, in agreement with Szolnoki & Perc (2017, paper 33).

![Group games on a lattice](../figures/fig06_spatial_groups.png)

**Figure 6.** (a) Public goods game in groups of five on a lattice, with and without loners ($\sigma=1$, $K=0.1$); the dotted line marks $r=n$. (b) Snapshot at $r=2.4$; blue: cooperators, red: defectors, grey: loners. (c) Prisoner's Dilemma with an exit option on a lattice ($b=1.2$, $K=0.1$, after Shen et al. 2021). (d–f) Both kinds of punishers ($r=3$, fine $0.8$, cost $0.3$, $K=0.5$, after Szolnoki & Perc 2017): a small cluster of punishing cooperators (dark blue) with a thin layer of ordinary defectors (light red) grows in a sea of punishing defectors (dark red), a large cluster without this layer shrinks.

## 7.3 Loners in space

Add loners with $\sigma=1$ (Szabó & Hauert 2002). The picture changes completely for small $r$:

| $r$ | 1.8 | 2.0 | 2.2 | 2.6 | 3.0 | 3.4 | 3.6 | 3.8 |
|---|---|---|---|---|---|---|---|---|
| cooperators | 0 | 0.06 | 0.45 | 0.35 | 0.35 | 0.38 | 0.41 | 0.55 |
| defectors | 0 | 0 | 0.14 | 0.18 | 0.24 | 0.33 | 0.39 | 0.45 |
| loners | 1 | 0.94 | 0.41 | 0.47 | 0.41 | 0.30 | 0.20 | 0 |

- For $r\lt2$ a pair of cooperators earns less than a loner, and everybody stays alone.
- Between about $2$ and $3.7$ all three strategies live together. Cooperators invade loners, defectors invade cooperators, loners invade defectors. The cycle of Chapter 04 now runs *in space*, in moving fronts (Figure 6b), and no longer in the whole population at once.
- From $r=3.8$ on loners disappear, and the result equals that of the compulsory game: cooperation no longer needs help.

**Three findings about voluntary participation.** In a well-mixed population it produced cycles with a mean income equal to that of loners. In space the shares are constant, and cooperators do better than loners, because they gather in clusters. And note the paradox in the table: from $r=2.2$ to $r=2.6$ the public good becomes *more* productive, and cooperation *falls*. A higher $r$ feeds defectors first, a typical effect of cyclic dominance (Module 08, Section 7.1): the share of a species depends on the strength of others.

## 7.4 Exit in space (paper 35)

In a well-mixed population the exit option destroyed cooperation (Section 4.4). Shen et al. (2021, paper 35) studied it on a lattice and found a rich diagram. We repeated the simulation for $b=1.2$ (Figure 6c), where cooperators cannot survive without help:

| Exit payoff $\varepsilon$ | Outcome in our simulation |
|---|---|
| $\le0$ | defectors only |
| $0.04$ to $0.48$ | cooperators, defectors and exiters coexist |
| $\ge0.52$ | exiters only |

The upper limit agrees with the value of about $0.52$ in the paper. Just below it there is a small region in which cooperators win completely; we found it at $\varepsilon=0.5$. Without exit the threshold in $b$ is about $1.04$, as in Module 08.

A tiny safe payoff is enough to bring cooperators back: at $\varepsilon=0.04$, only 4% of the reward of cooperation, their share jumps from $0$ to $0.31$. Exiters do not need to be successful. They only have to be *better than a defector among defectors*, whose payoff is zero. They eat into the domains of defectors and open space for new clusters of cooperators.

Paper 35 also reports that on random and scale-free networks the same option can lead to oscillations of the whole population, with the danger that exiters die out and defectors win, although the parameters should favour exit. We met this effect of long-range links in Module 08, Section 7.4.

## 7.5 Two free-rider problems that cancel (paper 33)

Section 5.5 announced a twist. Let four strategies compete on the lattice: cooperators C, defectors D, cooperators that punish defectors (CP), and defectors that punish cooperators (DP). At $r=3$ space alone does not save cooperation. In a direct fight DP is stronger than CP. From this one expects that cooperation is lost.

Szolnoki & Perc (2017, paper 33) found the opposite in a large part of the parameter plane: CP takes over the whole lattice. The reason is a **shield**. Ordinary defectors do not pay for punishment. Next to punishing cooperators, D therefore does better than DP and pushes it back. At the same time CP invades D from the other side. A thin layer of D moves outwards, followed by CP.

**Reproduction.** We placed a square of punishing cooperators into a sea of punishing defectors ($200\times200$ sites, fine $0.8$, cost $0.3$), once with and once without a layer of ordinary defectors:

| Initial cluster of CP | Layer of D | Share of CP after 300 / 600 / 1000 / 1500 sweeps |
|---|---|---|
| $30\times30$ | 4 sites | 0.12 / 0.30 / 0.70 / 1 |
| $80\times80$ | none | 0.13 / 0.09 / 0.05 / 0 |

A small protected cluster conquers the lattice, a cluster with seven times as many players but without protection vanishes (Figure 6d–f). **Second-order free riding, the classical weakness of punishment, here defeats antisocial punishment.**

**A warning about methods.** Start the same system from a random state on a small lattice, and CP dies out before a protected cluster can form: in our run on $300\times300$ sites with slightly different costs both cooperative strategies were gone after 20 sweeps. Paper 33 needed lattices with $800\times800$ and more sites. The checklist of Module 08, Section 4.6, exists because of such cases: use prepared initial states, and do not confuse an early extinction with a result.

## 7.6 What space adds to group games

Perc et al. (2017, paper 5) treat these models as problems of statistical physics, with phase transitions between the regimes. Three lessons connect this chapter with the rest of the course:

1. **Space replaces time.** Cycles that go up and down in a mixed population become patterns that stand still on average.
2. **Alliances compete, not only strategies.** The shield of defectors works only together with the cluster behind it. The winner is a combination.
3. **Third parties matter.** Loners, exiters and ordinary defectors change the balance between two others, although they gain little themselves.

## Key takeaways

- On a lattice with groups of five, cooperators survive from $r\approx3.6$ instead of $5$; with loners from $r\approx2$.
- A small exit payoff restores cooperation on a lattice where the plain game would end in defection.
- Ordinary defectors can protect punishing cooperators against punishing defectors. We reproduced the effect with prepared initial states.
- Random starts on small lattices can give the wrong answer when three or more strategies interact.

**Code.** `lattice.spatial_public_goods` in `src/groups/` (five strategies, prepared or random start) and `simulate.imitation` of Module 08 for the exit option. **Tests.** Survival and extinction below $r=5$, and coexistence with loners at $r=3$.
