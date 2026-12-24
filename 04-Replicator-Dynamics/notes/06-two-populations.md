# 06 · Two populations and asymmetric games

**Goal.** Extend the replicator equation to players in different roles, understand why mixed equilibria lose their stability there, and separate two meanings of the word "asymmetric".

## 6.1 The bimatrix replicator equation

Players of population 1 (owners, buyers, males) meet players of population 2 (intruders, sellers, females). The payoff matrices are $A$ and $B$; the shares are $x$ and $y$:

$$
\dot x_i = x_i \left[ (Ay)_i - x \cdot A y \right], \qquad \dot y_j = y_j \left[ (B^\top x)_j - x \cdot B y \right] .
$$

Each population imitates within itself but is paid by the other. The log-ratio rule holds in each population separately. The folk theorem carries over with one important change, which is the subject of the next section.

## 6.2 Two strategies each: only saddles and centres

With two strategies per role, let $x$ and $y$ be the shares of the first strategies. The equations become

$$
\dot x = x (1-x) \left[ \alpha (y - y^\ast) \right], \qquad \dot y = y (1-y) \left[ \beta (x - x^\ast) \right],
$$

with $\alpha = a_{11} - a_{21} - a_{12} + a_{22}$, $\beta = b_{11} - b_{12} - b_{21} + b_{22}$, $y^\ast = (a_{22} - a_{12})/\alpha$ and $x^\ast = (b_{22} - b_{21})/\beta$.

The change of $x$ does not depend on the *deviation* of $x$ itself, so the Jacobian at $(x^\ast, y^\ast)$ has zeros on its diagonal and the eigenvalues are

$$
\lambda = \pm \sqrt{ x^\ast (1 - x^\ast) \thinspace y^\ast (1 - y^\ast) \thinspace \alpha \beta } .
$$

- $\alpha \beta \gt 0$: a **saddle**. The two populations coordinate on one of the corners.
- $\alpha \beta \lt 0$: a **centre**. The populations chase each other on closed orbits.

*Matching Pennies.* $\alpha = 4$, $\beta = -4$, $x^\ast = y^\ast = 1/2$, so $\lambda = \pm \sqrt{-1} = \pm i$: closed orbits with period close to $2\pi$ near the centre.

*Battle of the Sexes.* $A = \mathrm{diag}(2, 1)$ and $B = \mathrm{diag}(1, 2)$ give $\alpha = \beta = 3$, $y^\ast = 1/3$, $x^\ast = 2/3$ and $\lambda = \pm 2/3$: a saddle.

![Two-population dynamics](../figures/fig04_two_populations.png)

**Figure 3.** (a) Matching Pennies: closed orbits around the mixed equilibrium. (b) Battle of the Sexes: a saddle separates the basins of the two pure conventions. (c) Hawk–Dove with $V = 2$, $C = 3$: inside one population the mixture of two thirds Hawks is stable; with two roles a tiny difference grows until one population consists of Hawks and the other of Doves.

## 6.3 Mixed equilibria never attract

**Theorem** (Hofbauer & Sigmund 1998). No interior rest point of the bimatrix replicator equation is asymptotically stable, for any number of strategies.

*Idea of the proof.* Divide the vector field by the positive function $\prod_i x_i \prod_j y_j$, which changes only the speed. The divided field has divergence zero everywhere: it neither compresses nor expands volume, like an incompressible fluid. A fluid that converges to a point from all sides would have to compress. $\square$

The test `test_rescaled_field_is_divergence_free` confirms the vanishing divergence numerically for random games of several sizes.

This is the dynamic counterpart of a static result of Module 03: in games with roles an ESS must be a strict equilibrium (Selten 1980). Figure 3(c) shows the consequence for Hawk–Dove. The same payoff matrix has a stable mixture when players cannot tell roles apart, and a pure convention ("owners fight, intruders retreat") when they can.

## 6.4 Zero-sum games: conserved information

If $B = -A$ and an interior equilibrium $(x^\ast, y^\ast)$ exists, the sum of relative entropies

$$
H = \sum_i x_i^\ast \ln \frac{x_i^\ast}{x_i} + \sum_j y_j^\ast \ln \frac{y_j^\ast}{y_j}
$$

is constant along every orbit (Akin & Losert 1984). The calculation of Chapter 03, applied to both populations, gives $\dot H = -(x^\ast \cdot Ay - x \cdot Ay) + (x \cdot A y^\ast - x \cdot A y) = x \cdot A y^\ast - x^\ast \cdot A y$. Against an interior equilibrium strategy every strategy earns the same, so both terms equal the value of the game and $\dot H = 0$. Orbits stay on level sets of $H$, never converge, and return arbitrarily close to where they started.

Mertikopoulos, Papadimitriou & Piliouras (2018, paper 44) prove that this recurrence holds for a whole class of learning algorithms and for networks of zero-sum games, not only for the replicator equation. Two learning programs that play a zero-sum game against each other in continuous time will cycle. Module 10 shows what discrete steps change.

## 6.5 A small change of the equation with large effects

Maynard Smith (1982) divided the growth rates by the mean payoff, $\dot x_i = x_i (f_i - \bar f)/\bar f$. In a single population this only changes the speed. In two populations the two divisors $\bar f_1$ and $\bar f_2$ are different functions of the state, so the orbits themselves change. For Matching Pennies with all payoffs raised by 2, the adjusted equation converges to the mixed equilibrium, while the standard equation keeps cycling. The divergence argument of Section 6.3 does not apply to the adjusted equation.

The lesson for modelling is uncomfortable: a centre is a borderline case, and small, biologically reasonable changes of the equation decide whether coexistence is stable. A paper that reports closed orbits should always test their robustness.

## 6.6 Asymmetry inside one population (paper 17)

Roles are not the only source of asymmetry. McAvoy & Hauert (2015, paper 17) distinguish two kinds inside a *single* population.

- **Ecological asymmetry.** The payoff depends on *where* a player sits, for example on the quality of the site. The place stays when the player is replaced.
- **Genotypic asymmetry.** The payoff depends on an inherited property of the player, such as strength. It is passed on with the strategy.

*Their main result* (stated for large regular networks and weak selection, for four update rules): the ecologically asymmetric game behaves like a **symmetric** game whose payoff matrix is the average over all sites. For the donation game with site-dependent benefits $b_i$ and costs $c_i$ the dynamics is governed by the mean benefit and the mean cost.

*Example.* Half of the sites have cost $c = 0.5$ and half have cost $c = 1.5$; the benefit is $b = 3$ everywhere. Under weak selection the population behaves as if all sites had $c = 1$.

*A warning from the same paper.* The averaging is exact only in the limit of weak selection. For stronger selection the arrangement of rich and poor sites matters. Genotypic asymmetry behaves differently: under genetic reproduction the type travels with the offspring and must be tracked as part of an enlarged strategy set, while under cultural imitation the strategy is copied but the type stays with the player, which leads back to the ecological case. Two models with identical payoffs can therefore evolve differently, depending on whether success spreads by reproduction or by imitation.

## Key takeaways

- In two-role games a mixed equilibrium is a saddle or a centre, never an attractor; stable outcomes are pure conventions.
- Zero-sum games conserve relative entropy, which makes learning dynamics recurrent.
- Dividing by the mean payoff is harmless in one population and changes the outcome in two.
- Asymmetry tied to places averages out under weak selection; asymmetry tied to players depends on how strategies spread.

**Code.** `replicator.bimatrix`. **Tests.** `test_replicator_special.py` (eigenvalues, conserved quantity, zero divergence, adjusted dynamics).
