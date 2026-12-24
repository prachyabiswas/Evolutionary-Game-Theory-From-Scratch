# 03 · Rest points, stability and the folk theorem

**Goal.** Connect the dynamics with the equilibrium concepts of Modules 02 and 03: which rest points are Nash equilibria, which equilibria are attractors, and what remains true when the dynamics never comes to rest.

## 3.1 Rest points

$\dot x_i = x_i (f_i - \bar f)$ vanishes for every $i$ exactly when **all strategies that are present earn the same payoff**. For each set of strategies there is, generically, at most one such state, found from a linear system. `replicator.core.rest_points` goes through all subsets.

Every symmetric Nash equilibrium is a rest point, since all strategies in use are best replies and earn the same. The converse fails: every corner of the simplex is a rest point, also in the Prisoner's Dilemma, where all-C is no equilibrium. At a rest point that is not an equilibrium, some *absent* strategy would do better.

## 3.2 The folk theorem of evolutionary game theory

**Theorem** (see Hofbauer & Sigmund 1998, 2003).

1. A symmetric Nash equilibrium is a rest point.
2. If an interior orbit converges to $p$, then $p$ is a Nash equilibrium.
3. If a rest point $p$ is stable, it is a Nash equilibrium.
4. If $p$ is a strict Nash equilibrium, it is asymptotically stable.

*Proof of 2 and 3.* Suppose $p$ is a rest point but no equilibrium. Then some strategy $i$ with $p_i = 0$ has $f_i(p) \gt \bar f(p)$. By continuity there are a neighbourhood $U$ of $p$ and a number $\varepsilon \gt 0$ with $f_i - \bar f \gt \varepsilon$ in $U$. As long as an orbit with $x_i(0) \gt 0$ stays in $U$, its share $x_i$ grows faster than $e^{\varepsilon t}$. So it cannot stay in $U$, which contradicts convergence and stability alike. $\square$

*Proof of 4.* A strict equilibrium is a corner $e_i$ with $a_{ii} \gt a_{ji}$ for all $j \ne i$. Near $e_i$ every other strategy has $\dot x_j \approx x_j (a_{ji} - a_{ii})$ with a negative coefficient, so all invaders decay exponentially. $\square$

The proof of part 4 contains a formula worth remembering:

$$
\text{eigenvalues at the corner } e_i : \quad a_{ji} - a_{ii} \quad (j \ne i) .
$$

They are the payoff advantages of a rare mutant $j$ in a population of $i$.

## 3.3 Every ESS is an attractor

**Theorem** (Taylor & Jonker 1978; Hofbauer, Schuster & Sigmund 1979; Zeeman 1980). An evolutionarily stable strategy $p$ is an asymptotically stable rest point. If $p$ is in the interior, every interior orbit converges to it.

*Proof.* Use the relative entropy of $p$ with respect to the current state,

$$
H(x) = \sum_i p_i \ln \frac{p_i}{x_i} \ge 0, \qquad H(x) = 0 \iff x = p .
$$

Along an orbit

$$
\dot H = - \sum_i p_i \frac{\dot x_i}{x_i} = - \sum_i p_i (f_i - \bar f) = - \left( p \cdot Ax - x \cdot Ax \right) .
$$

The bracket is the advantage of the ESS over the current population. By the definition of an ESS (Module 03, local superiority) it is positive for all $x \ne p$ near $p$, so $H$ decreases to 0. For an interior ESS the inequality holds in the whole simplex. $\square$

The proof has an information-theoretic reading: selection reduces the information that separates the population from the ESS, at a rate equal to the payoff advantage of the ESS.

## 3.4 The converse is false: a worked example

Take

```math
A = \begin{pmatrix} 0 & 6 & -4
\\ -3 & 0 & 5
\\ -1 & 3 & 0 \end{pmatrix} .
```

*The centre is a rest point.* All three rows add up to 2, so at $m = (1/3, 1/3, 1/3)$ every strategy earns $2/3$.

*It is asymptotically stable.* For a displacement $v$ with $\sum v_i = 0$ the linearisation is $Jv = \frac{1}{3} (Av - \text{mean of } Av)$ up to the constant that keeps the sum at zero. In the basis $v_1 = (1, -1, 0)$, $v_2 = (0, 1, -1)$ it becomes the matrix with rows $(-5/9, \thinspace 22/9)$ and $(-1/9, \thinspace -1/9)$. Its trace is $-2/3$ and its determinant $5/81 + 22/81 = 1/3$. The eigenvalues are

$$
\lambda = -\frac{1}{3} \pm i \frac{\sqrt 2}{3} ,
$$

a stable spiral.

*It is not an ESS.* An interior ESS needs $z \cdot Az \lt 0$ for all $z$ with zero sum. For $z = (1, 0, -1)$ we get $z \cdot Az = -(a_{13} + a_{31}) = 5 \gt 0$. A mutant that shifts weight from strategy 3 to strategy 1 can invade a population in which everybody plays the mixed strategy $m$.

*There is a second attractor.* At corner 1 the eigenvalues are $a_{21} - a_{11} = -3$ and $a_{31} - a_{11} = -1$: strategy 1 is a strict equilibrium and an ESS. This alone proves that $m$ is no ESS, because the support of one ESS cannot contain that of another (Module 03). Panel (c) of Figure 1 in Chapter 02 shows both basins.

The example explains a distinction that is often blurred. The ESS condition speaks about a population of identical mixed strategists facing mutants with other mixtures. The replicator equation speaks about a population of pure strategists in different proportions. The first implies stability in the second, not the other way round.

## 3.5 Dominated strategies disappear

**Theorem.** If strategy $i$ is strictly dominated, possibly by a mixture $q$, then $x_i(t) \to 0$ along every interior orbit.

*Proof.* Let $\varepsilon \gt 0$ be the smallest advantage of $q$ over $i$. By the log-ratio rule

$$
\frac{d}{dt} \left( \ln x_i - \sum_j q_j \ln x_j \right) = f_i - \sum_j q_j f_j \le -\varepsilon .
$$

The bracket tends to $-\infty$. Since $- \sum_j q_j \ln x_j \ge 0$, this forces $\ln x_i \to -\infty$. $\square$

The argument can be repeated after the dominated strategy is gone, so iterated elimination works too. It relies on imitation: Hofbauer & Sandholm (2011) show that under dynamics in which players may discover unused strategies, strictly dominated strategies can survive (Module 05). *Weakly* dominated strategies may survive even here.

## 3.6 When nothing converges: time averages

**Theorem.** If an interior orbit stays away from the boundary, then the game has an interior equilibrium, and if this is unique, the time averages of the shares converge to it.

*Proof.* Integrate the log-ratio rule and divide by $T$:

$$
\frac{1}{T} \left[ \ln \frac{x_i(T)}{x_j(T)} - \ln \frac{x_i(0)}{x_j(0)} \right] = (A z_T)_i - (A z_T)_j , \qquad z_T = \frac{1}{T} \int_0^T x(t) \thinspace dt .
$$

The logarithms stay bounded, so the left side tends to 0. At every limit point $z$ of the averages all components of $Az$ are therefore equal, which makes $z$ an interior equilibrium. $\square$

In Rock–Paper–Scissors with closed orbits the shares oscillate for ever, but over a full period each strategy is used one third of the time. The same argument underlies the results on learning in zero-sum games of papers 41 and 44: the *average* behaviour is at equilibrium although the *actual* behaviour never is.

## 3.7 Map of the implications

| Property of $p$ | Consequence |
|---|---|
| strict Nash equilibrium | ESS |
| ESS | asymptotically stable |
| asymptotically stable | stable |
| stable | symmetric Nash equilibrium |
| symmetric Nash equilibrium | rest point |

No arrow can be reversed. Counterexamples: Hawk–Dove (ESS, not strict); Section 3.4 (asymptotically stable, not ESS); the centre of Rock–Paper–Scissors with equal stakes (stable, not asymptotically); the mixed equilibrium of the Stag Hunt (equilibrium, not stable); all-C in the Prisoner's Dilemma (rest point, no equilibrium).

## Key takeaways

- A rest point means equal payoffs among the strategies present; a stable rest point must be a Nash equilibrium.
- Corner eigenvalues are invasion payoffs $a_{ji} - a_{ii}$.
- Relative entropy to an ESS decreases, so an ESS attracts; attractors need not be ESS.
- Strictly dominated strategies die out, and time averages of persistent orbits are equilibria.

**Code.** `replicator.core.rest_points`, `tangent_eigenvalues`, `jacobian`. **Tests.** `test_replicator_core.py` (random games for the folk theorem, the counterexample, dominated strategies, time averages).
