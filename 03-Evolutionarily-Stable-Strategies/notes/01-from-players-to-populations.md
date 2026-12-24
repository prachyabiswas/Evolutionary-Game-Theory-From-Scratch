# 01 · From Rational Players to Populations

**Goal.** Replace the deliberate player by a population, define fitness, and see why Nash equilibrium alone is not the right notion of stability.

## 1.1 The change of viewpoint

In 1973 Maynard Smith and Price asked why animals of the same species rarely fight to the death, although a ruthless fighter should win every contest. Their answer used games without assuming that animals reason about them. Three replacements turn classical into evolutionary game theory:

| Classical | Evolutionary |
|---|---|
| a player chooses a strategy | an individual **is** a strategy: inherited, learned or copied |
| payoff is utility | payoff is **fitness**: the expected number of offspring, or of imitators |
| a mixed strategy is a randomising player | $x$ is a **population state**: the share of each type |

Nobody optimises. Types that do better become more common, and that is all.

## 1.2 Payoff in a population

Let a large population contain the pure types $1, \dots, n$ in shares $x_1, \dots, x_n$. If individuals meet at random in pairs, type $i$ earns on average

```math
f_i(x) = \sum_j a_{ij}\,x_j = (Ax)_i ,
```

and an individual that itself plays the mixed strategy $p$ earns $u(p, x) = p^\top A x$. Two different populations can have the same $x$:

- **monomorphic**: everybody plays the same mixed strategy $x$;
- **polymorphic**: a share $x_i$ always plays the pure strategy $i$.

Opponents cannot tell the difference, so expected payoffs are the same. The distinction matters when the population changes, as Chapter 03 shows.

## 1.3 Playing the field

Contests between two individuals make payoffs linear in $x$. Often an individual instead plays against the population as a whole, and payoffs are nonlinear.

**Example: the sex ratio (Fisher 1930).** A mother produces a fraction $m$ of sons and $1 - m$ of daughters. In the population the fraction of males is $x$. Every child has one father and one mother, so all males together leave as many offspring as all females together. With population size $N$ and $K$ children in the next generation, a son leaves $K/(xN)$ children and a daughter $K/((1-x)N)$. The number of a mother's grandchildren is proportional to

```math
w(m, x) = \frac{m}{x} + \frac{1 - m}{1 - x} .
```

1. If $x \lt \tfrac12$, the first denominator is smaller, so a mother does best with sons only. That raises $x$.
2. If $x \gt \tfrac12$, daughters are better, and $x$ falls.
3. At $x = \tfrac12$ all $m$ give $w = 2$. Nobody can do better.

So the population moves to equal numbers of sons and daughters, although a herd with few males would grow faster. This argument is older than game theory. It contains the main ideas of this module: success depends on what the others do, and a population can settle where no deviant does better, whether or not this is good for the group.

## 1.4 Why Nash equilibrium is not enough

A population state that can persist must be a best reply to itself: otherwise some type does better than average and spreads. In symbols, $x$ must be a **symmetric Nash equilibrium**,

```math
u(x, x) \ge u(y, x) \qquad\text{for all } y .
```

But look at the matrix

```math
A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}.
```

If everybody plays strategy 1, a mutant playing 2 earns $1$ against residents, exactly as much as they do. Strategy 1 is a Nash equilibrium. Now let a few mutants appear. Whenever two of them meet they earn $2$, while residents always earn $1$. The mutants are at least as good in every encounter and better in some, so they take over. The equilibrium is there, but it does not hold.

The missing requirement is that the resident strategy does better **after** a small invasion has occurred. Chapter 02 turns this into a definition.

## 1.5 Where this appears in the literature

- **The origin of the field.** Traulsen & Glynatsi (2023, paper 7) analyse the citation record of evolutionary game theory. Maynard Smith's book of 1982 is the most cited work in it, and his paper with Price is among the first four. The same analysis shows how the ideas spread from biology to physics, economics and computer science.
- **Types as learned behaviour (papers 5, 39).** In models of human cooperation the type is a behaviour that can be copied, and "reproduction" is imitation (Perc et al. 2017). In aspiration dynamics (Du et al. 2014) nobody copies anybody. Module 05 compares these rules; the population viewpoint is the same.

## Key takeaways

- In evolutionary game theory a strategy is a type, payoff is success in spreading, and a mixed strategy can describe a whole population.
- Pairwise contests give payoffs that are linear in the population state; playing the field gives nonlinear ones, as in the sex ratio.
- A persistent state must be a symmetric Nash equilibrium, but some Nash equilibria are destroyed by the smallest invasion.

**Code.** `ess.stability`: `payoff`, `is_symmetric_nash`. **Tests.** `test_strict_equilibria_are_ess_and_ess_are_equilibria`.
