# 06 · People and Machines

**Goal.** Mix ordinary players, who imitate or learn, with programmed agents. Find out how many bots change the behaviour of a population, and why the answer depends on whether people copy the bots or only meet them.

## 6.1 Two roles of a bot

Software agents trade, drive, write and answer. A population that contains them is a **hybrid population**. A bot can influence people in two ways:

1. **People meet it.** It is a co-player and changes the payoffs of cooperation and defection.
2. **People copy it.** It is a role model and spreads its behaviour directly.

Studies differ in what they assume. Masuda (2012) lets ordinary players imitate committed cooperators, called zealots. Guo et al. (2023) compare both cases: in their replicator dynamics bots are only met, in their pairwise comparison process they are also copied. We treat the two effects separately and then together.

**Notation.** Bots make up a share $z$ of the whole population and cooperate with probability $\varphi$. Among the ordinary players the share of cooperators is $x$. Some papers count $y = z/(1 - z)$ bots per ordinary player.

## 6.2 Bots that are copied: committed cooperators

Take a donation game: defection pays $c$ more than cooperation, however many cooperate. Bots cannot change that. Ordinary players use the Fermi rule with intensity $\beta$: they pick a random member of the population and copy it with probability $F_- = 1/(1 + e^{\beta c})$ if it is a cooperator and they are not, and $F_+ = 1/(1 + e^{-\beta c})$ in the opposite case. All bots cooperate.

1. A defector becomes a cooperator at rate $[z + (1 - z)x]F_-$. Role models are the bots and the ordinary cooperators.
2. A cooperator becomes a defector at rate $(1 - z)(1 - x)F_+$.
3. Together:

```math
\dot x = (1 - x)\Bigl\{z F_- - (1 - z)\thinspace x\thinspace(F_+ - F_-)\Bigr\} .
```

4. Since $F_+/F_- = e^{\beta c}$, the bracket vanishes at

```math
\boxed{\;x^\ast = \frac{z}{(1 - z)(e^{\beta c} - 1)}, \qquad\text{and}\qquad x^\ast \ge 1 \iff z \ge z_c = 1 - e^{-\beta c}\;}
```

Below $z_c$ a part of the ordinary players cooperates although defection always pays more. Above $z_c$ **all** of them do. Under weak selection $z_c \approx \beta c$ is small: with $\beta c = 0.1$ less than 10% of committed cooperators are enough. With $\beta c = 3$ one needs 95% (Figure 6a). Masuda finds the same pattern for a different payoff matrix and update rule. In his model with $R = 1$, $S = P = 0$ full cooperation needs $T \lt 1 + y/w$, where $w$ is the intensity of selection.

**How long does it take?** In a finite population the state in which all cooperate is the only one that can never be left, since a defector is needed to copy defection. So cooperation always wins in the end. The waiting time tells whether this matters (Figure 6b, $\beta = c = 1$, $z_c = 0.63$):

| Share of bots | 0.4 | 0.5 | 0.6 | 0.7 |
|---|---|---|---|---|
| rounds, $N = 100$ | $2\times10^5$ | 300 | 28 | 10 |
| rounds, $N = 200$ | $8\times10^9$ | 7000 | 47 | 13 |

Below the threshold the time grows exponentially with $N$, above it hardly at all. This is how a sharp transition in the infinite model appears in a finite one (compare Module 06, Chapter 04).

## 6.3 Bots that are only met

Now ordinary players copy only each other. A bot matters through payoffs. All that counts for the advantage of cooperation is the share of cooperators among all co-players,

```math
X = z\varphi + (1 - z)\thinspace x .
```

Without bots a game has the mixed equilibrium $x^\ast$. With bots, ordinary players adjust $x$ until $X = x^\ast$ again, as long as they can:

```math
\hat x = \frac{x^\ast - z\varphi}{1 - z} .
```

- **Prisoner's Dilemma.** Defection dominates for every $X$. Bots have no effect.
- **Snowdrift game.** Defecting bots ($\varphi = 0$) make cooperation more attractive. Ordinary players fill the gap, $\hat x = x^\ast/(1 - z)$, and all of them cooperate once $z \ge 1 - x^\ast$. Cooperating bots do the opposite: they **crowd out** human cooperation, and none is left for $z \ge x^\ast$. In both cases the total $X$ stays at $x^\ast$ until the ordinary players cannot compensate any more.
- **Stag Hunt.** Here $x^\ast$ is the tipping point. Cooperating bots lower it to $\hat x$, and for $z \ge x^\ast$ the population cooperates from any start.

In terms of $y$, the Snowdrift condition is $y \ge (T - R)/(S - P)$. This is the result of Guo et al. (2023): a minority of *defecting* agents can make all humans cooperate in the Snowdrift game, and a minority of *cooperating* agents can do so in the Stag Hunt. For their Snowdrift example with $R = 1$, $S = 0.5$, $T = 1.2$, $P = 0$ it gives $y = 0.4$, or $z = 0.286$.

A surprise at first sight, but it follows from the definition of the game: in the Snowdrift game the best reply to defection is cooperation. The bots do the damage, and the humans repair it.

![Bots in cooperation games](../figures/fig06_bots.png)

**Figure 6.** (a) Cooperation of ordinary players who imitate a population with committed cooperators. (b) Mean number of rounds until all cooperate, starting from defection. (c) Snowdrift game with $R = 1$, $S = 0.5$, $T = 1.2$, $P = 0$: bots that are only met (solid) and bots that are also copied (dashed). (d) Stag Hunt with $R = 1$, $S = -0.2$, $T = 0.6$, $P = 0$: thick points are stable, thin ones mark the tipping point.

## 6.4 Both effects together

If bots are met and copied, the two effects can pull in opposite directions. The intensity of selection decides. For the Snowdrift game above with 30% bots:

| Intensity $\beta$ | Defecting bots | Cooperating bots |
|---|---|---|
| 1 | 0.17 | 1.00 |
| 5 | 0.68 | 0.77 |
| 20 | 0.87 | 0.64 |
| 100 | 0.97 | 0.60 |

(Entries: share of cooperators among ordinary players.) Weakly selective players mainly copy what they see, so cooperating bots spread cooperation. Strongly selective players look at payoffs, and the crowding-out effect wins. Guo et al. report the same reversal. In the Stag Hunt both effects help each other: cooperating bots that are only met must make up $x^\ast = \frac{1}{3}$ of the population, but if they are also copied, 6.6% are enough at $\beta = 5$ and 1.6% at $\beta = 1$ (Figure 6d).

**Consequence for experiments.** "Do bots increase cooperation?" has no general answer. One has to say which game, how strongly people respond to payoffs, and whether they can recognise and imitate the bots.

## 6.5 Where to place them, and how much noise they need

In networks the position matters. Guo et al. find that ten agents placed on the best-connected nodes change the behaviour of a whole network, while ten randomly placed agents have little influence. Module 08 explains why: hubs meet, and are copied by, many others.

Bots can also help without any preference for cooperation. Shirado & Christakis (2017) let groups of people solve a colouring problem on networks of 20 nodes. In some groups three bots took part. According to the abstract, bots with a small amount of random behaviour in central positions made the groups faster: the median solution time fell by 55.6%. The noise of a few helped the others to leave poor arrangements, just as temperature removed the inferior equilibrium in Section 3.3 and sampling noise did in Section 5.7.

## 6.6 Learners among imitators

Bots with a fixed rule are the simplest case. Let a share $s$ of the population consist of **individual learners** who find out by themselves what pays, and let the others imitate everybody. In the donation game a softmax learner cooperates with probability $p = 1/(1 + e^{\beta c})$. The imitators then rest where

```math
(1 - x)\bigl[(1 - s)x + s p\bigr]F_- = x\bigl[(1 - s)(1 - x) + s(1 - p)\bigr]F_+ .
```

For $\beta = c = 1$ learners cooperate with probability $0.27$, and the imitators cooperate less:

| Share of learners $s$ | 0.05 | 0.2 | 0.5 | 1 |
|---|---|---|---|---|
| cooperation of imitators | 0.008 | 0.030 | 0.070 | 0.119 |

In the last column a single imitator is surrounded by learners. Then $x/(1 - x) = \frac{p}{1 - p}\cdot\frac{F_-}{F_+} = e^{-2\beta c}$. The imitator applies the payoff test a second time to behaviour that has already passed it once. **Imitation of learners is selection squared.** If mistakes are what keeps cooperation alive, imitators remove them.

## 6.7 A checklist for hybrid models

1. **Game.** Which sign has the reply to cooperation, positive (Stag Hunt) or negative (Snowdrift)?
2. **Contact.** Do ordinary players meet the bots, copy them, or both?
3. **Counting.** Share of the whole population ($z$) or number per ordinary player ($y$)?
4. **Intensity.** Results for weak and strong selection can be opposite.
5. **Position and noise.** Hubs, central nodes and small random errors change the outcome.
6. **Target.** Report the behaviour of the ordinary players and the total separately. Crowding out is invisible in the total.

## Key takeaways

- Copied cooperators spread cooperation even against payoffs; everybody follows if their share exceeds $1 - e^{-\beta c}$.
- Bots that are only met act as a shift of the population state: humans compensate them in the Snowdrift game and are tipped by them in the Stag Hunt.
- The same bots can help under weak selection and harm under strong selection.
- In finite populations the threshold separates short waiting times from exponentially long ones.
- Imitators of learners make fewer cooperative mistakes than the learners themselves.

**Code.** `learners.hybrid`: `speed`, `rest_points`, `zealot_level`, `critical_zealots`, `bots_for_full_cooperation`, `absorption_time`, `learners_among_imitators`. **Tests.** `tests/test_learners.py`.
