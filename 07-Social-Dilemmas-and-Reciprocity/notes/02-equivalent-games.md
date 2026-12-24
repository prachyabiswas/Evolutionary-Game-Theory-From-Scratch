# 02 · Mechanisms as maps of the dilemma plane

**Goal.** Replace "game plus mechanism" by an equivalent game without mechanism, and see each mechanism as an affine map that moves games through the plane of greed and fear.

## 2.1 Equivalent payoff matrices

Consider any symmetric game with payoffs $R, S, T, P$. Under each mechanism the competition between cooperators and defectors can be described by a new $2 \times 2$ matrix that is played in a well-mixed population (Nowak 2006; Taylor & Nowak 2007; Ito & Tanimoto 2018, paper 10). The four entries, in the order $R, S, T, P$:

| Mechanism | $R$ | $S$ | $T$ | $P$ |
|---|---|---|---|---|
| Direct | $\frac{R}{1-w}$ | $S + \frac{wP}{1-w}$ | $T + \frac{wP}{1-w}$ | $\frac{P}{1-w}$ |
| Indirect | $R$ | $(1-q)S + qP$ | $(1-q)T + qP$ | $P$ |
| Kin | $R$ | $\frac{S + rT}{1+r}$ | $\frac{T + rS}{1+r}$ | $P$ |
| Group | $(n+m)R$ | $nS + mR$ | $nT + mP$ | $(n+m)P$ |
| Network | $R$ | $S + H$ | $T - H$ | $P$ |

with $H = \frac{(k+1)(R-P) - T + S}{(k+1)(k-2)}$.

*Reading the first line.* Two reciprocators cooperate in all $1/(1-w)$ rounds. A reciprocator who meets a defector is exploited once and earns $P$ in the remaining $w/(1-w)$ rounds.

*Reading the last line.* On a network, cooperators and defectors compete at the border of clusters. The number $H$ summarises the advantage that a cooperator has there; it comes from the replicator equation on graphs (Module 08).

## 2.2 From matrices to maps

Compute the scaled dilemma strengths $D_g' = \frac{T-R}{R-P}$ and $D_r' = \frac{P-S}{R-P}$ of the new matrices.

*Direct reciprocity, step by step.* The new gain from cooperation is $(R-P)/(1-w)$. The new greed is

$$
\frac{T + \frac{wP}{1-w} - \frac{R}{1-w}}{\frac{R-P}{1-w}} = \frac{(1-w)T + wP - R}{R - P} = \frac{(1-w)(T - R) - w(R-P)}{R-P} = (1-w) D_g' - w ,
$$

and the new fear is $\frac{P - (1-w)S - wP}{R-P} = (1-w) D_r'$.

The same calculation for the other rules gives a table that contains the whole chapter:

| Mechanism | New greed | New fear |
|---|---|---|
| Direct, $w$ | $(1-w) D_g' - w$ | $(1-w) D_r'$ |
| Indirect, $q$ | $(1-q) D_g' - q$ | $(1-q) D_r'$ |
| Kin, $r$ | $\frac{D_g' - r D_r' - r}{1+r}$ | $\frac{D_r' - r D_g' - r}{1+r}$ |
| Group, $n, m$ | $\frac{n D_g' - m}{n+m}$ | $\frac{n D_r' - m}{n + m}$ |
| Network, $k$ | $D_g' - \eta$ | $D_r' - \eta$ |

with $\eta = \frac{k - D_g' - D_r'}{(k+1)(k-2)}$.

The new strengths depend on the old strengths only, not on the four payoffs separately. Chapter 03 explains why. Writing the rules as affine maps of the plane is our own way of organising the results of paper 10; the tests check every line on random games.

*A remark on the source.* The printed formula for the fear under indirect reciprocity in paper 10 (Equation 3.6) has the temptation entry where the definition $D_r' = (P - S)/(R-P)$ requires the punishment entry. We use the definition. A correction to the paper has been published; it is listed in the references.

![Each mechanism transforms the plane of dilemma strengths](../figures/fig01_maps.png)

**Figure 1.** For every point of the plane, the colour shows the class of the game *after* the mechanism has been applied. Arrows start at sixteen sample games and point towards their images (drawn at 45 % of the true length). The white lines separate the original classes.

## 2.3 What the maps say

**Reciprocity attacks greed and only dampens fear.** The factor $1 - w$ never changes the sign of $D_r'$. A Prisoner's Dilemma can become a Stag Hunt, but not a Harmony game (Figure 1a). Cooperation is then stable, but it cannot start from scratch: a single reciprocator among defectors is exploited. *Direct and indirect reciprocity can protect cooperation; they cannot create it in a population of defectors without the help of chance* (Module 06, Section 5.5).

**Population structure attacks both.** Kin, group and network selection subtract something from greed *and* from fear. If the subtraction is large enough, the dilemma disappears altogether, and cooperation spreads from a single mutant.

**On the diagonal everything is simple.** The donation game has $D_g' = D_r' = \frac{c}{b-c}$. Kin, group and network selection keep it on the diagonal, where the only possible change is from the Prisoner's Dilemma directly to Harmony, at the critical ratios of Chapter 01.

*Check for kin selection.* On the diagonal the new value is $\frac{(1-r) D - r}{1+r}$. It is negative if $D \lt \frac{r}{1-r}$. With $D = \frac{c}{b-c}$ this is $c(1-r) \lt r(b - c)$, that is $c \lt rb$.

**Chicken games resist.** In a Chicken game $D_r'$ is negative, so the term $-r D_r'$ in the first column partly cancels the reduction of greed by kin selection, and the games on the right of Figure 1(b) remain Chicken games. If $T + S \gt 2R$, that is $D_g' - D_r' \gt 1$, this is true even for clones with $r = 1$: relatives then prefer to take turns in being exploited rather than to cooperate always. Ito & Tanimoto also point out that a mechanism can relax one part of a dilemma and enhance another.

## 2.4 Preferences as a sixth map

The mechanisms above change who meets whom. One can also change what people *want*. Fehr & Schmidt (1999) subtract from a player's payoff a term $\alpha$ times the amount by which the other earns more (envy) and $\beta$ times the amount by which she herself earns more (guilt). Only the unequal outcomes are affected: $S \to S - \alpha (T - S)$ and $T \to T - \beta(T-S)$. Since $\frac{T-S}{R-P} = 1 + D_g' + D_r'$, the map is

$$
D_g' \to D_g' - \beta \left( 1 + D_g' + D_r' \right), \qquad D_r' \to D_r' + \alpha \left( 1 + D_g' + D_r' \right) .
$$

*Guilt reduces greed. Envy increases fear.* (Figure 1e, f.) A society in which people dislike being ahead of others becomes a Stag Hunt; a society in which people dislike falling behind makes the dilemma worse.

Hughes et al. (2018, paper 46) built both feelings into reinforcement-learning agents that play complex games over long times. Their guilty agents cooperate directly. Their envious agents help only when they can punish others, by making free riding visible and costly. In a pairwise game without punishment the second route does not exist, which agrees with the map. Module 01, Section 10.8, contains the details of the learning model.

## 2.5 Worked example

Take $(R, S, T, P) = (3, 0, 5, 1)$, so $D_g' = 1$ and $D_r' = 0.5$.

| Mechanism | New point | New class |
|---|---|---|
| direct, $w = 0.6$ | $(0.4 - 0.6, \thinspace 0.2) = (-0.2, \thinspace 0.2)$ | Stag Hunt |
| kin, $r = 0.5$ | $\left( \frac{1 - 0.25 - 0.5}{1.5}, \frac{0.5 - 0.5 - 0.5}{1.5} \right) = (0.17, -0.33)$ | Chicken |
| network, $k = 4$ | $\eta = \frac{4 - 1.5}{10} = 0.25$: $(0.75, \thinspace 0.25)$ | Prisoner's Dilemma |
| guilt, $\beta = 0.5$ | $(1 - 0.5 \cdot 2.5, \thinspace 0.5) = (-0.25, \thinspace 0.5)$ | Stag Hunt |

Three different mechanisms lead to three different classes. "The mechanism promotes cooperation" is not a sufficient description of a result; the map says *how*.

## Key takeaways

- Each mechanism is an affine map of $(D_g', D_r')$; the map determines which game classes can be reached.
- Reciprocity removes greed but not fear and leads to bistability. Kin, group and network selection remove both.
- Guilt lowers greed and envy raises fear.

**Code.** `reciprocity.scaling`. **Tests.** `test_scaling_and_deficit.py` (every map on random games, sign of fear under reciprocity).
