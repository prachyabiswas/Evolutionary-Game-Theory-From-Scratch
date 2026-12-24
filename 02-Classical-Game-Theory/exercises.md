# Exercises · Module 02

Try each problem before opening its solution. The code in `src/classical` can check every answer.

---

### Exercise 1 · Marks in a table (Chapters 01, 03)

Find all pure Nash equilibria of the game below. Which cells are Pareto efficient?

| | L | M | N |
|---|---|---|---|
| **T** | 1, 1 | 0, 3 | 2, 0 |
| **B** | 0, 2 | 3, 1 | 1, 4 |

<details><summary>Solution</summary>

1. Row player's best payoffs per column: L: $1$ (T); M: $3$ (B); N: $2$ (T).
2. Column player's best payoffs per row: T: $3$ (M); B: $4$ (N).
3. A pure equilibrium needs both marks. (T, L), (T, N) and (B, M) have only the row mark; (T, M) and (B, N) have only the column mark. There is no pure equilibrium, so there must be a mixed one.
4. The column player never uses L in it. She is indifferent between M and N when T has probability $\tfrac12$, and the row player is indifferent when M has probability $\tfrac14$. L would earn her $1.5$ instead of $2$. So the equilibrium is $(\tfrac12, \tfrac12)$ against $(0, \tfrac14, \tfrac34)$.
5. Pareto efficient: (B, M) with $(3, 1)$, (B, N) with $(1, 4)$ and nothing else. (T, M) $= (0, 3)$, (B, L) $= (0, 2)$ and (T, L) $= (1, 1)$ are beaten by $(1, 4)$ or $(3, 1)$. (T, N) $= (2, 0)$ is beaten by $(3, 1)$.
</details>

---

### Exercise 2 · Equivalent games (Chapter 01)

Show that the symmetric games with row payoffs $(R, S, T, P) = (3, 0, 5, 1)$ and $(1, -\tfrac12, 2, 0)$ have the same $D_g'$ and $D_r'$. Find $\lambda$ and the column constants that turn one matrix into the other.

<details><summary>Solution</summary>

1. First game: $R - P = 2$, $D_g' = (5-3)/2 = 1$, $D_r' = (1-0)/2 = \tfrac12$. Second game: $R - P = 1$, $D_g' = 1$, $D_r' = \tfrac12$. They agree.
2. Scale the first by $\lambda = \tfrac12$: $(1.5, 0, 2.5, 0.5)$. In the first column subtract $0.5$: $R = 1$, $T = 2$. In the second column subtract $0.5$: $S = -0.5$, $P = 0$.
3. Here the two column constants happen to be equal, so welfare is also the same up to scale and shift. In general only best replies are preserved.
</details>

---

### Exercise 3 · A strategy killed by a mixture (Chapter 02)

The row player's payoffs are $(6, 0)$, $(0, 6)$ and $(2, 2)$ in three rows. Is the third row strictly dominated? For which common value $v$ in the row $(v, v)$ does it stop being dominated?

<details><summary>Solution</summary>

1. The mixture $(p, 1-p)$ of the first two rows earns $(6p, 6 - 6p)$. Its smaller entry is largest at $p = \tfrac12$, where both are $3$.
2. $3 \gt 2$ in both columns, so row 3 is strictly dominated.
3. A row $(v, v)$ is strictly dominated exactly when $v \lt 3$. At $v = 3$ it equals the best mixture and is only weakly comparable; for $v \gt 3$ it is the best reply to $(\tfrac12, \tfrac12)$.
</details>

---

### Exercise 4 · Chicken with numbers (Chapters 03, 04)

For $R = 3$, $S = 1$, $T = 5$, $P = 0$ find all Nash equilibria, the stable population state, the social optimum, and the efficiency loss in units of $R - P$.

<details><summary>Solution</summary>

1. $T \gt R$ and $S \gt P$, so (C, D) and (D, C) are pure equilibria.
2. Mixed: $3x + (1-x) = 5x$ gives $x^\ast = \tfrac13$, which is the stable population state.
3. $D_g' = \tfrac23$, $D_r' = -\tfrac13$, $\kappa = 1 + \tfrac23 + \tfrac13 = 2$. Since $\kappa \le 2$, full cooperation is (just) optimal.
4. Loss $= D_g'(1 + D_r')/(D_g' - D_r') = \tfrac23\cdot\tfrac23/1 = \tfrac49$. Check: $W(x^\ast) = T x^\ast = \tfrac53$, and $(3 - \tfrac53)/3 = \tfrac49$.
</details>

---

### Exercise 5 · Which hunt? (Chapter 04)

In a Stag Hunt with $R = 5$, $S = 0$, $P = 2$, for which temptation payoffs $T$ is hunting the stag risk-dominant? What is the size of its basin of attraction at $T = 2.5$ and at $T = 4$?

<details><summary>Solution</summary>

1. Risk dominance of C: $R + S \gt T + P$, so $5 \gt T + 2$, that is $T \lt 3$.
2. $x^\ast = (P - S)/(R - S - T + P) = 2/(7 - T)$. The basin of all-C is $(x^\ast, 1]$ with length $1 - x^\ast$.
3. $T = 2.5$: $x^\ast = 0.444$, basin $0.556 \gt \tfrac12$. $T = 4$: $x^\ast = 0.667$, basin $0.333 \lt \tfrac12$. This matches step 1.
</details>

---

### Exercise 6 · A public goods game as a dilemma plane point (Chapter 05)

Two players play the linear public goods game with multiplication factor $r$. For which $r$ is $D_g' = 1$? For which $r$ does Win-Stay Lose-Shift stop being an equilibrium of the repeated game, whatever the discount factor?

<details><summary>Solution</summary>

1. $D_g' = D_r' = (2 - r)/(2(r - 1))$. Setting this equal to $1$: $2 - r = 2r - 2$, so $r = \tfrac43$.
2. WSLS needs $\delta \ge D_g'$ with $\delta \lt 1$, so it fails for every $\delta$ when $D_g' \ge 1$, that is for $r \le \tfrac43$.
3. Tit-for-Tat and Grim need $\delta \ge D_g'/(1 + D_g')$, which is $\tfrac12$ at $r = \tfrac43$. They can still support cooperation.
</details>

---

### Exercise 7 · The patience of Tit-for-Tat (Chapter 06)

For which Prisoner's Dilemmas is the *second* condition for Tit-for-Tat, the one that stops alternation, the binding one? Give an example.

<details><summary>Solution</summary>

1. The bounds are $D_g'/(1 + D_g')$ and $D_g'/(1 + D_r')$. The second is larger exactly when $D_r' \lt D_g'$: greed exceeds fear.
2. In the original payoffs, $P - S \lt T - R$, or $T + S \gt R + P$: the sum of the two unequal payoffs is larger than the sum of the two equal ones.
3. Example: $(3, 0, 5, 1)$ has $T + S = 5 \gt 4 = R + P$. The bounds are $\tfrac12$ and $\tfrac23$. For $\delta = 0.6$ permanent defection against TFT does not pay, but alternating does: $(T + \delta S)/(1 + \delta) = 5/1.6 = 3.125 \gt 3$.
</details>

---

### Exercise 8 · Three unequal contributors (Chapter 05)

Three players have equal endowments and productivities $r = (2.5, 2, 1.4)$. Find the smallest $\delta$ for which full cooperation is feasible. Who is the critical player? What happens if this player's endowment is halved?

<details><summary>Solution</summary>

1. With $e_i = 1$ the condition for player $i$ is $\delta \ge (3 - r_i)/(\sum_j r_j - r_i)$.
2. Player 1: $0.5/3.4 = 0.147$. Player 2: $1/3.9 = 0.256$. Player 3: $1.6/4.5 = 0.356$. So $\delta_c = 0.356$, set by the least productive player.
3. With $e = (1, 1, 0.5)$: player 3 needs $1.6\cdot0.5/4.5 = 0.178$. Player 1 needs $0.5/(2 + 0.7) = 0.185$. Player 2 needs $1/(2.5 + 0.7) = 0.3125$. Now $\delta_c = 0.3125$, lower than before, and player 2 has become critical.
</details>

---

### Exercise 9 · Regret of a rounded equilibrium (Chapter 03)

In Matching Pennies ($A$ with entries $\pm1$, $B = -A$) both players play $(0.55, 0.45)$ instead of $(0.5, 0.5)$. What is the regret of this profile? Compare with the bound for payoffs estimated to accuracy $\varepsilon = 0.05$.

<details><summary>Solution</summary>

1. $Ay = (0.55 - 0.45,\ -0.55 + 0.45) = (0.1, -0.1)$. The row player earns $0.55\cdot0.1 - 0.45\cdot0.1 = 0.01$ and could get $0.1$: gain $0.09$.
2. The column player earns $-0.01$ and could get $0.1$ by playing the second column: gain $0.11$.
3. The regret is the larger one, $0.11$. An equilibrium of a game estimated to within $\varepsilon = 0.05$ has regret at most $2\varepsilon = 0.1$ in the true game. A small error in the strategies and a small error in the payoffs thus cost similar amounts.
</details>
