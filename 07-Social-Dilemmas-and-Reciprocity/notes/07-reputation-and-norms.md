# 07 · Indirect reciprocity: reputations and social norms

**Goal.** Formalise what "a good reputation" means, search all simple social norms for those that stabilise cooperation, and understand why punishing a bad person must not make one bad.

## 7.1 From one number to a moral system

Chapter 01 assumed that everybody knows who deserves help. In reality somebody must *assign* reputations. The simplest assignment is **image scoring** (Nowak & Sigmund 1998): whoever helps is good, whoever refuses is bad.

Image scoring has a flaw. Suppose Alice meets Bob, who is bad. If she refuses to help him, as she should, *she* becomes bad and will not be helped next time. It is better for her to help Bob in spite of his record. Then bad players are helped, and the system loses its teeth. Refusing help to the bad is itself a costly contribution to the common good, a second-order public good.

A better norm must distinguish justified from unjustified refusal, and for this it needs to look at the *recipient* too.

## 7.2 The space of social norms

Let reputations be good (G) or bad (B) and known to everybody. A **social norm** $d$ assigns a new reputation to a donor, depending on

1. the donor's own reputation (G or B),
2. the recipient's reputation (G or B),
3. the action (help or refuse).

There are $2^3 = 8$ situations and therefore $2^8 = 256$ norms. An **action rule** says whether a donor of reputation $i$ helps a recipient of reputation $j$: $2^4 = 16$ rules. Donors may fail to help by mistake, and observers may assign the wrong reputation by mistake.

*When is an action rule stable?* Let everybody follow the rule. In every round a player is donor or recipient with probability $\frac{1}{2}$, and another round follows with probability $w$. The value of a reputation $V_G$ or $V_B$ is the expected future payoff of somebody who has it. Helping is worthwhile in a situation if

$$
w \left( V_G - V_B \right) \cdot \left[ \text{gain in the chance to be seen as good} \right] \gt c .
$$

The rule is an ESS if in all four situations the prescribed action is strictly better than the other one. Because mistakes make all situations occur, no deviation can hide.

## 7.3 The leading eight

Ohtsuki & Iwasa (2004) searched all combinations. We repeated the search: $256 \times 16 = 4096$ pairs, $b = 2$, $c = 1$, $w = 0.99$, errors of 1 %. Exactly **eight** pairs are stable with more than 90 % cooperation (each has a mirror image in which the words good and bad are exchanged). They are known as the *leading eight*.

![The eight stable norms](../figures/fig05_norms.png)

**Figure 5.** (a) The eight norms. Each column is a norm, each row a situation; G and B are the new reputations of the donor. Dark tiles are common to all eight norms. The last line shows whether a bad donor helps a bad recipient. (b) Smallest benefit-to-cost ratio at which the norms are stable against the assessment error, for $w = 0.9$.

What they have in common can be read as four moral principles:

- **Maintenance.** Helping the good is good.
- **Identification.** Refusing to help the good is bad.
- **Justified punishment.** A good person who refuses to help the bad stays good.
- **Forgiveness.** A bad person who helps the good becomes good again.

The third principle is the one that image scoring lacks. The test `test_image_scoring_is_not_stable` confirms that helping only the good is no ESS under image scoring.

## 7.4 How much must cooperation be worth?

*Without errors* the answer is the same for all eight norms. Let $D = V_G - V_B$. A bad player is a recipient with probability $\frac{1}{2}$, loses $b$ and stays bad; or she is a donor, helps and is good again:

$$
D = \frac{1}{2} (b + w D) \quad \Rightarrow \quad D = \frac{b}{2 - w} .
$$

Helping is worthwhile if $wD \gt c$, which gives

$$
\frac{b}{c} \gt \frac{2}{w} - 1 .
$$

For $w = 0.9$ the critical ratio is $1.22$. The numerical search confirms the formula for all eight norms.

*With errors* the norms separate into three groups (Figure 5b), according to what happens when two bad players meet:

| Norms | Bad donor and bad recipient | Critical $b/c$ at 10 % error | Cooperation at 10 % error |
|---|---|---|---|
| 7, 8 | must refuse and stays bad | 1.42 | 87.3 % |
| 1 to 4 | refuses and is cleared | 1.54 | 88.4 % |
| 5, 6 | must help to become good | 1.61 | 89.5 % |

The easier it is to regain a good name, the more cooperation there is after errors, and the smaller the incentive to protect one's name. Leniency and stability pull in opposite directions.

## 7.5 Simple norms (paper 27)

Two of the eight norms, numbers 1 and 2, do not use the donor's own past reputation at all. Number 1 is called *simple standing* (only refusing the good is bad), number 2 *stern judging* (help the good, refuse the bad, everything else is bad).

Santos, Santos & Pacheco (2018, paper 27) study a larger class of norms that also remember earlier reputations. From the abstract, our only source: among the norms that follow the cooperative pattern, the one that combines more than 90 % cooperation with the smallest complexity does *not* discriminate by past reputation, and its advantage becomes larger if complicated decisions carry a cost. The authors conclude that simple moral principles can sustain cooperation in complex environments. Our small search fits this picture: norms 1 and 2 are neither the most cooperative nor the most robust of the eight, but the differences are small, and they need less information than all others.

## 7.6 What the model leaves out

- **Private opinions.** We assumed that all players agree on every reputation. If observers judge independently, a single error can divide the population into camps that consider each other bad.
- **Gossip and its manipulation.** Reputations travel by language and can be falsified.
- **More than two shades.** Real reputations are graded.
- **Who enforces the norm?** Following the norm in one's *judgements* is assumed, not derived.

Rand & Nowak (2013, paper 2, abstract only) consider indirect reciprocity, together with direct reciprocity, as the environment in which human cooperative intuitions are learned.

## Key takeaways

- Image scoring fails because it punishes the punishers; stable norms must know whom a refusal concerned.
- Of 4096 combinations of norms and rules exactly eight are stable with high cooperation. They share four principles: maintenance, identification, justified punishment and forgiveness.
- Without errors cooperation needs $b/c \gt 2/w - 1$; with errors, strict norms are easier to stabilise and lenient norms more cooperative.

**Code.** `reciprocity.norms`. **Tests.** `test_memory_and_norms.py` (search over all norms, critical ratios, instability of image scoring).
