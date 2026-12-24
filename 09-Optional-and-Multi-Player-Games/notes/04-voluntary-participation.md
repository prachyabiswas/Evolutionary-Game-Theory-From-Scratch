# 04 · Voluntary Participation and Institutions

**Goal.** Give players the right to stay away. We derive the payoffs of the optional public goods game in closed form, explain the cycle of cooperators, defectors and loners, and then show how the same right turns a weak institution into an effective one.

## 4.1 The third option

Hauert et al. (2002a) add a third strategy to the public goods game. **Loners** do not take part. They live on a small but safe income $\sigma$ with

$$
0 < \sigma < (r-1)c .
$$

Being alone is better than a group of defectors (who earn $0$) and worse than a group of cooperators (who earn $(r-1)c$). If only one member of the group wants to play, the game does not take place, and this player also earns $\sigma$. We set $c=1$.

The three strategies chase each other:

- if most people cooperate, it pays to **defect**;
- if most people defect, it pays to **stay away**;
- if most people stay away, the few remaining groups are small, and it pays to **cooperate**.

The third step is the surprising one, so we look at it in detail.

## 4.2 Small groups make cooperation profitable

Let a group have $S$ participants (cooperators and defectors). A cooperator loses the unit that it pays and gets back $r/S$. So the advantage of defecting *within a group of given size* is

$$
1-\frac rS \qquad (S\ge2) .
$$

For $r=3$ this is $-0.5$ in a pair, $0$ for $S=3$ and $0.4$ for $S=5$. In a pair, contributing pays for itself.

Now let $x$, $y$, $z$ be the shares of cooperators, defectors and loners, and let groups of $n$ be invited at random. For a player who wants to take part, the number of other participants is binomial with success probability $1-z$. Averaging over it gives the overall advantage of defectors:

$$
P_D-P_C = \sum_{S=2}^{n}\binom{n-1}{S-1}(1-z)^{S-1}z^{n-S}\Bigl(1-\frac rS\Bigr) .
$$

Using $\frac1S\binom{n-1}{S-1} = \frac1n\binom nS$ the sum can be evaluated:

$$
F(z) = P_D-P_C = 1+(r-1)z^{n-1}-\frac rn\cdot\frac{1-z^{n}}{1-z} .
$$

It depends only on the share of loners. For $z=0$ it is $1-r/n$, positive in a social dilemma. When $z$ is close to one, most games are played in pairs, and $F$ has the sign of $1-r/2$. So for $r\gt2$ there is a value $\hat z$ at which cooperators and defectors do equally well. For $n=5$ and $r=3$, `loner_balance` gives $\hat z = 0.461$.

**A paradox that is none.** In every single group with a defector, the defector earns more than the cooperators. Still, for $z\gt\hat z$ cooperators earn more *on average over the population*. The reason is that cooperators are, by definition, more often in groups with at least one cooperator. This reversal between groups and total is known as Simpson's paradox.

## 4.3 The cycle in a large population

The payoffs in closed form are

$$
P_D = \sigma z^{n-1}+\frac{r x}{1-z}\Bigl(1-\frac{1-z^{n}}{n(1-z)}\Bigr), \qquad P_C = P_D-F(z), \qquad P_L = \sigma .
$$

**The interior equilibrium.** At $z = \hat z$ cooperators and defectors earn the same. Let $f$ be the share of cooperators among the participants. A participant finds partners with probability $1-z^{n-1}$ and then earns $(r-1)f$ on average; otherwise it earns $\sigma$. Equality with the loners requires $(r-1)f = \sigma$, so

$$
f^\ast = \frac{\sigma}{r-1} .
$$

For $\sigma=1$, $r=3$ half of the participants cooperate, and the equilibrium is $(0.269, 0.269, 0.461)$.

**Dynamics.** Under the replicator equation this point is a centre, surrounded by closed orbits (proof in Hauert et al. 2002b), as Figure 3a shows. Cooperation comes and goes for ever.

**Freedom does not increase income.** Along a closed orbit the time averages of the three payoffs are equal, because each strategy returns to its initial frequency. Loners always earn $\sigma$. Hence *everybody* earns $\sigma$ on average, exactly as if nobody had ever played. Voluntary participation keeps cooperation alive, but it does not make people richer. A numerical check over many cycles gives $0.999$, $0.998$ and $1$ for the three strategies.

![Voluntary participation and institutions](../figures/fig03_optional.png)

**Figure 3.** (a) Closed orbits of the optional public goods game ($r=3$, $n=5$, $\sigma=1$). (b) Optional game with an institution that punishes defectors with a small total fine ($I=0.35$ per participant, participation fee $0.5$). Orbits that start with very few defectors end in full cooperation (green); the others return to non-participation (red). (c) Long-run share of cooperators among 100 players when mutations are rare. With voluntary participation, penalties work from about $c/n$ on; rewards need more than twice as much.

## 4.4 Exit in the Prisoner's Dilemma (paper 35)

Shen et al. (2021, paper 35) study the smallest version of the same idea. In the weak Prisoner's Dilemma ($R=1$, $T=b$, $S=P=0$) a player may **exit** and receive $\varepsilon\gt0$ for certain. Unlike loners in a group, exiters do not wait for a partner; cooperators and defectors who meet an exiter get nothing.

In a well-mixed population this kills cooperation instead of saving it. Consider a population of exiters. A rare cooperator almost always meets exiters and earns nothing, less than $\varepsilon$. So *exit is stable*, and since defectors earn nothing among themselves, everything ends in exit. The authors show that the option becomes useful together with another mechanism: with repeated rounds or known reputations, defection is unstable, however small $\varepsilon$ is, because exit always beats it, and cooperation beats exit.

The comparison with Section 4.1 is instructive. There, a cooperator who finds no partner receives $\sigma$ like a loner, so rare cooperators are not worse off, and one successful pair is enough to spread. A small detail, what happens to players without partners, decides whether freedom helps. On networks exit has yet another effect (Chapter 07).

## 4.5 Institutions: reward or penalty? (paper 30)

Sasaki et al. (2012, paper 30) ask how large an incentive must be to overcome a social dilemma. Their game differs slightly from ours: participants pay a fee $g$, and a contribution $c$ is multiplied by $r$ and shared among the $m-1$ *other* participants. An institution has a budget of $I$ per participant, $mI$ in total. It either

- **rewards**: the budget is shared among the cooperators in the group, or
- **penalises**: the same total amount is taken away from the defectors in the group.

**Step 1: everybody must take part.** Consider penalties. With $j$ cooperators among the $n-1$ others, a player who defects is one of $n-j$ defectors and pays $nI/(n-j)$. Cooperating costs $c$. Hence $d_j = -c+\frac{nI}{n-j}$, and since $\binom{n-1}{j}\frac{n}{n-j} = \binom nj$, the gain function is

$$
g(x) = -c+I\sum_{j=0}^{n-1}\binom njx^{j}(1-x)^{n-1-j} = -c+I\thinspace\frac{1-x^{n}}{1-x} = -c+I\bigl(1+x+\dots+x^{n-1}\bigr) .
$$

It rises from $I-c$ at $x=0$ to $nI-c$ at $x=1$. For rewards the same calculation gives the mirror image, with $x$ replaced by $1-x$. Both share the same two critical values:

| Incentive per participant | Penalty | Reward |
|---|---|---|
| $I \lt c/n$ | defection | defection |
| $c/n \lt I \lt c$ | two stable states | stable mixture |
| $I \gt c$ | cooperation | cooperation |

A penalty is cheap once everybody cooperates, because one defector then bears the whole fine. But a population of defectors shares it, so nobody feels it. To escape from there, the institution needs $I\gt c$: $n$ times as much as to *stabilise* cooperation.

**Step 2: people may stay away.** Now defectors can be replaced by non-participants, and from non-participation the way leads back to cooperation, because the first groups that form are successful if they contain cooperators. The trap opens. Paper 30 shows that with voluntary participation full cooperation is reached in the long run as soon as

$$
I > \frac cn ,
$$

a fraction $1/n$ of the cost of the compulsory case. For rewards the option to stay away changes almost nothing.

**Our check in a finite population.** We computed the long-run share of cooperators for 100 players with rare mutations and strong selection ($w=1$, $n=5$, $c=1$, $r=3$, $g=0.5$, so $c/n=0.2$; Figure 3c):

| $I$ | 0 | 0.1 | 0.2 | 0.25 | 0.3 | 0.4 | 0.45 | 0.5 |
|---|---|---|---|---|---|---|---|---|
| voluntary, penalty | 0.15 | 0.22 | 0.51 | 0.86 | 0.99 | 1.00 | 1.00 | 1.00 |
| compulsory, penalty | 0 | 0 | 0 | 0 | 0 | 0 | 0.57 | 1.00 |
| voluntary, reward | 0.15 | 0.16 | 0.17 | 0.18 | 0.19 | 0.21 | 0.49 | 1.00 |
| compulsory, reward | 0 | 0 | 0 | 0 | 0 | 0 | 0.57 | 1.00 |

The asymmetry between penalties and rewards appears exactly as in the paper: the exit option helps the stick, not the carrot. The compulsory game switches near $I = 0.45$ and not at $I=c$, because a finite population can jump over the unstable point by chance.

## 4.6 Lessons

1. **The right to leave is a mechanism of its own.** It protects against exploitation without any memory or reputation.
2. **It is weak alone and strong in combination.** Alone it produces cycles without a gain in income. Combined with a small penalty, repetition or reputation it leads to stable cooperation.
3. **Details matter.** Who bears the risk of not finding a partner decides whether exit helps or destroys cooperation.

## Key takeaways

- When many people stay away, groups are small, and in small groups contributions pay for themselves. This closes the cycle C, D, L.
- The interior equilibrium exists for $r\gt2$; a fraction $\sigma/(r-1)$ of the participants cooperates there, and the average income is $\sigma$.
- In a compulsory game a penalty needs $I\gt c$ to escape from full defection, while with voluntary participation $I\gt c/n$ is enough.
- Rewards do not profit from voluntary participation.

**Code.** `optional.loner_payoffs`, `optional.loner_balance`, `optional.institution_group`, `optional.compulsory_gain`, `optional.expected_payoffs`, and `punishment.rare_mutations` in `src/groups/`. **Tests.** The closed forms against full enumeration of all groups, the equilibrium, the critical incentives, and the effect of the exit option on penalties and rewards.
