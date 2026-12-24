# 06 · When the game itself changes: stochastic games

**Goal.** Add an environment that responds to the players' behaviour, compute payoffs with an eight-state Markov chain, and reproduce the finding that cooperation can evolve although it would fail in every single game.

## 6.1 The model (paper 25)

In a classical repeated game the same matrix is played for ever. Hilbe, Šimsa, Chatterjee & Nowak (2018, paper 25) let the game depend on a **state** of the environment. In their simplest example there are two states:

- the *good* state, a donation game with benefit $b_1$ and cost $c$;
- the *poor* state, a donation game with benefit $b_2 \lt b_1$ and the same cost.

Which state comes next depends on the players. Let $q_2, q_1, q_0$ be the probabilities that the next round is played in the good state after two, one or no cooperators. The leading example is $(q_2, q_1, q_0) = (1, 0, 0)$: only mutual cooperation keeps the environment good.

## 6.2 Computing payoffs

The state of the chain is the pair (environment, last outcome): $2 \times 4 = 8$ states. A memory-one strategy has a cooperation probability for each of them, so there are $2^8 = 256$ deterministic strategies. From one state to the next,

1. the environment moves according to $q$ and the number of cooperators;
2. each player reads the new environment and the last outcome and chooses.

The stationary distribution of the $8 \times 8$ matrix gives payoffs and cooperation rates. For the evolution of 256 strategies we need all $256^2 = 65\thinspace 536$ pairs; `reciprocity.memory` solves them in one vectorised call.

## 6.3 When is cooperation stable?

Suppose everybody plays Win-Stay Lose-Shift and one player defects once.

| Round | Outcome for the deviator | State | Payoff |
|---|---|---|---|
| 0 | defects against a cooperator | good | $b_1$ |
| 1 | both defect (both shift or stay with D) | irrelevant | $0$ |
| 2 | both cooperate (after mutual defection) | poor, since $q_0 = 0$ | $b_2 - c$ |
| 3 | cooperation as before | good, since $q_2 = 1$ | $b_1 - c$ |

Without the deviation the player would have earned $3(b_1 - c)$ in the first three rounds. So WSLS is stable if $b_1 + b_2 - c \le 3 (b_1 - c)$:

$$
2 b_1 - b_2 \ge 2c .
$$

Compare this with $b_1 \ge 2c$ for the good game alone. Because $b_2 \lt b_1$, the new condition is *easier* to satisfy. The deviator is punished twice: by the co-player's defection and by the deterioration of the environment. In general the condition is $(2q_2 - q_0) b_1 + (1 - 2q_2 + q_0) b_2 \ge 2c$ (paper 25, Equation 1).

![Stochastic games](../figures/fig04_stochastic_games.png)

**Figure 4.** Evolution of all pure memory-one strategies for $N = 100$, $\beta = 1$, errors of $0.001$ and $c = 1$. (a) Cooperation rate in the stochastic game and in the two games alone. (b) All eight deterministic transition rules for $b_1 = 2$, $b_2 = 1.2$. (c) Mutual cooperation in the poor state leads back to the good state with probability $q$.

## 6.4 Results

**Cooperation where both games fail** (Figure 4a). For $b_1 = 2$ and $b_2 = 1.2$ the cooperation rate is 15 % in the good game alone, 8 % in the poor game alone, and **98 %** in the stochastic game. The threshold of WSLS is at $b_1 = (2c + b_2)/2 = 1.6$, and cooperation takes over soon after it.

**The right feedback** (Figure 4b). Of the eight deterministic transition rules only two support cooperation, those with $q_2 = 1$ and $q_0 = 0$: mutual cooperation improves the environment and mutual defection damages it. What happens after unilateral defection, $q_1$, is almost irrelevant. A good state that is *always* available (rule 111) is worth less than one that must be earned (110 or 100). This agrees with the statement in the paper.

**Return should be possible but not certain** (Figure 4c). If mutual cooperation in the poor state restores the good state with probability $q$, the best value is intermediate, about one half for $b_1 = 1.9$, $b_2 = 1.4$. If the way back is certain, damaging the environment is not a serious threat; if there is no way back, one mistake ruins the game for ever.

## 6.5 Relation to other feedback models

Three kinds of environmental feedback appear in this repository.

| Model | Who changes the environment | Time scale | Typical outcome |
|---|---|---|---|
| Stochastic games (paper 25) | the two players of a repeated game | one round | cooperation or defection |
| Weitz et al. (2016, paper 36), Tilman et al. (2020, paper 38) | the whole population | slow, continuous | oscillating tragedies, limit cycles |
| Punishment with resources (Chen & Szolnoki 2018, paper 37) | population and inspectors | slow | depends on growth of the resource, Module 09 |

In the first model the threat works because the *same* players suffer the consequences. In the others the consequences are shared by everybody, so the environment is itself a public good, and the feedback can produce cycles instead of cooperation (Module 01, Sections 5.7 and 6.7). Su et al. (2019, paper 19) carry the idea of game transitions to networks: on a graph the game played on each edge changes with the behaviour of its two players, which again promotes cooperation. Module 08 returns to it.

## Key takeaways

- A stochastic game is a Markov chain on environment and last outcome; WSLS is stable if $2b_1 - b_2 \ge 2c$ when only mutual cooperation keeps the environment good.
- Cooperation can evolve in a changing environment although it fails in each of the component games.
- The effective rule is: improve after mutual cooperation, deteriorate after mutual defection, and let recovery be likely but not certain.

**Code.** `reciprocity.memory`. **Tests.** `test_memory_and_norms.py` (comparison with the single games, threshold of WSLS).
