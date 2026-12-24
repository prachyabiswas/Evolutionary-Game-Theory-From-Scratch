# 03 · Nash Equilibrium

**Goal.** Define Nash equilibrium, compute all equilibria of a small game by hand and by algorithm, and know what an equilibrium of an estimated game is worth.

## 3.1 Definition

A pair $(x^\ast, y^\ast)$ is a **Nash equilibrium** if each strategy is a best reply to the other:

```math
x^{\ast\top} A\,y^\ast \ge x^\top A\,y^\ast \;\;\text{for all } x, \qquad\quad x^{\ast\top} B\,y^\ast \ge x^{\ast\top} B\,y \;\;\text{for all } y .
```

Nobody can gain by deviating **alone**. The equilibrium is **strict** if every deviation is strictly worse. A strict equilibrium is always pure, because a mixing player is indifferent (Chapter 02).

**Finding pure equilibria.** In each column mark the largest payoff of the row player. In each row mark the largest payoff of the column player. Cells with two marks are the pure Nash equilibria. For the Prisoner's Dilemma only (D, D) has two marks. For the Stag Hunt both (Stag, Stag) and (Hare, Hare) do. For Matching Pennies no cell does.

![Best replies in four games](../figures/fig01_best_replies.png)

**Figure 1.** Best-reply curves of the row player (blue) and the column player (orange) in the square of mixed strategies. Equilibria (dots) are the points where the curves cross. (a) One equilibrium. (b) Two pure equilibria and a mixed one. (c) Two asymmetric pure equilibria and a symmetric mixed one. (d) Only a mixed one.

## 3.2 Mixed equilibria: the indifference principle

If the row player mixes between rows 1 and 2, both must earn the same against $y^\ast = (q, 1-q)$:

```math
a_{11}q + a_{12}(1-q) = a_{21}q + a_{22}(1-q) \quad\Longrightarrow\quad q = \frac{a_{22} - a_{12}}{a_{11} - a_{21} - a_{12} + a_{22}} .
```

Notice what this says. The **column** player's probabilities are fixed by the **row** player's payoffs, and vice versa. In a mixed equilibrium each player chooses the odds that keep the other one indifferent.

**Worked example: Battle of the Sexes** ($A$ and $B$ as in Section 1.3).

1. The row player is indifferent when $2q = 1 - q$, so $q = 1/3$.
2. The column player is indifferent when $p = 2(1 - p)$, so $p = 2/3$.
3. Check: against $q = 1/3$ both rows earn $2/3$; against $p = 2/3$ both columns earn $2/3$. No deviation helps, so $(2/3, 1/3)$ is an equilibrium. It is the inefficient pair of Section 1.3.

**Worked example: Chicken** with $R = 3$, $S = 1$, $T = 4$, $P = 0$. Indifference requires $3x + (1 - x) = 4x$, so $x^\ast = 1/2$. There are also two pure equilibria, in which one player swerves and the other does not. A population without assigned roles cannot reach those, because everyone would have to know whether to be the first or the second kind of player. Module 03 shows how a visible label ("owner" and "intruder") changes this.

## 3.3 Existence

**Theorem (Nash 1950, 1951).** Every game with finitely many players and strategies has at least one Nash equilibrium, possibly mixed.

*Idea of the proof.* Let $f_i = (Ay)_i$ be the payoff of row $i$ and $\bar f = x^\top A y$ the average. Give more weight to every strategy that does better than average:

```math
x_i \;\longmapsto\; \frac{x_i + \max(f_i - \bar f,\, 0)}{1 + \sum_k \max(f_k - \bar f,\, 0)},
```

and do the same for $y$. This map is continuous and sends the set of strategy pairs, a compact convex set, into itself. By Brouwer's theorem it has a fixed point. At a fixed point some strategy $i$ in use earns at most the average, so for it the numerator gains nothing and $x_i = x_i/(1 + \sum_k\max(\cdot))$. Hence the sum is zero, no strategy beats the average, and the fixed point is a Nash equilibrium. $\square$

Read as a rule for changing $x$ step by step, this map is an evolutionary dynamic in its own right. It becomes the Brown–von Neumann–Nash dynamic of Module 05.

## 3.4 Computing all equilibria

**Support enumeration.** In a *nondegenerate* game (no mixed strategy with $k$ pure strategies in its support has more than $k$ pure best replies) both players use equally many strategies in every equilibrium. So:

1. choose a set of rows $I$ and a set of columns $J$ of the same size $k$;
2. solve the linear system "all rows in $I$ earn the same against $y$, $\sum_j y_j = 1$, $y_j = 0$ outside $J$", and the matching system for $x$;
3. keep the solution if all probabilities in the support are positive and no strategy outside the support earns more.

`support_enumeration` does this for every pair of supports. The number of pairs grows exponentially with the size of the game, so the method suits the small games of this course.

**How many equilibria?** Almost every game has an odd number of them (Wilson 1971). The test `test_generic_games_have_an_odd_number_of_equilibria` confirms it on 100 random games. In Figure 1 the counts are 1, 3, 3 and 1.

## 3.5 Zero-sum games

If $B = -A$, one player's gain is the other's loss. The row player can guarantee the payoff $\max_x\min_j (x^\top A)_j$, and the column player can hold her down to $\min_y\max_i (Ay)_i$.

**Minimax theorem (von Neumann 1928).** The two numbers are equal. Their common value $v$ is the **value** of the game.

Both sides are linear programmes, and the theorem is linear-programming duality. Equilibria of zero-sum games are therefore easy to compute, all of them give the same payoffs, and the equilibrium strategies are interchangeable. None of this holds for general games.

**Worked example.** For

```math
A = \begin{pmatrix} 2 & -1 & 1 \\ -1 & 3 & 0 \end{pmatrix}
```

`zero_sum_solution` returns the value $v = 0.6$ with $x = (0.6, 0.4)$ and $y = (0, 0.2, 0.8)$. Check: $x^\top A = (0.8,\ 0.6,\ 0.6)$, so the row player gets at least $0.6$ whatever the column player does. And $Ay = (0.6,\ 0.6)^\top$, so she cannot get more. The first column is never used, because it would give her $0.8$.

Zero-sum games are the setting in which learning dynamics fail to settle down: see Module 01 (Chapters 05, 08 and 10) and Module 10.

## 3.6 Almost-equilibria and estimated games

The **regret** of a profile is the largest amount any player could gain by deviating alone. It is zero exactly at Nash equilibria, and a profile with regret at most $\varepsilon$ is an **$\varepsilon$-Nash equilibrium**.

**Lemma.** If every entry of an estimated game $(\hat A, \hat B)$ is within $\varepsilon$ of the true game $(A, B)$, then every Nash equilibrium of the estimated game is a $2\varepsilon$-Nash equilibrium of the true game.

*Proof.* Changing every payoff by at most $\varepsilon$ changes every expected payoff by at most $\varepsilon$. So a deviation that gains nothing in the estimated game gains at most $\varepsilon + \varepsilon$ in the true one. $\square$

Tuyls et al. (2018, paper 45) use this lemma, together with a bound on the number of simulated games per entry, to make statements about games between trained agents such as AlphaGo. Module 01 (Section 10.7) works out the sample sizes. The equilibria themselves may move a lot, or even change in number, when payoffs change a little; only the regret is controlled.

## 3.7 Two interpretations

Nash gave his concept two readings in his doctoral thesis. In the **rationalistic** one, players deduce what a rational theory must recommend, and a recommendation that people want to deviate from cannot be right. In the **mass-action** one, there is a large population for each role. Individuals need not know the game. They gather experience about which strategies do well, and an equilibrium is a population state in which experience gives nobody a reason to change. EGT is the theory of the second reading: it asks whether, and how, a population gets there.

## Key takeaways

- An equilibrium is a pair of mutual best replies; in a mixed equilibrium each player makes the other indifferent.
- Every finite game has an equilibrium, and almost every game has an odd number.
- In zero-sum games, equilibria are the solutions of a pair of dual linear programmes.
- An equilibrium of a game estimated to accuracy $\varepsilon$ is a $2\varepsilon$-equilibrium of the true game.

**Code.** `classical.nash`: `support_enumeration`, `mixed_2x2`, `zero_sum_solution`; `BimatrixGame.pure_nash`, `.regret`, `.is_nash`. **Tests.** `tests/test_classical_games.py`.
