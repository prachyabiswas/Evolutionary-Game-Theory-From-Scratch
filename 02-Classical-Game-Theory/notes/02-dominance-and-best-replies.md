# 02 · Dominance and Best Replies

**Goal.** Find what a rational player would never do, use it to simplify games, and see how many steps of reasoning this takes.

## 2.1 Best replies

A strategy $x$ of the row player is a **best reply** to $y$ if no other strategy earns more against $y$: $x^\top A y \ge z^\top A y$ for all $z \in \Delta_n$.

Because $x^\top A y = \sum_i x_i (Ay)_i$ is an average of the numbers $(Ay)_i$, it can never exceed the largest of them. Two consequences follow at once:

1. some **pure** strategy is always a best reply;
2. a mixed strategy is a best reply exactly when **every pure strategy it uses is a best reply**. The set of best replies is therefore a whole face of the simplex.

The second point drives everything in Chapter 03: a player who mixes must be indifferent between the strategies used.

## 2.2 Dominance

Strategy $i$ is **strictly dominated** if some strategy $z$ (pure or mixed) earns strictly more against every choice of the opponent:

```math
\sum_k z_k\,a_{kj} > a_{ij} \qquad \text{for every } j .
```

It is **weakly dominated** if $z$ never does worse, and does strictly better against at least one $j$. In the Prisoner's Dilemma, D strictly dominates C, because $5 \gt 3$ and $1 \gt 0$.

**Dominated by a mixture only.** Take

```math
A = \begin{pmatrix} 4 & 0 \\ 0 & 4 \\ 1.5 & 1.5 \end{pmatrix}.
```

Neither of the first two rows beats the third in both columns. But the mixture $(\tfrac12, \tfrac12, 0)$ earns $2 \gt 1.5$ in both. So the third row is strictly dominated, although no pure strategy shows it.

**Testing for dominance.** Strategy $i$ is strictly dominated exactly when the largest possible margin

```math
\max_{z,\,e}\; e \qquad\text{subject to}\qquad \sum_k z_k\,a_{kj} \ge a_{ij} + e \;\;\text{for all } j, \quad z \in \Delta
```

is positive. This is a linear programme, solved in `dominating_mixture`.

## 2.3 Dominated means "never a best reply"

If $i$ is strictly dominated by $z$, then against every $y$ the strategy $z$ earns more, so $i$ is never a best reply. In two-player games the converse also holds: a strategy that is not strictly dominated is a best reply to some mixed strategy of the opponent (Pearce 1984; see Weibull 1995, Chapter 1). Deleting dominated strategies and deleting never-best-replies are the same operation.

## 2.4 Iterated elimination

A rational player does not use strictly dominated strategies. If the other player knows this, she can remove them from the game. New strategies may then become dominated, and so on.

**Worked example.** Row payoffs are listed first.

| | $c_1$ | $c_2$ | $c_3$ |
|---|---|---|---|
| $r_1$ | 4, 3 | 5, 1 | 6, 2 |
| $r_2$ | 2, 1 | 8, 4 | 3, 6 |
| $r_3$ | 3, 0 | 9, 6 | 2, 8 |

1. *Column player.* $c_3$ beats $c_2$ in every row: $2 \gt 1$, $6 \gt 4$, $8 \gt 6$. Remove $c_2$.
2. *Row player.* In the remaining columns, $r_1$ earns $(4, 6)$, $r_2$ earns $(2, 3)$ and $r_3$ earns $(3, 2)$. Now $r_1$ dominates both others. Before step 1 it did not, because of the $5$ in column $c_2$. Remove $r_2$ and $r_3$.
3. *Column player.* Only $r_1$ is left, and $3 \gt 2$. Remove $c_3$.

The survivor is $(r_1, c_1)$ with payoffs $(4, 3)$. For strict dominance the order of removal does not matter: the same strategies survive in the end. For weak dominance it can matter, which is why this module uses only the strict version.

**Elimination never removes a Nash equilibrium.** In an equilibrium each strategy used is a best reply to what the others actually play, so it is not dominated in the original game. By induction it survives every later round too. `test_elimination_never_removes_an_equilibrium` checks this on random $4 \times 4$ games.

## 2.5 How many steps do people take?

In the **guessing game**, everyone names a number between 0 and 100, and the winner is whoever comes closest to $p = 2/3$ of the average.

- No average can exceed 100, so a guess above $66.7$ is dominated. Once those are gone, guesses above $44.4$ are dominated, then $29.6$, and after $k$ rounds everything above $100(2/3)^k$ is gone. Only $0$ survives infinitely many rounds.
- Real players stop early. A **level-0** player guesses without thinking, on average $50$. A **level-1** player replies to that with $33.3$, a **level-2** player with $22.2$. Nagel (1995) found that first-round guesses in experiments cluster near these two values rather than near the equilibrium.

Full rationality is thus a statement about infinitely many steps of reasoning. Chapter 07 returns to models with few steps.

## 2.6 Where this appears in the literature

- **Dominated strategies die out, usually.** Under the replicator equation the frequency of a strictly dominated strategy goes to zero from every interior start (Module 04). Mertikopoulos & Sandholm (2016, paper 41) prove the same for a broad class of regularised learning rules: agents who never reason about dominance still stop using dominated strategies.
- **But not always.** Hofbauer & Sandholm (2011) construct game dynamics, based on simple and plausible revision rules, under which a strictly dominated strategy survives. Module 05 discusses which update rules allow this.
- **Social dilemmas (paper 48).** In the Prisoner's Dilemma family studied by Akata et al. (2025), both players have a dominant strategy, defection, and its use leads to a poor outcome for both. Dominance settles what a selfish player does. It does not settle what is good.

## Key takeaways

- A mixed strategy is a best reply only if every pure strategy in it is.
- A strategy can be dominated by a mixture even if no pure strategy dominates it; a linear programme decides.
- Iterated elimination of strictly dominated strategies gives the same result in any order and never removes a Nash equilibrium.
- People carry out only a few steps of this reasoning.

**Code.** `classical.dominance`: `dominating_mixture`, `strictly_dominated`, `iterated_elimination`; `classical.bounded`: `undominated_bound`, `level_k_guess`. **Tests.** `test_dominance_by_a_mixed_strategy_only`, `test_iterated_elimination_worked_example`, `test_elimination_never_removes_an_equilibrium`.
