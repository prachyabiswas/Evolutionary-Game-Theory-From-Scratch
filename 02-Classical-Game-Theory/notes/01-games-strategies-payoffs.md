# 01 · Games, Strategies and Payoffs

**Goal.** Write down a game precisely, compute expected payoffs for mixed strategies, and find out which numbers in a payoff table actually matter.

## 1.1 The three ingredients

A game in **strategic form** has

1. a set of **players** $1, \dots, n$;
2. for each player a set of **strategies**;
3. for each player a **payoff** for every combination of strategies.

With two players, the payoffs fit in two matrices. If the row player uses strategy $i$ and the column player strategy $j$, they receive $a_{ij}$ and $b_{ij}$. The pair $(A, B)$ is called a **bimatrix game**. A game is **symmetric** when both players choose from the same strategies and only the choices matter, not who made them: $B = A^\top$. Most models in evolutionary game theory (EGT) are symmetric, and then the single matrix $A$ is enough.

**The Prisoner's Dilemma.** Two players each cooperate (C) or defect (D).

| | C | D |
|---|---|---|
| **C** | 3, 3 | 0, 5 |
| **D** | 5, 0 | 1, 1 |

Each cell lists the row player's payoff first. The standard names for the row player's four payoffs are $R = 3$ (reward), $S = 0$ (sucker's payoff), $T = 5$ (temptation) and $P = 1$ (punishment).

## 1.2 Five games worth knowing

| Game | Row player's payoffs | What it models |
|---|---|---|
| Prisoner's Dilemma | $T \gt R \gt P \gt S$ | cooperation is best for the pair, but defection is best for each |
| Stag Hunt | $R \gt T \ge P \gt S$ | cooperation pays only if the other cooperates too |
| Chicken (Snowdrift, Hawk–Dove) | $T \gt R \gt S \gt P$ | someone should give way, and both prefer that it is the other |
| Battle of the Sexes | two ways to coordinate, each favoured by one player | who gets the better share of a common success |
| Matching Pennies | one player wins what the other loses | pure conflict |

The first three are symmetric $2\times2$ games. The last two are not symmetric. All five appear in `classical.bimatrix.EXAMPLES`.

## 1.3 Mixed strategies and expected payoffs

A player may randomise. A **mixed strategy** is a probability vector $x = (x_1, \dots, x_n)$ over the pure strategies: a point of the simplex $\Delta_n$. If the players randomise independently with $x$ and $y$, the pair $(i, j)$ occurs with probability $x_iy_j$, so the expected payoffs are

```math
u(x, y) = \sum_{i,j} x_i\,a_{ij}\,y_j = x^\top A\,y, \qquad v(x, y) = x^\top B\,y .
```

Two readings of the same vector $x$ are possible, and the second is the one EGT uses:

- one player who chooses strategy $i$ with probability $x_i$;
- a large population in which a fraction $x_i$ of the individuals always uses strategy $i$. A randomly chosen individual then meets strategy $j$ with probability $x_j$, and strategy $i$ earns $(Ax)_i$.

**Worked example.** In the Battle of the Sexes, let both players coordinate on Opera or Match, with

```math
A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}.
```

Suppose the row player goes to the opera with probability $2/3$ and the column player with probability $1/3$.

1. They meet at the opera with probability $\tfrac23\cdot\tfrac13 = \tfrac29$ and at the match with probability $\tfrac13\cdot\tfrac23 = \tfrac29$.
2. $u = 2\cdot\tfrac29 + 1\cdot\tfrac29 = \tfrac23$, and by symmetry $v = \tfrac23$.
3. Both earn less than the $1$ that even the disadvantaged player gets when they coordinate. Chapter 03 shows that this unattractive pair is nevertheless an equilibrium.

## 1.4 Which numbers matter

Payoffs are measured on scales, and scales can be shifted and stretched. The following changes leave all best replies unchanged.

**Fact.** Let $c_1, \dots, c_m$ be any numbers and $\lambda \gt 0$. The game with $\tilde a_{ij} = \lambda a_{ij} + c_j$ gives the row player the same best replies as the game with $a_{ij}$.

*Proof.* Against any $y$, strategy $i$ now earns $\sum_j \tilde a_{ij}y_j = \lambda\sum_j a_{ij}y_j + \sum_j c_jy_j$. The last sum does not depend on $i$, and $\lambda \gt 0$ preserves the order. $\square$

So only **differences within a column** matter for the row player, up to one positive scale factor. For a symmetric $2\times2$ game, subtracting $R$ from the first column and $P$ from the second leaves

```math
\begin{pmatrix} R & S \\ T & P \end{pmatrix} \;\longrightarrow\; \begin{pmatrix} 0 & S - P \\ T - R & 0 \end{pmatrix} = \begin{pmatrix} 0 & -D_r \\ D_g & 0 \end{pmatrix}.
```

Four payoffs have become two numbers: **greed** $D_g = T - R$ and **fear** $D_r = P - S$. This is why Module 01 (Chapter 02) could classify every symmetric $2\times2$ game by two signs. Weibull (1995) uses the same reduction to sort these games into categories.

**A warning.** The reduction keeps best replies, Nash equilibria and, as Module 04 will show, the replicator dynamics up to the speed of time. It does **not** keep

- **welfare**: the total payoff changes when a column is shifted (Chapter 04);
- **behaviour in structured populations**: when some mechanism such as a network supports cooperation, two games with the same $D_g$ and $D_r$ but different $R - P$ can end with different levels of cooperation (Tanimoto 2015). That observation is the starting point of the universal scaling $D_g' = D_g/(R-P)$, $D_r' = D_r/(R-P)$ in Module 07.

## 1.5 What classical theory assumes

Classical game theory asks what **rational** players do who **know the game**, know that the others are rational, and know that everybody knows it. EGT drops these assumptions one by one.

| | Classical game theory | Evolutionary game theory |
|---|---|---|
| Who acts | a few deliberate players | a population of simple agents |
| How a strategy is chosen | by optimisation | by copying, learning or inheritance |
| What payoff means | utility | fitness, or success that others imitate |
| Solution | equilibrium of reasoning | long-run state of a dynamical process |
| Typical question | what should a player do | what will the population look like |

The surprise of the field is how often both approaches point to the same states. Modules 03 and 04 explain when and why, and Chapter 07 of this module looks at the cases where reasoning alone fails.

## 1.6 Where this appears in the literature

- **Payoff tables for language models (paper 48).** Akata et al. (2025) describe $2\times2$ games to large language models in words and let them play for ten rounds. They sort the games into families (win–win, Prisoner's Dilemma, unfair, cyclic, biased, second-best) by the structure of the payoff table. The strategic form of this chapter is all the models are told.
- **Payoffs that must be measured (papers 42, 45).** For learning agents nobody writes the table down in advance. Leibo et al. (2017) and Tuyls et al. (2018) estimate it from simulated play and then analyse the estimated game. Chapter 03 shows how errors in the table affect its equilibria.
- **Asymmetric interactions (paper 17).** McAvoy & Hauert (2015) study games in which payoffs depend on who, or where, a player is, so that $B \ne A^\top$. Module 04 returns to such games.

## Key takeaways

- A two-player game is a pair of matrices; a symmetric game needs only one.
- Expected payoffs are bilinear: $u = x^\top A y$. The vector $x$ can describe one mixing player or a whole population.
- Adding a constant to a column or scaling by a positive number never changes best replies, so a symmetric $2\times2$ game has only two strategic numbers, $D_g$ and $D_r$.
- Welfare and structured populations depend on more than those two differences.

**Code.** `classical.bimatrix`: `BimatrixGame`, `EXAMPLES`. **Tests.** `test_payoff_equivalent_games_have_the_same_equilibria`, `test_battle_of_the_sexes_mixed_equilibrium`.
