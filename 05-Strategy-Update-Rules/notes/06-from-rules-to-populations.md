# 06 · From rules to populations, and how to choose a rule

**Goal.** Simulate agents who follow a protocol, compare them with the mean dynamic, review what is known about human updating, and end with a checklist for one's own models.

## 6.1 Simulating a protocol

A population of $N$ players is described by the counts $n_1, \dots, n_k$. In a short interval $dt$ each of the $n_i$ players switches to $j$ with probability $\rho_{ij} \thinspace dt$, independently of the others. The numbers of switchers are multinomial, so one step costs only $k$ random draws, whatever the size of $N$ (`updating.agents.simulate`).

Two details matter in practice.

- **Step size.** $dt$ must be small enough that few players switch at the same time. With $dt = 1$ everybody revises simultaneously on the basis of the same old information. Synchronous updating can create oscillations that have nothing to do with the game; it acts like a delay (Module 04, Chapter 07).
- **Self-interaction.** In a finite population a player does not meet herself, so her expected payoff is $\left( \sum_j a_{ij} n_j - a_{ii} \right) / (N-1)$ and not $\sum_j a_{ij} x_j$. The difference is of order $1/N$. It matters for weak selection in small populations (Module 06).

## 6.2 How good is the mean dynamic?

![Finite populations, convergence and noise](../figures/fig05_agents.png)

**Figure 5.** (a) A Chicken game under the Fermi rule for three population sizes and the mean dynamic. (b) Mean largest deviation from the mean dynamic up to time 8, for three protocols. (c) Logit equilibria of a symmetric (blue) and a slightly asymmetric (red) coordination game against the inverse noise (Chapter 04).

*Heuristic.* In time $T$ about $N T$ independent switches happen, each changing the shares by $1/N$. Their random parts add up like a random walk, to $\sqrt{NT}/N \sim N^{-1/2}$. The simulation confirms it: the slopes in Figure 5(b) are $-0.50$, $-0.51$ and $-0.50$.

*Theorem* (Benaïm & Weibull 2003). For Lipschitz protocols and any fixed time horizon $T$ the probability that the population deviates from the mean dynamic by more than $\varepsilon$ decreases exponentially in $N$.

The words *fixed time horizon* are essential. Over very long times a finite population visits every state, crosses basins of attraction and, under pure imitation, ends in a uniform population. For these questions the mean dynamic is silent, and Module 06 takes over.

## 6.3 What do people do?

Theory needs an update rule; experiments can measure one. Traulsen et al. (2010) placed participants of a Prisoner's Dilemma experiment on a virtual lattice and recorded when they changed their strategy. Their abstract highlights that spontaneous strategy changes, which correspond to mutation or exploration, are more frequent than assumed in many models.

Traulsen & Glynatsi (2023, paper 7) draw a cautious balance. Behavioural experiments suggest that human imitation is quite different from what most models assume, and network structure does not promote cooperation in the way the models predict. Module 08 looks at these experiments (papers 12 and 14). Two consequences:

- results that hold only for one specific rule and one value of $K$ should be presented as such;
- the limit of rare mutations, convenient for calculations, may be far from human behaviour.

## 6.4 Bounded rationality in population models

Module 02 described bounded rationality inside a single player. In a population it takes three forms, which can now be ordered:

| Bound on ... | Rule | Consequence |
|---|---|---|
| information about others | aspiration | cooperation near 50 % under weak selection |
| imagination (only known strategies) | imitation | rest points that are not equilibria |
| precision of choice | Fermi with $K \gt 0$, logit | slower dynamics; merged or selected conventions |
| foresight (reply to today, not tomorrow) | all rules of this module | cycles, Shapley triangle |

None of the rules requires players to reason about each other's rationality, and yet many of them lead to Nash equilibria in simple games. That is the central claim of evolutionary game theory, and Figure 3 of Chapter 04 marks its limits.

## 6.5 Checklist: choosing and reporting a rule

1. **What can players observe?** Own payoff, payoffs of neighbours, or all strategies? This decides between aspiration, imitation and direct rules.
2. **Can new strategies appear?** If the answer is no, say so, and test the result with a small exploration rate.
3. **How strong is selection?** Report $K$ or $\beta$ *together with the scale of payoffs*. $K = 0.1$ means something different when payoffs are of order 1 or of order 100.
4. **Average or realised payoffs?** One random encounter and the mean over many encounters give different switching probabilities, because the rules are nonlinear. Traulsen, Nowak & Pacheco (2007) show that payoffs from few random encounters act like a higher temperature of selection.
5. **Synchronous or asynchronous updating?** State it.
6. **Does the conclusion depend on the rule?** Repeat the key figure with one rule from another family. Module 11 does this for the whole plane of dilemma strengths.

## Key takeaways

- A finite population follows the mean dynamic with errors of order $N^{-1/2}$ over fixed times, and not for ever.
- Measured human updating contains much more exploration than most models.
- An update rule is an assumption about information, innovation and noise; reporting all three makes models comparable.

**Code.** `updating.agents`. **Tests.** `test_protocols.py` (agreement of simulated populations with the mean dynamic for three protocols).
