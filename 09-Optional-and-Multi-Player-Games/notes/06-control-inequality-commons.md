# 06 · Control, Inequality and the Commons

**Goal.** Three extensions that bring group games closer to reality. When the same group meets again and again, how much can a single member control? What changes if members are not equal? And what happens if the good itself, a forest or a fish stock, reacts to the behaviour of its users?

## 6.1 Repeated group games: one player, one line (paper 32)

Module 01 and Module 07 showed that a single player of the repeated Prisoner's Dilemma can force a linear relation between the two payoffs. Hilbe et al. (2014, paper 32) extended the result to social dilemmas with any number of players.

**Setting.** The same $n$ players meet in infinitely many rounds. A memory-one strategy is a list of probabilities to cooperate, $p_{C,j}$ after own cooperation and $p_{D,j}$ after own defection, when $j$ co-players cooperated in the last round. The payoffs in one round are $a_j$ and $b_j$ as before.

**Step 1: a law that every player obeys.** Let $v_{S,j}$ be the long-run share of rounds in which the player chooses $S$ and $j$ others cooperate. In the long run the player cooperates equally often "now" and "in the next round", so

$$
\sum_{j}v_{C,j}\thinspace(p_{C,j}-1)+\sum_jv_{D,j}\thinspace p_{D,j} = 0 .
$$

This is Akin's lemma. It holds whatever the co-players do.

**Step 2: choose the probabilities as a combination of payoffs.** Let $g$ be the player's own payoff in a state and $g^{-}$ the average payoff of the other members. Set

$$
p_{C,j} = 1+\phi\bigl[(1-s)(l-g)+(g-g^{-})\bigr], \qquad p_{D,j} = \phi\bigl[(1-s)(l-g)+(g-g^{-})\bigr] .
$$

Inserting this into Akin's lemma, and writing $\pi$ and $\pi^{-}$ for the long-run payoffs, gives

$$
\pi^{-} = s\thinspace\pi+(1-s)\thinspace l .
$$

**The player alone fixes the baseline** $l$ **and the slope** $s$ of the line on which the payoffs must lie. The co-players choose only the point on that line.

| Name | Choice | Consequence |
|---|---|---|
| fair | $s=1$ | $\pi = \pi^{-}$ |
| extortionate | $l = b_0$, $0\lt s\lt1$ | the others get only the share $s$ of the surplus over mutual defection |
| generous | $l=a_{n-1}$, $0\lt s\lt1$ | the player bears the larger part of any loss |
| equaliser | $s=0$ | the player dictates $\pi^{-} = l$ |

**Worked example: proportional Tit-for-Tat.** In the public goods game a cooperator in a group with $j$ cooperating co-players earns $c\bigl(1-\frac{j}{n-1}\bigr)$ less than the others on average, a defector earns $\frac{cj}{n-1}$ more. With $s=1$ and $\phi = 1/c$ the formulas become

$$
p_{C,j} = p_{D,j} = \frac{j}{n-1} .
$$

"Cooperate with a probability equal to the share of cooperators among the others" is a fair strategy: it guarantees the average payoff of the rest of the group, against any opponents. Figure 5a shows 250 random groups of four with such a player and with an extortionate and a generous one. All points lie exactly on the predicted lines.

![Control in groups, unequal players and a common resource](../figures/fig05_control_and_commons.png)

**Figure 5.** (a) One controlling player in a repeated public goods game with four players ($r=2.4$, $c=1$); the three co-players use random memory-one strategies. (b) Critical continuation probability for full cooperation of two players, depending on how the endowment is divided. Dots: the most favourable division. (c) A common resource with inspections (detection probability $p$, $r=0.6$, fine $0.5$); dots are the final states.

**Large groups limit control.** All probabilities must lie between 0 and 1. For the public goods game this gives

- extortion with $l=0$ requires $s \ge 1-\frac{n}{r(n-1)}$. For $r=2.4$ the largest extortion factor $1/s$ is $2.25$ in groups of four and $1.86$ in groups of ten;
- equalisers exist only for $n\le\frac{2r}{r-1}$. For $r=2.4$ this means groups of at most three;
- a generous strategy can stabilise cooperation only if it is not too generous: $s\ge\frac{n-2}{n-1}$. In large groups it must be almost fair.

Paper 32 adds that members can regain influence by forming **alliances** that use a common strategy.

## 6.2 Unequal players (paper 34)

Hauser et al. (2019, paper 34) let players differ in their income (endowment $e_i$) and in their ability (productivity $r_i$). A contribution $x_i$ (as a fraction of $e_i$) adds $r_ie_ix_i$ to the pool, which is shared equally. Everybody keeps what they do not contribute.

**When can everybody contribute everything?** The worst punishment for a deviation is that all others stop contributing for ever. Player $i$ stays honest if the loss of future contributions of the others outweighs the immediate gain. With continuation probability $\delta$ this is

$$
\frac\delta n\sum_{j\ne i}r_je_j \ge \Bigl(1-\frac{r_i}{n}\Bigr)e_i \qquad\text{for all } i .
$$

The left side grows with the endowment of the *others*, the right side with one's own. **Rich players are tempted, poor players have little to threaten with.** If all are equally productive, equal endowments are therefore best for cooperation, and extreme inequality always destroys it.

**Two players with different productivity.** Setting both conditions to equality and dividing them gives

$$
\frac{e_1}{e_2} = \sqrt{\frac{r_2(2-r_2)}{r_1(2-r_1)}}, \qquad \delta_{\min} = \sqrt{\frac{(2-r_1)(2-r_2)}{r_1r_2}} .
$$

**Worked example.** $r_1 = 1.9$ and $r_2=1.3$. With equal endowments cooperation needs $\delta\ge\frac{2-1.3}{1.9} = 0.368$; the less productive player is the weak link, because a contribution costs her most. The best division is $e_1/e_2 = 2.19$, that is 69% for the more productive player, and then $\delta\ge0.168$ is enough (Figure 5b).

So some inequality can help, but only if it is **aligned** with productivity. In the experiment of the paper, participants reached high contributions when the more productive player had the larger endowment. When the less productive player was the richer one, cooperation broke down.

## 6.3 A common resource that grows back (paper 37)

In all games so far the benefit was a constant. A fish stock is not. Chen & Szolnoki (2018, paper 37) couple a population of $N$ users with a renewable resource $y$ that grows logistically with rate $r$ and capacity $R_m$. (Module 01, Section 6.7, treats a different feedback between strategies and environment.)

- Law-abiding users take $b_l = b_m y/R_m$, violators take $(1+\alpha)$ times as much.
- Violators are detected with probability $p$ and pay the fine $\beta$.

With the share $x$ of law-abiding users,

$$
\dot x = x(1-x)\Bigl(p\beta-\alpha b_m\frac{y}{R_m}\Bigr), \qquad
\dot y = ry\Bigl(1-\frac y{R_m}\Bigr)-Nb_m\frac{y}{R_m}\bigl[1+(1-x)\alpha\bigr] .
$$

**Two numbers decide about the resource.** If all obey, the harvest rate per unit of the resource is $e_C = Nb_m/R_m$; if all violate, it is $e_D = (1+\alpha)e_C$. Compare them with the growth rate:

| Growth | Full compliance | No compliance |
|---|---|---|
| $r\lt e_C$ | resource vanishes | resource vanishes |
| $e_C\lt r\lt e_D$ | $y = R_m(1-e_C/r)$ | resource vanishes |
| $r\gt e_D$ | $y=R_m(1-e_C/r)$ | $y = R_m(1-e_D/r)$ |

The first row is the most important message of the paper: **obeying the rule is not enough if the rule itself is too generous.** With $r=0.3$ and $e_C=0.5$ strict control leads to a population of perfect citizens and an empty sea.

**What inspection achieves.** Where the resource survives, full compliance is stable if

$$
p\beta > \alpha b_m\Bigl(1-\frac{e_C}{r}\Bigr) .
$$

For weaker control there is a mixed state. Its resource level follows from $\dot x=0$ alone:

$$
y^\ast = \frac{p\beta}{\alpha b_m}\thinspace R_m .
$$

It depends on the institution but not on the growth rate. If nature becomes more productive, users do not leave more fish in the sea; more of them break the rule instead.

**Worked example** ($r=0.6$, $N=R_m=1000$, $\alpha=\beta=b_m=0.5$, so $e_C=0.5$ and $e_D=0.75$). The critical value is $p\beta = 0.0417$.

- $p=0.5$: full compliance, $y=167$;
- $p=0.05$: 84% compliance, $y=100$;
- $p=0.01$: 65% compliance, $y=20$, close to collapse.

Figure 5c shows the paths. With weak control the system spirals: a rich resource tempts users to violate the rule, the stock falls, violation becomes less attractive than the expected fine, and the stock recovers.

## 6.4 Three answers to one question

How can cooperation in groups survive? The chapter offers three answers: by *strategies* that make everybody's payoff depend on everybody's behaviour (6.1), by a distribution of means that keeps temptation and threat in balance (6.2), and by rules that respect the limits of the resource (6.3). Each of them fails when the group is too large, the inequality too strong, or the resource too slow.

## Key takeaways

- In repeated group games a single player can fix a line on which the payoffs lie; proportional Tit-for-Tat is fair. The scope of control shrinks with the size of the group.
- Full cooperation among unequal players requires that nobody has too much to gain from leaving. Endowments aligned with productivity help, misaligned ones harm.
- A renewable resource survives only if its growth rate exceeds the harvest rate of *law-abiding* users; with imperfect control its level is set by the expected fine.

**Code.** `repeated.group_zd`, `repeated.proportional_tit_for_tat`, `repeated.long_run_payoffs`, `repeated.critical_discount`, `commons.Commons` in `src/groups/`. **Tests.** Enforced payoff relations against random co-players in two games, the optimal division of endowments, and the stable states of the resource model.
