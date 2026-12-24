# 06 · Repeated Games and the Shadow of the Future

**Goal.** Show how repetition can turn cooperation into an equilibrium, and compute how much the future must matter, in terms of greed and fear.

## 6.1 Discounting

Two players repeat a $2\times2$ game. After every round there is another one with probability $\delta \in (0, 1)$, the **continuation probability** or **discount factor**. The expected number of rounds is $1/(1-\delta)$. If a player earns $u_t$ in round $t = 0, 1, 2, \dots$, the normalised total

```math
U = (1 - \delta)\sum_{t=0}^{\infty}\delta^t u_t
```

is an average per round, comparable with $R, S, T, P$. A useful special case: a stream that pays $u_0$ once and then $v$ forever has $U = (1-\delta)u_0 + \delta v$.

## 6.2 Three strategies

- **Grim**: cooperate; after the first defection by anyone, defect forever.
- **Tit-for-Tat (TFT)**: cooperate first, then copy the co-player's last move.
- **Win-Stay Lose-Shift (WSLS)**: cooperate if both players made the same move in the last round, otherwise defect.

When both players use the same one of these strategies they cooperate in every round and earn $R$. When is it unprofitable to deviate?

**Grim.** The best deviation is to defect now and forever: $T$ once, then $P$. It does not pay if

```math
R \ge (1-\delta)T + \delta P \quad\Longleftrightarrow\quad \delta \ge \frac{T - R}{T - P} .
```

**TFT.** The same deviation gives the same condition. But against TFT one can also return to cooperation at the price of one sucker's payoff, and then defect again: the stream $T, S, T, S, \dots$ has the value $(T + \delta S)/(1 + \delta)$. It does not pay if

```math
R(1 + \delta) \ge T + \delta S \quad\Longleftrightarrow\quad \delta \ge \frac{T - R}{R - S} .
```

**WSLS.** After a defection against WSLS both players defect once and then cooperate again. The deviator gets $T, P$ and is back at the start. This does not pay if

```math
R(1 + \delta) \ge T + \delta P \quad\Longleftrightarrow\quad \delta \ge \frac{T - R}{R - P} .
```

These bounds are classical: those for TFT go back to Axelrod (1984). The programme `best_memory_one_deviation` confirms all three numerically. It computes the best possible reply to each strategy exactly, by trying every deterministic memory-one plan, and finds that a profitable deviation exists just below each threshold and none just above it.

## 6.3 The thresholds in terms of greed and fear

Use $T - P = (T - R) + (R - P)$ and $R - S = (R - P) + (P - S)$, and divide by $R - P$:

```math
\delta_{\text{Grim}} = \frac{D_g'}{1 + D_g'}, \qquad
\delta_{\text{TFT}} = \max\left\{\frac{D_g'}{1 + D_g'},\; \frac{D_g'}{1 + D_r'}\right\}, \qquad
\delta_{\text{WSLS}} = D_g' .
```

Written this way the conditions are easy to compare (Figure 3a).

1. **Greed is what repetition has to overcome.** All thresholds vanish as $D_g' \to 0$.
2. **Fear helps Tit-for-Tat.** The second bound decreases with $D_r'$. If the sucker's payoff is only slightly below $P$, alternating is a cheap way to cheat a TFT player.
3. **Order.** For $D_r' \ge 0$, $\delta_{\text{Grim}} \le \delta_{\text{TFT}} \le \delta_{\text{WSLS}}$: the more forgiving the strategy, the more patience it needs.
4. **WSLS has a limit.** For $D_g' \ge 1$ no discount factor makes it an equilibrium. One round of mutual defection is then too mild a punishment.

**Worked examples.**

| Game | $D_g'$ | $D_r'$ | Grim | TFT | WSLS |
|---|---|---|---|---|---|
| $R, S, T, P = 3, 0, 5, 1$ | 1 | 0.5 | 0.5 | 0.667 | 1 |
| donation game $b = 3$, $c = 1$ | 0.5 | 0.5 | 0.333 | 0.333 | 0.5 |
| $1, -0.3, 1.4, 0$ | 0.4 | 0.3 | 0.286 | 0.308 | 0.4 |
| $8, 0, 10, 5$ (paper 48) | 0.667 | 1.667 | 0.4 | 0.4 | 0.667 |

For the donation game, $D_g' = D_r' = c/(b - c)$, and the first two thresholds become $c/b$. This is the rule $\delta \gt c/b$ for direct reciprocity, one of the five rules of Module 07. For WSLS the condition is $\delta \ge c/(b-c)$, which can be met only if $b \gt 2c$.

![Critical discount factors and unequal players](../figures/fig03_repeated_games.png)

**Figure 3.** (a) Critical discount factors of three strategies against greed. For Tit-for-Tat two levels of fear are shown. Above the dotted line no discount factor suffices. (b) The threshold for full cooperation in the two-player public goods game of Section 5.4, against player 1's share of the total endowment. Dots mark the most cooperative splits: equal shares for equal productivities, and a larger share for the more productive player otherwise.

## 6.4 The folk theorem

Cooperation is not the only thing repetition makes possible. Call a payoff pair *feasible* if it is an average of the four outcomes of the game, and *individually rational* if each player gets at least $P$ in the Prisoner's Dilemma (what she can secure by defecting).

**Folk theorem (informal).** Every feasible pair of payoffs above $(P, P)$ can be supported by an equilibrium of the repeated game if $\delta$ is close enough to 1.

So repetition does not predict cooperation. It makes cooperation *possible*, along with many other outcomes. Selecting among them is a question for evolutionary dynamics: which strategies spread, which resist invasion, which recover from errors. This is where Modules 06 and 07 pick up, with the strategies of papers 23–26.

## 6.5 A known last round

If both players know that the game ends after round $n$, the argument collapses from the end. In the last round there is no future, so both defect. Then nothing can be gained by cooperating in round $n - 1$ either, and so on back to the first round. In the only subgame-perfect equilibrium of the finitely repeated Prisoner's Dilemma everybody always defects.

Akata et al. (2025, paper 48) let language models play exactly such games: ten rounds, with the length announced. Theory therefore predicts defection throughout. GPT-4 instead started by cooperating and switched to permanent defection after a single defection by the other side, even if the other side cooperated ever after. In the terms of this chapter it behaved like Grim. When told that the other player sometimes makes mistakes, it began to cooperate again.

## 6.6 Where this appears in the literature

- **Exact payoffs of repeated games (papers 23, 24, 26, 34).** `discounted_payoffs` computes $U = (1-\delta) v_0 (I - \delta M)^{-1}u$ from the $4\times4$ transition matrix $M$ between the outcomes CC, CD, DC, DD. For $\delta \to 1$ this becomes the stationary payoff of Module 01 (Section 9.6).
- **Unequal players (paper 34).** The condition of Section 5.4 is Grim's threshold for $n$ players with different endowments and productivities. With errors, Hauser et al. find that Grim matters less, and that cooperation evolves when WSLS is an equilibrium.
- **The environment can carry the memory (paper 25).** In the stochastic games of Hilbe et al. (2018) defection changes which game is played next. That adds a cost of defection which needs no strategy to deliver it (Module 07).

## Key takeaways

- Repetition works by making today's gain from defection smaller than tomorrow's loss.
- Critical discount factors are simple functions of $D_g'$ and $D_r'$: $D_g'/(1+D_g')$ for Grim, the larger of that and $D_g'/(1+D_r')$ for Tit-for-Tat, and $D_g'$ for Win-Stay Lose-Shift.
- The folk theorem says that repetition allows cooperation but does not select it.
- A commonly known last round destroys the argument.

**Code.** `classical.repeated`: `grim_threshold`, `tft_threshold`, `wsls_threshold`, `discounted_payoffs`, `best_memory_one_deviation`. **Tests.** `test_critical_discount_factors`, `test_threshold_ordering`, `test_discounted_payoffs_match_direct_summation`.
