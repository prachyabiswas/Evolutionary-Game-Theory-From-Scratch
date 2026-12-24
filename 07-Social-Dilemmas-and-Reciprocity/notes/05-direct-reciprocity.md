# 05 · Direct reciprocity: memory, mistakes, partners and rivals

**Goal.** Compute payoffs of strategies that react to the last round, let 16 such strategies evolve, and learn the classification into partners and rivals.

## 5.1 Memory-one strategies

A memory-one strategy cooperates with probability $p_{CC}, p_{CD}, p_{DC}, p_{DD}$ after the four outcomes of the previous round (own move first). Two such strategies define a Markov chain on the four outcomes, and the stationary distribution gives the long-run payoffs (Module 01, Section 9.6). Players make mistakes: with probability $\varepsilon$ they do the opposite of what they intended. Mistakes make the chain independent of the first round, and they decide which strategies are good.

| Strategy | $(p_{CC}, p_{CD}, p_{DC}, p_{DD})$ | After one mistake against a copy of itself |
|---|---|---|
| ALLC | $(1,1,1,1)$ | returns to cooperation at once |
| ALLD | $(0,0,0,0)$ | stays in defection |
| TFT | $(1,0,1,0)$ | alternating retaliation, until the next mistake |
| GRIM | $(1,0,0,0)$ | defection, almost for ever |
| WSLS | $(1,0,0,1)$ | one round of mutual defection, then cooperation |

**Win-Stay Lose-Shift** repeats its move after the good payoffs $T$ and $R$ and changes it after $P$ and $S$. It corrects mistakes within two rounds and exploits unconditional cooperators.

## 5.2 Evolution of sixteen strategies

There are $2^4 = 16$ deterministic memory-one strategies. We let them compete in a population of $N = 100$ with rare mutations (Module 06, Section 5.4), donation payoffs and $\varepsilon = 0.001$.

![Evolution of memory-one strategies and the set of partners](../figures/fig03_memory.png)

**Figure 3.** (a) Cooperation rate of the population against the benefit-to-cost ratio for three intensities of selection. (b) Shares of time of the main strategies for $\beta = 1$. (c) Partner strategies among reactive strategies that always reward cooperation (Section 5.4).

- For $b/c \lt 2$ ALLD and GRIM dominate and hardly anybody cooperates.
- Above $b/c = 2$ cooperation rises steeply. At $b/c = 3$ and $\beta = 1$ it reaches 99 %, and WSLS holds the population for 99 % of the time.
- TFT is never common. It helps other strategies to replace defectors, and then gives way to them because it cannot correct mistakes.

*Why 2?* A defector who deviates once from mutual WSLS gains $T - R$ in one round. In the next round both defect, which costs $R - P$. Then cooperation returns. WSLS is stable if

$$
T - R \le R - P, \qquad \text{that is} \quad D_g' \le 1 , \qquad \text{for donations } b \ge 2c .
$$

Again only the scaled greed matters. Slightly above the threshold WSLS is stable but not yet common, because it must also be *found* by a population of defectors; this takes a larger benefit or stronger selection.

## 5.3 Extortion and generosity: a short reminder

Press & Dyson (2012, paper 23) discovered strategies that enforce a linear relation between the payoffs of both players. Extortionate strategies among them guarantee their user a larger share of the surplus against any opponent. Module 01, Section 9.7, derives them. In evolving populations extortion does not last. Stewart & Plotkin (2013, paper 24) show that generous strategies are the robust ones, and Hilbe, Chatterjee & Nowak (2018, paper 26) summarise the role of extortion as that of a catalyst: extortioners never lose a direct encounter, so they can enter a population of defectors by neutral drift, and once common they are replaced by more cooperative strategies.

## 5.4 Partners and rivals (paper 26)

Hilbe, Chatterjee & Nowak propose a classification by *aims*, for games with $T + S \lt 2R$.

- **Partner.** Against a copy of itself it earns $R$. No co-player can earn more than $R$, and a co-player earns $R$ only if the partner earns $R$ too. *"Let us share the full benefit. If you do not, you will not profit."*
- **Rival.** It never earns less than its co-player, whatever the co-player does. *"I will not be beaten."*

For memory-one strategies with continuation probability $\delta$ they give exact conditions. A strategy is a partner if and only if it starts with cooperation, $p_{CC} = 1$, and

$$
\delta (T - R) \thinspace p_{DD} - \delta (R - P)(1 - p_{CD}) + (1 - \delta)(T - R) \lt 0 ,
$$

$$
\delta (T - R) \thinspace p_{DC} - \delta (R - S)(1 - p_{CD}) + (1 - \delta)(T - R) \lt 0 .
$$

It is a rival if and only if it starts with defection, $p_{DD} = 0$ and $\delta (p_{CD} + p_{DC}) \le 1$.

We checked both statements against *all* best replies. A best reply to a memory-one strategy can be found among the 32 deterministic memory-one strategies (16 rules, two first moves), so a finite search is a complete test; it agrees with the conditions for hundreds of random strategies.

**Forgiveness.** For reactive strategies that always reward cooperation and forgive a defection with probability $q$, without discounting, the partner condition is $q \lt q^\ast$ with

$$
q^\ast = \min \left( 1 - \frac{T - R}{R - S}, \thinspace \frac{R - P}{T - P} \right), \qquad \text{for donations } q^\ast = 1 - \frac{c}{b} .
$$

One should forgive, since mistakes happen, but not too often. The more valuable cooperation is, the more forgiveness one can afford (Figure 3c).

**Nobody is both.** In games of finite expected length a partner must start with cooperation and a rival with defection. A population of rivals is a population of defectors. According to the paper, partners prevail when benefits are high, populations are large and errors are rare; rivals prevail in small populations, where being better than the others is as good as being good (Module 06, Section 2.7).

## 5.5 When players are not equal

Hauser et al. (2019, paper 34) let players differ in their endowments and in their productivity. For a public goods game in which player $i$ contributes with multiplier $r_i$, full cooperation is feasible if and only if every player with a positive endowment satisfies

$$
\frac{\delta}{n} \sum_{j \ne i} r_j e_j \ge \left( 1 - \frac{r_i}{n} \right) e_i :
$$

future help from the others must outweigh the present cost of contributing. Module 02, Section 5.4, analyses this condition. Its message belongs here as well: extreme inequality always destroys reciprocity, because a player who owns nearly everything has nothing to fear from the others; but if productivities differ, *some* inequality in favour of productive players makes cooperation easier to sustain.

## 5.6 Who plays such strategies?

- **People.** Rand & Nowak (2013, paper 2, abstract only) and the review of paper 26 report that cooperation in the laboratory increases with the expected number of rounds and with $b/c$, as the theory predicts.
- **Language models.** Akata et al. (2025, paper 48) let large language models play repeated games. In the Prisoner's Dilemma GPT-4 behaves unforgivingly: after a single defection of the co-player it keeps defecting. In the terms of this chapter it plays a GRIM-like strategy, a partner that does not correct mistakes. Module 10 shows how such strategies can be estimated from data.

## Key takeaways

- With rare mistakes Win-Stay Lose-Shift is the successful cooperative memory-one strategy, provided that $D_g' \le 1$.
- Partners accept equality and punish deviations; rivals insist on not being beaten. The two sets are disjoint in games of finite length.
- The largest useful forgiveness in a donation game is $1 - c/b$.

**Code.** `reciprocity.memory`. **Tests.** `test_memory_and_norms.py` (payoffs, partner and rival conditions against all best replies, evolution).
