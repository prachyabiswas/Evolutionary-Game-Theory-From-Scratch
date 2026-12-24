# 01 · Revision protocols: from individual rules to population dynamics

**Goal.** Describe how individuals change strategy by one object, the revision protocol, derive the population dynamics that every protocol generates, and see which properties belong to which family of rules.

## 1.1 The missing half of a model

A game says what people earn. It does not say what they do about it. A complete model needs a second ingredient: *when* do players reconsider, *what* do they look at, and *how* do they choose? Module 04 answered these questions once, with proportional imitation. This module treats the answer as a variable.

Every player receives revision opportunities at random times, at rate 1. When a player with strategy $i$ gets such an opportunity in a population with shares $x$ and payoffs $f = Ax$, she switches to strategy $j$ at rate

$$
\rho_{ij}(f, x) \ge 0 .
$$

The matrix $\rho$ is the **revision protocol** (Sandholm 2010).

## 1.2 The mean dynamic

In a large population the expected change of the share of $j$ is inflow minus outflow:

$$
\dot x_j = \sum_{i} x_i \rho_{ij} - x_j \sum_{i} \rho_{ji} .
$$

This is the **mean dynamic** of the protocol. Chapter 06 shows how well it describes a finite population. The code in `updating.protocols.mean_dynamics` contains nothing but this formula; all dynamics of the module are obtained by inserting different matrices $\rho$.

*Worked example: imitation driven by dissatisfaction.* A player reconsiders with a rate that falls with her payoff, $K - f_i$, and then copies a random player: $\rho_{ij} = x_j (K - f_i)$ with $K$ larger than all payoffs. Then

$$
\dot x_j = \sum_i x_i x_j (K - f_i) - x_j (K - f_j) \sum_i x_i = x_j (K - \bar f) - x_j (K - f_j) = x_j (f_j - \bar f) .
$$

The replicator equation again, although nobody ever compares two payoffs. Different behaviour can lead to the same population dynamics.

## 1.3 The main protocols

Write $[z]^{+} = \max(z, 0)$.

| Protocol $\rho_{ij}$ | Behaviour | Mean dynamic |
|---|---|---|
| $x_j [f_j - f_i]^{+}$ | meet a player, copy in proportion to the gain | replicator |
| $x_j (K - f_i)$ | leave when dissatisfied, copy anybody | replicator |
| $x_j / (1 + e^{-\beta (f_j - f_i)})$ | meet a player, copy with the Fermi probability | Fermi, Chapter 02 |
| $1/(1 + e^{-\omega(\alpha - f_i)})$, divided by $n-1$ | leave when below the aspiration level | aspiration, Chapter 03 |
| 1 for the best reply, 0 otherwise | choose the best strategy | best response, Chapter 04 |
| $e^{\beta f_j} / \sum_k e^{\beta f_k}$ | choose good strategies more often | logit, Chapter 04 |
| $[f_j - f_i]^{+}$ | consider all strategies, switch in proportion to the gain | Smith, Chapter 05 |
| $[f_j - \bar f]^{+}$ | switch to strategies above the average | Brown–von Neumann–Nash, Chapter 05 |

Only two differences separate the first line from the line of the Smith dynamic: the factor $x_j$. It stands for *meeting* somebody who plays $j$, and it divides the table into two families.

## 1.4 Imitation versus innovation

| Property | Imitative rules (factor $x_j$) | Direct rules (Smith, BNN, best response) |
|---|---|---|
| Can an unused strategy appear? | no | yes |
| Rest points | equal payoffs among the strategies present | exactly the Nash equilibria |
| Strictly dominated strategies | die out under the replicator equation | can survive (Chapter 05) |
| Information needed | payoff of one other player | payoffs of strategies nobody may have tried |

*Example.* In the Prisoner's Dilemma, a population of cooperators is a rest point of every imitative rule: there is nobody to copy defection from. Under a direct rule a single player who thinks about the alternative starts the collapse. The absence of defection in an imitation model is therefore not evidence of stability. This is the practical reason to add mutation or exploration to imitation models.

Both families share **positive correlation**: shares and payoffs move in the same direction on average,

$$
\sum_i \dot x_i f_i \ge 0 .
$$

For the replicator equation the sum is the variance of payoffs. Aspiration and logit dynamics need not have this property near their rest points, because they contain errors by design.

## 1.5 How much does a player need to know?

The rules can be ordered by the information they use.

1. **Aspiration:** own payoff only.
2. **Imitation:** own payoff, and the strategy and payoff of one other player.
3. **Smith, BNN, logit, best response:** payoffs of all strategies in the current population, including strategies that are not in use.

Du et al. (2014, paper 39) make this ordering the motivation of their work: learning from one's own aspiration needs less knowledge of the strategic environment than imitation does. The choice of a rule is thus a statement about cognition and about the visibility of payoffs, not a technical detail.

## 1.6 Where this appears in the literature

Perc et al. (2017, paper 5) review public goods games and base almost all results on imitation with the Fermi rule. They mention the logit rule as an alternative in which a player asks what she would earn after a change even if nobody around her plays the other strategy, and call it an *innovative* dynamic. Traulsen & Glynatsi (2023, paper 7) list the exact way in which individuals copy others among the many modelling assumptions that shape results but are often left implicit, and note that different fields prefer different dynamics by tradition. The rest of this module shows in small models when such choices matter and when they do not.

## Key takeaways

- A revision protocol $\rho_{ij}(f, x)$ plus a game determines the population dynamics through inflow minus outflow.
- The replicator equation belongs to several behavioural stories, and small changes of the story leave it.
- Imitative rules cannot create strategies and can rest at states that are not equilibria; direct rules rest exactly at Nash equilibria.

**Code.** `updating.protocols`. **Tests.** `test_protocols.py` (conservation, replicator equivalences, Nash stationarity, positive correlation).
