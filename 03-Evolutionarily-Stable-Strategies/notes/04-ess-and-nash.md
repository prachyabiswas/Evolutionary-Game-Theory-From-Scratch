# 04 · ESS and Nash Equilibrium

**Goal.** Place the ESS among the equilibrium concepts, learn how many ESS a game can have, and see what happens in asymmetric and repeated games.

## 4.1 The hierarchy

For symmetric games,

```math
\text{strict equilibrium} \;\Longrightarrow\; \text{ESS} \;\Longrightarrow\; \text{NSS} \;\Longrightarrow\; \text{symmetric Nash equilibrium} .
```

Each step was proved in Chapter 02. No arrow can be reversed:

| Example | Strategy | Is | Is not |
|---|---|---|---|
| Hawk–Dove, $V \lt C$ | $h = V/C$ | ESS | strict (mixed equilibria never are) |
| standard Rock–Paper–Scissors | $(\tfrac13, \tfrac13, \tfrac13)$ | NSS | ESS |
| matrix of Section 1.4 | strategy 1 | Nash equilibrium | NSS |

**Rock–Paper–Scissors in detail.** Let a win pay $a$ and a loss cost $b$:

```math
A = \begin{pmatrix} 0 & -b & a \\ a & 0 & -b \\ -b & a & 0 \end{pmatrix}.
```

1. By symmetry $x = (\tfrac13, \tfrac13, \tfrac13)$ is an equilibrium in which every strategy earns $(a - b)/3$. So every $y$ is a best reply to $x$, and the second ESS condition must hold for all of them.
2. $u(x, y) = (a - b)/3$ for every $y$, because each column of $A$ sums to $a - b$. And $u(y, y) = (a - b)(y_1y_2 + y_2y_3 + y_3y_1)$.
3. Hence $u(x, y) - u(y, y) = (a - b)\bigl[\tfrac13 - (y_1y_2 + y_2y_3 + y_3y_1)\bigr]$. From $1 = (\sum_i y_i)^2 = \sum_i y_i^2 + 2(y_1y_2 + y_2y_3 + y_3y_1)$, the bracket equals $\tfrac12\sum_i (y_i - \tfrac13)^2 \ge 0$, with equality only at $y = x$.

So $x$ is an ESS if $a \gt b$, only neutrally stable if $a = b$, and not even that if $a \lt b$. In the last case the game has **no ESS at all**.

## 4.2 How many ESS can there be?

**Theorem (Haigh 1975).** If $x$ is an ESS and $y \ne x$ is a symmetric equilibrium, then the support of $y$ is not contained in the set of best replies to $x$. In particular the support of one ESS never contains the support of another.

*Proof.* Suppose every strategy used by $y$ is a best reply to $x$. Then $u(y, x) = u(x, x)$, and the second ESS condition gives $u(x, y) \gt u(y, y)$. So $y$ is not a best reply to itself. $\square$

Consequences:

1. **An interior ESS is the only ESS**, and the only symmetric equilibrium.
2. A finite game has finitely many ESS, at most one per support.
3. A pure ESS $i$ rules out every ESS that uses $i$ in a mixture.

## 4.3 Existence

- **Two strategies: always.** Subtract column constants so that $A$ has diagonal $(\alpha_1, \alpha_2)$ and zeros elsewhere. If $\alpha_1 \gt 0$ or $\alpha_2 \gt 0$, the corresponding pure strategy is strict. If both are negative, the mixture is an ESS (it is a Hawk–Dove game). Only $\alpha_i = 0$, a set of measure zero, can fail.
- **Three or more: not always**, as Rock–Paper–Scissors with $a \lt b$ shows. How often this happens in random games is computed in Chapter 05.

When there is no ESS the population may cycle forever. Module 04 studies such cycles.

## 4.4 Two populations and asymmetric games

In many conflicts the two sides have different roles: males and females, buyers and sellers, hosts and parasites. If every individual knows its role, a strategy says what to do in each role, and it is natural to write it as a pair $(x, y)$.

**Theorem (Selten 1980).** In an asymmetric contest with known roles, an ESS is always a **strict** equilibrium, and therefore pure in each role.

*Idea.* Suppose $x$ is mixed in role 1. Let a mutant use some other best reply $x'$ in role 1 and the resident strategy in role 2. A mutant and a resident never meet as "role 1 against role 1". So the mutant earns the same as a resident in every encounter, also against other mutants. It cannot be driven out, and the second ESS condition fails. $\square$

This is why the Hawk–Dove mixture disappears as soon as ownership is visible (Section 3.3), and why Matching Pennies between two populations has no ESS. In dynamic terms, mixed equilibria of two-population games are never asymptotically stable under the replicator equation (Module 04).

## 4.5 Repeated games

The repeated Prisoner's Dilemma has a very large set of strategies, and evolutionary stability becomes rare.

- **No pure strategy is an ESS** without errors if the future matters enough: for any resident there are other strategies that behave identically against it and can drift in. A suitable pair of mutants can then invade together (Boyd & Lorberbaum 1987). At best, strategies are neutrally stable.
- **Errors help.** With occasional mistakes, every history occurs sooner or later, and strategies that differ anywhere earn different payoffs. Win-Stay Lose-Shift can then be a strict equilibrium. In the simulations of Hauser et al. (2019, paper 34) cooperation evolves under noise when this is the case.
- **Partners and rivals (paper 26).** Hilbe, Chatterjee & Nowak (2018) divide the interesting strategies of the repeated game into two groups. *Partners* aim at mutual cooperation but do not accept being exploited. *Rivals* aim never to do worse than the co-player. Which group evolves depends on how strongly individuals are linked over time and on the size of the population. Module 07 develops this.
- **Robustness instead of stability (paper 24).** Stewart & Plotkin (2013) ask only that no single mutant be favoured by selection in a finite population. This is weaker than ESS in one respect and better suited to small populations. Module 01 (Section 9.7) states their criterion.

## 4.6 Finite populations

With $N$ individuals a single mutant already makes up a share $1/N$, and players do not meet themselves. Nowak et al. (2004) define a strategy B to be evolutionarily stable for population size $N$ ($\mathrm{ESS}_N$) if a single A mutant (i) has a lower fitness than the residents and (ii) has a probability of taking over below $1/N$, the value for a neutral mutant. For $N = 2$ and for $N \to \infty$ these conditions reduce to simple inequalities between the payoffs; in between both are needed. Module 06 derives them.

## 4.7 Where this appears in the literature

- **Cyclic dominance (paper 3).** The review of Szolnoki et al. (2014) covers what happens when, as in Rock–Paper–Scissors, no strategy is stable: oscillations in well-mixed populations, and rotating spirals and coexistence in space.
- **Payoff matrices with exits (paper 35).** Adding the option to leave the game can create such cycles between cooperators, defectors and loners (Module 09).

## Key takeaways

- Strict $\Rightarrow$ ESS $\Rightarrow$ NSS $\Rightarrow$ Nash, and no arrow can be reversed.
- The support of an ESS contains no other equilibrium; an interior ESS is unique.
- Every generic two-strategy game has an ESS; Rock–Paper–Scissors has one only if winning pays more than losing costs.
- With known roles only strict equilibria are evolutionarily stable. In repeated games stability is fragile, and errors matter.

**Code.** `ess.stability`: `is_ess`, `find_all_ess`, `symmetric_equilibria`. **Tests.** `test_strict_equilibria_are_ess_and_ess_are_equilibria`, `test_every_two_strategy_game_has_an_ess`, `test_no_ess_support_contains_another`, `test_rock_paper_scissors_has_an_ess_only_if_winning_pays_more_than_losing`.
