# 04 · The social efficiency deficit

**Goal.** Measure not only how hard it is to escape a dilemma but also how much there is to win, for games of any kind.

## 4.1 Definition

Dilemma strengths describe the temptation of an individual. They do not say what society loses. Arefin et al. (2020, paper 11) propose the **social efficiency deficit**

$$
\mathrm{SED} = \max_x \thinspace \bar \pi(x) - \bar \pi(x_{evo}),
$$

the difference between the mean payoff at the best possible composition of the population and the mean payoff at the outcome of evolution. It is the opportunity cost of leaving a society to its own dynamics. The definition needs only a mean payoff and an evolutionary outcome, so it applies to pairs, groups, networks and complicated applied models alike.

## 4.2 The deficit of all pairwise games

For $2 \times 2$ games we can compute it in general and draw it in the dilemma plane. (The general formulas are our own; paper 11 treats the three examples of Section 4.3.)

*Step 1: normalise.* Measure payoffs as $y = \frac{\pi - P}{R - P}$. Mutual defection has the value 0, mutual cooperation the value 1.

*Step 2: mean payoff.* A pair of different players earns $\frac{S + T - 2P}{R - P} = 1 + D_g' - D_r'$ together. With the difference $G = D_g' - D_r'$

$$
\bar y(x) = x^2 + (1 + G) \thinspace x(1-x) = (1 + G) x - G x^2 .
$$

*Step 3: optimum.* The derivative at $x = 1$ is $1 - G$.

- If $G \le 1$ (that is $S + T \le 2R$), full cooperation is optimal and $\bar y_{max} = 1$.
- If $G \gt 1$, the best share of cooperators is $x_m = \frac{1 + G}{2G} \lt 1$, with $\bar y_{max} = \frac{(1+G)^2}{4G} \gt 1$. Some defection is socially useful.

*Step 4: outcome of evolution.* In the Prisoner's Dilemma $\bar y = 0$, in Harmony $\bar y = 1$. In Chicken $x^\ast = \frac{\lvert D_r' \rvert}{D_g' + \lvert D_r' \rvert}$ and $G x^\ast = \lvert D_r' \rvert$, so

$$
\bar y(x^\ast) = (1 + G) x^\ast - \lvert D_r' \rvert x^\ast = (1 + D_g') \thinspace x^\ast .
$$

*Step 5: subtract.*

| Class | $\mathrm{SED}/(R-P)$, for $S + T \le 2R$ |
|---|---|
| Prisoner's Dilemma | $1$ |
| Chicken | $1 - (1 + D_g') \thinspace x^\ast$ |
| Stag Hunt | $1$ or $0$, depending on the start |
| Harmony | $0$ |

Figure 2(b) in Chapter 03 shows the result, with the Stag Hunt averaged over uniformly distributed initial states.

## 4.3 Three examples from the paper

**Donor–recipient game.** $R \gt 0$, $P = 0$, $S = -\Delta$, $T = R + \Delta$. The outcome is defection, so $\mathrm{SED} = R$. The dilemma strength is $D_g' = D_r' = \frac{\Delta}{R}$. At a fixed cost $\Delta$ the two measures are inversely proportional: *the more there is to win, the weaker the dilemma.*

**Chicken.** $S = \Delta \gt 0$ and $T = R + \Delta$. Here $D_g' = -D_r' = \frac{\Delta}{R}$, $x^\ast = \frac{1}{2}$ and $G = \frac{2\Delta}{R}$.

- If $2\Delta \le R$: $\mathrm{SED} = R - \frac{R + \Delta}{2} = \frac{R - \Delta}{2}$.
- If $2\Delta \gt R$: $\bar\pi_{max} = \frac{(R + 2\Delta)^2}{8\Delta}$, and subtracting $\frac{R+\Delta}{2} = \frac{4R\Delta + 4\Delta^2}{8 \Delta}$ leaves $\mathrm{SED} = \frac{R^2}{8\Delta}$.

*Numbers.* $R = 1$, $\Delta = 0.3$: $0.35$. $R = 1$, $\Delta = 0.8$: $0.156$; the optimum lies at $x_m = \frac{1 + 1.6}{3.2} = 0.81$.

**Linear public goods game.** Contributions $c$ are multiplied by $r$ and shared by $n$ players. For $1 \lt r \lt n$ nobody contributes, although everybody would earn $(r-1)c$ if all did: $\mathrm{SED} = (r-1)c$. It grows with $r$ until $r = n$, where contributing becomes individually rational and the deficit drops to zero.

## 4.4 How to read the two measures together

| | small dilemma strength | large dilemma strength |
|---|---|---|
| **small deficit** | no urgent problem | hard to change, little to win |
| **large deficit** | cheap improvement: a small incentive is enough | the hard cases; a mechanism is needed |

The authors stress the practical side. A large deficit is a *reason* to act and, in many families of games, also a sign that acting is feasible, because the same quantity $R - P$ appears in the denominator of the dilemma strengths. Interventions can be **intrinsic** (change the payoffs) or **extrinsic** (add a rule such as reputation or repeated encounters).

## 4.5 Three warnings

1. **A deficit of zero does not mean that all is well.** It means that the outcome of evolution is the best that the *payoffs* allow. If the optimum itself is bad, for example because a protective action is useless or too expensive, nobody loses anything compared with it. The authors show such cases in their most complex example.
2. **The best composition need not be full cooperation.** If $S + T \gt 2R$, a mixture earns more. Campaigns for universal cooperation would then reduce the mean payoff.
3. **Bistable games have two deficits.** In a Stag Hunt it is $R - P$ or 0. The average over initial states depends on the assumed distribution of these states, which should be reported.

There is also a fourth, more general point. The mean payoff treats everybody alike. A composition with a high mean can hide large differences between players, for example in Chicken, where cooperators and defectors earn the same at equilibrium but not at the optimum. Module 10 returns to fairness in learning agents.

## Key takeaways

- The social efficiency deficit is the mean payoff at the optimum minus the mean payoff at the evolutionary outcome.
- In normalised payoffs it is 1 in the Prisoner's Dilemma, $1 - (1 + D_g')x^\ast$ in Chicken and 0 in Harmony, as long as $S + T \le 2R$.
- Dilemma strength measures the obstacle, the deficit measures the prize.

**Code.** `reciprocity.deficit`. **Tests.** `test_scaling_and_deficit.py` (comparison with brute force on random games, the examples of paper 11).
