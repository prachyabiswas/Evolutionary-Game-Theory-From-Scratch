# 05 · Innovative dynamics and the survival of dominated strategies

**Goal.** Meet two dynamics whose rest points are exactly the Nash equilibria, and see that this virtue has a price: they do not eliminate strictly dominated strategies.

## 5.1 Two rules that compare strategies, not players

**Smith dynamics.** A player samples a *strategy* (not a player) and switches in proportion to the gain:

$$
\dot x_j = \sum_i x_i [f_j - f_i]^{+} - x_j \sum_i [f_i - f_j]^{+} .
$$

It was invented for drivers who compare their route with alternatives (Smith 1984) and needs only pairwise comparisons.

**Brown–von Neumann–Nash (BNN) dynamics.** Players switch to strategies that do better than the average, in proportion to the excess $\varepsilon_j = [f_j - \bar f]^{+}$:

$$
\dot x_j = \varepsilon_j - x_j \sum_i \varepsilon_i .
$$

Brown & von Neumann (1950) used it to prove that zero-sum games have solutions.

## 5.2 Rest points are Nash equilibria

*Proof for BNN.* If $\sum_i \varepsilon_i = 0$, no strategy earns more than the average, which is the definition of a symmetric Nash equilibrium. Suppose instead that $E = \sum_i \varepsilon_i \gt 0$ at a rest point. Then $x_j = \varepsilon_j / E$, so every strategy in use has $\varepsilon_j \gt 0$, that is, earns more than the average of the strategies in use. That is impossible. $\square$

*Proof for Smith.* Take the strategy with the highest payoff. It has no outflow. If some strategy in use earns less, its players flow to the best one, so the best one grows. Hence at a rest point all strategies in use earn the maximum. $\square$

Compare the replicator equation, whose rest points include every corner. Direct comparison of strategies repairs this defect, because unused strategies are considered too.

Both dynamics converge globally in **stable games**, in which $z \cdot Az \le 0$ for all $z$ with zero sum (Hofbauer & Sandholm 2009). These are the games with a single convex set of equilibria, such as games with an interior ESS. Best response and logit converge there as well.

## 5.3 The feeble twin

Take Rock–Paper–Scissors with win 1 and loss 2 and add a fourth strategy: a copy of Scissors that earns $\delta \gt 0$ less than Scissors against everybody. The twin is **strictly dominated**. No rational player uses it, and the replicator equation removes it: by the log-ratio rule its share relative to Scissors falls like $e^{-\delta t}$ (Module 04).

![Survival of a dominated strategy](../figures/fig04_dominated.png)

**Figure 4.** Shares over time under (a) the replicator equation and (b) Smith dynamics for a handicap of $0.05$. (c) Long-run average share of the twin against its handicap.

Under Smith dynamics it survives (Figure 4b). The reason can be read off the flows.

- *Inflow.* Whenever Scissors is attractive, the twin is almost as attractive. Rock and Paper players switch to both at nearly the same rate. This inflow is of order 1.
- *Outflow to Scissors.* Twin players discover Scissors with a gain of only $\delta$, so this outflow is of order $\delta$.

As long as the population keeps moving, the inflow returns in every cycle. In our example the twin holds $16.7$ % of the population at $\delta = 0$ and still $9$ % at $\delta = 0.16$. Under BNN dynamics it disappears near $\delta = 0.24$; under Smith dynamics it persists at a low level for much larger handicaps.

The phenomenon is general. Hofbauer & Sandholm (2011) prove that every dynamic which satisfies four natural conditions (continuity, positive correlation, Nash stationarity and innovation) lets strictly dominated strategies survive in some games. The two ingredients are visible in the example: innovation, which feeds the twin, and a cycle, which prevents the population from reaching an equilibrium where all flows stop.

## 5.4 What this means for modelling

1. **Do not delete dominated strategies before choosing the dynamics.** Under imitation it is safe in the long run. Under innovative rules it can change the attractor.
2. **Persistence is not proof of advantage.** A behaviour that survives in data may be a dominated twin of a good one, kept alive by people who switch to it from worse options.
3. **Exploration has the same effect.** Mutation in an imitation model keeps every strategy present, at a level given by the mutation rate divided by the disadvantage (Module 10). Innovation in the sense of this chapter is payoff-driven and keeps them at much higher levels.

## 5.5 Overview of the six dynamics

| | Replicator / Fermi | Aspiration | Best response | Logit | Smith | BNN |
|---|---|---|---|---|---|---|
| Unused strategies can appear | no | yes | yes | yes | yes | yes |
| Rest points | equal payoffs in use | noisy | Nash | noisy | Nash | Nash |
| Eliminates dominated strategies | yes | no | yes | no | no | no |
| Vector field | smooth | smooth | jumps | smooth | continuous | continuous |
| Dilemma of pairs, well-mixed | defection | mixture | defection | mixture | defection | defection |

*Best response* eliminates dominated strategies because they are never best replies; it escapes the theorem above since it is discontinuous.

## Key takeaways

- Smith and BNN dynamics rest exactly at Nash equilibria and converge globally in stable games.
- In games that keep moving, innovative dynamics sustain strictly dominated strategies; the inflow does not depend on the small handicap, the outflow does.
- Which strategies may be ignored depends on the update rule.

**Code.** `updating.protocols.smith`, `updating.protocols.bnn`. **Tests.** `test_protocols.py` (Nash stationarity, survival and elimination of the twin).
