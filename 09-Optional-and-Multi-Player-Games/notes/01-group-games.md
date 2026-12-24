# 01 · Games in Groups

**Goal.** Leave the world of $2\times2$ matrices. We describe any symmetric group game with two strategies by one short sequence of numbers, turn it into a gain function, and prove a simple rule for the number of equilibria.

## 1.1 Why pairs are not enough

Many social situations involve more than two people at once: a shared kitchen, a fishing ground, a climate treaty. Gokhale & Traulsen (2014, paper 31) review how evolutionary game theory extends to this case. Three things change:

1. A payoff depends on *how many* of the others cooperate, not only on whether one partner does.
2. There can be several equilibria at once, even with only two strategies.
3. Groups form at random, so chance decides about the composition of each group.

## 1.2 One sequence describes the game

Groups of $n$ players form at random. Let $j$ be the number of cooperators among the $n-1$ *other* members.

- A cooperator receives $a_j$, a defector $b_j$.
- The **gain from switching** to cooperation is $d_j = a_j-b_j$, for $j = 0,\dots,n-1$.

In a large population with a share $x$ of cooperators, $j$ follows a binomial distribution. The difference between the average payoffs is the **gain function**

$$
g(x) = \sum_{j=0}^{n-1}\binom{n-1}{j}x^{j}(1-x)^{n-1-j}\thinspace d_j ,
$$

and the replicator equation is $\dot x = x(1-x)\thinspace g(x)$. The sum is a polynomial in Bernstein form. It is a smoothed version of the sequence $d_j$, and it inherits its shape:

- $g(0) = d_0$: a single cooperator meets only defectors;
- $g(1) = d_{n-1}$: a single defector meets only cooperators;
- $g'(x)$ has the same form with the differences $(n-1)(d_{j+1}-d_j)$. If $d_j$ increases with $j$, then so does $g$.

For $n=2$ the sum is $g(x) = (1-x)(S-P)+x(R-T)$, the payoff difference of Module 02.

**Worked example.** Three friends plan a dinner. If at least two of them cook, everybody enjoys a benefit of $6$; cooking costs $2$. With $j$ other cooks:

| $j$ | $a_j$ | $b_j$ | $d_j$ |
|---|---|---|---|
| 0 | $0-2=-2$ | $0$ | $-2$ |
| 1 | $6-2=4$ | $0$ | $4$ |
| 2 | $6-2=4$ | $6$ | $-2$ |

$$
g(x) = -2(1-x)^{2} + 4\cdot2x(1-x) - 2x^{2} = -2+12x-12x^{2} .
$$

The zeros are $x = \frac12\pm\frac{1}{\sqrt{12}} = 0.211$ and $0.789$. The first is unstable, the second stable: if too few people cook, cooking dies out; if enough people cook, about four in five continue to do so. No $2\times2$ game has two interior equilibria.

## 1.3 How many equilibria? A rule of signs

Computing the zeros of a polynomial of high degree is tedious. Often it is enough to look at the signs of $d_j$ (Peña et al. 2014).

> **Rule of signs.** The number of interior rest points is at most the number of sign changes in the sequence $d_0,d_1,\dots,d_{n-1}$, and it differs from it by an even number.

**Proof.** Substitute $y = x/(1-x)$, which maps $(0,1)$ to $(0,\infty)$. Then

$$
g(x) = (1-x)^{n-1}\sum_{j}\binom{n-1}{j}d_j\thinspace y^{j} .
$$

The sum is an ordinary polynomial in $y$ whose coefficients have the signs of $d_j$. Descartes' rule of signs for positive roots gives the statement.

| Pattern of $d_j$ | Dynamics | Two-player analogue |
|---|---|---|
| all negative | defection | Prisoner's Dilemma |
| all positive | cooperation | Harmony |
| $-\dots-\thinspace+\dots+$ | one unstable point, two stable ends | Stag Hunt |
| $+\dots+\thinspace-\dots-$ | one stable mixture | Snowdrift |
| $-\dots-\thinspace+\dots+\thinspace-\dots-$ | none, or an unstable and a stable point | none |

One sign change therefore guarantees exactly one interior equilibrium, whatever the numbers are. Two sign changes allow zero or two.

For more than two strategies the picture becomes richer still. With $n$ players and $m$ strategies there can be up to $(n-1)^{m-1}$ isolated interior equilibria (paper 31), against a single one in the two-player case.

## 1.4 When is a group game just a sum of pair games?

Suppose every member plays a separate $2\times2$ game with each of the others and adds up the payoffs. Then $a_j = jR+(n-1-j)S$ and $b_j = jT+(n-1-j)P$, and $d_j$ is a *linear* function of $j$. Conversely, if $d_j$ is linear in $j$, then $g$ is linear in $x$, and the game behaves like a pair game.

So the test is simple: **compute the second differences** $d_{j+2}-2d_{j+1}+d_j$. If they vanish, pairs are enough. If not, the group effect is real. In the dinner example the sequence $-2, 4, -2$ has the second difference $-12$.

The public goods game of the next section is linear in this sense. This is the reason why it shows nothing but defection in a well-mixed population. All interesting effects in this module come from adding something: nonlinear benefits, a choice to stay away, punishment, repetition, or space.

## 1.5 The linear public goods game

Each cooperator contributes $c$. The sum is multiplied by $r$ and shared equally by all $n$ members, whether they contributed or not:

$$
a_j = \frac{rc(j+1)}{n}-c, \qquad b_j = \frac{rcj}{n}, \qquad d_j = c\Bigl(\frac rn-1\Bigr).
$$

The gain is constant. Of each unit that I contribute, only the share $r/n$ comes back to me.

- $r \lt 1$: contributing is bad for everybody.
- $1 \lt r \lt n$: **social dilemma**. All-cooperate gives $(r-1)c$ to each, all-defect gives nothing, but defecting is always better for the individual.
- $r \gt n$: contributing pays for the individual, too.

For given $r$ the dilemma gets worse as the group grows, because the individual share $r/n$ falls.

## 1.6 Stability in groups

A strategy is evolutionarily stable if a rare mutant cannot invade. For cooperation this means $g(1) = d_{n-1} \gt 0$; if $d_{n-1} = 0$, the next element decides ($d_{n-2} \gt 0$), and so on (paper 31). A mutant usually meets a group that consists only of residents, so only the last element of the sequence counts. The basin of attraction, however, depends on the whole sequence. A strategy can be stable and still have a tiny basin, which matters in finite populations (Chapter 03).

## Key takeaways

- A symmetric group game with two strategies is a sequence $d_0,\dots,d_{n-1}$ of gains from switching.
- The gain function is a Bernstein polynomial. Its number of zeros is bounded by the number of sign changes of the sequence.
- Group games go beyond pair games exactly when $d_j$ is not linear in $j$.
- In the linear public goods game with $r\lt n$ defection always wins in a well-mixed population.

**Code.** `gain.gain`, `gain.sign_changes`, `gain.rest_points`, `gain.public_goods` in `src/groups/`. **Tests.** The gain function against direct averages, and the rule of signs on 300 random games.
