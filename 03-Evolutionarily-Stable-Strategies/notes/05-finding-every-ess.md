# 05 · Finding Every ESS

**Goal.** Turn the definition into an exact test that a computer can carry out, apply it by hand to a borderline case, and measure how common ESS are.

## 5.1 A test for interior equilibria

Let $x$ be an equilibrium that uses all $n$ strategies. Then every $y$ is a best reply, and with $z = y - x$

```math
u(x, y) - u(y, y) = -z^\top A\,y = -z^\top A\,x - z^\top A\,z = -z^\top A\,z ,
```

because $z^\top A x = 0$ when all strategies earn the same. The entries of $z$ sum to zero. So:

**$x$ is an ESS if and only if $z^\top A z \lt 0$ for all $z \ne 0$ with $\sum_i z_i = 0$.**

The matrix $A$ must be negative definite on the directions that stay inside the simplex. To check this, eliminate one coordinate, for example $z_n = -(z_1 + \dots + z_{n-1})$, and test an $(n-1)\times(n-1)$ symmetric matrix.

**Worked example: Rock–Paper–Scissors.** Put $z_3 = -z_1 - z_2$. Only the symmetric part of $A$ matters, and it has $0$ on the diagonal and $(a-b)/2$ elsewhere. Therefore

```math
z^\top A\,z = (a-b)(z_1z_2 + z_2z_3 + z_3z_1) = -(a - b)(z_1^2 + z_1z_2 + z_2^2) .
```

The quadratic form $z_1^2 + z_1z_2 + z_2^2$ is positive definite, so the test gives $a \gt b$ again.

## 5.2 The general case

If $x$ does not use all strategies, let $S$ be its support and $B \supseteq S$ the set of all pure best replies to $x$. The second ESS condition concerns mutants $y$ that use strategies in $B$ only. In a direction $z = y - x$

- the entries in $S$ may have any sign, because $x_i \gt 0$ leaves room in both directions;
- the entries in $B \setminus S$ must be $\ge 0$, because $x_i = 0$ there;
- all entries sum to zero.

**Theorem (Haigh 1975; Abakuks 1980).** A symmetric equilibrium $x$ is an ESS if and only if $-z^\top A z \gt 0$ for every nonzero $z$ of this kind.

**How to check it.** Eliminate one coordinate in $S$. Write the remaining quadratic form with a block for the free directions $s$ and a block for the nonnegative directions $w$:

```math
-z^\top A\,z = s^\top M_{ss}\,s + 2\,s^\top M_{sw}\,w + w^\top M_{ww}\,w .
```

1. For $w = 0$ the form must be positive for all $s \ne 0$: $M_{ss}$ must be **positive definite**.
2. For given $w \ge 0$ the worst $s$ is $-M_{ss}^{-1}M_{sw}w$. Inserting it leaves $w^\top\bigl(M_{ww} - M_{sw}^\top M_{ss}^{-1}M_{sw}\bigr)w$, which must be positive for all $w \ge 0$, $w \ne 0$. Such a matrix is called **strictly copositive**.

Copositivity is weaker than positive definiteness: the matrix with rows $(1, 5)$ and $(5, 1)$ is copositive although it has a negative eigenvalue. For small matrices it can be decided by checking determinants of submatrices. `is_ess` carries out both steps, and the test suite compares it with the definition on random games.

**Worked example.** Consider

```math
A = \begin{pmatrix} 0 & 2 & 1 \\ 2 & 0 & 1 \\ 1 & 1 & \alpha \end{pmatrix}, \qquad x = (\tfrac12, \tfrac12, 0) .
```

1. $Ax = (1, 1, 1)^\top$: all three strategies are best replies, so $S = \lbrace 1, 2\rbrace$ and $B = \lbrace 1, 2, 3\rbrace$.
2. Directions: $z = (-s - w,\ s,\ w)$ with $w \ge 0$. Then $-z^\top A z = 4s^2 + 4sw + (2 - \alpha)w^2$.
3. Free block: $4 \gt 0$. Schur complement: $(2 - \alpha) - 2\cdot\tfrac14\cdot2 = 1 - \alpha$.
4. So $x$ is an ESS exactly when $\alpha \lt 1$. If strategy 3 does well enough against itself, it can invade, although it is not used at $x$ and earns no more than the residents there.

Checking only the support would have missed this. The case is not generic, since strategy 3 is exactly tied at $x$, but ties are common in models: strategies such as Tit-for-Tat and unconditional cooperation earn the same against each other by construction.

## 5.3 Listing all ESS

`find_all_ess` goes through all $2^n - 1$ supports. For each it solves "all strategies in the support earn the same", keeps the solution if it is positive and no outside strategy earns more, and applies the test above. By Section 4.2 no two results have nested supports, which serves as a check on the code.

## 5.4 How common are ESS?

Draw all entries of $A$ independently from one continuous distribution.

**Pure ESS, exactly.** Strategy $i$ is a strict equilibrium when $a_{ii}$ is the largest entry of column $i$. This has probability $1/n$. Different columns are independent, so

```math
\Pr(\text{no pure ESS}) = \Bigl(1 - \frac1n\Bigr)^n \;\longrightarrow\; \frac1e \approx 0.368 ,
```

and the expected number of pure ESS is $n\cdot\tfrac1n = 1$ for every $n$. The result does not depend on the distribution.

**All ESS, by simulation** (normally distributed payoffs, 6000 games for each $n \le 5$ and 3000 for $n = 6$):

| $n$ | no pure ESS, exact | no pure ESS, simulated | no ESS at all | more than one ESS | mean number of ESS |
|---|---|---|---|---|---|
| 2 | 0.250 | 0.246 | 0 | 0.251 | 1.25 |
| 3 | 0.296 | 0.308 | 0.020 | 0.393 | 1.41 |
| 4 | 0.316 | 0.311 | 0.038 | 0.501 | 1.56 |
| 5 | 0.328 | 0.319 | 0.049 | 0.561 | 1.67 |
| 6 | 0.335 | 0.340 | 0.057 | 0.585 | 1.73 |

![Random games](../figures/fig03_random_games.png)

**Figure 3.** (a) Share of random games without a pure ESS (exact line and simulated dots) and without any ESS. (b) Mean number of ESS and share of games with more than one.

Two lessons follow. First, games without any ESS exist but are rare when payoffs are random. The cycles of Rock–Paper–Scissors come from structure, not from chance. Second, *several* ESS are the rule rather than the exception as games grow, so the question of which one evolves cannot be answered by stability alone.

## 5.5 Where this appears in the literature

- **Random evolutionary games (paper 31).** Gokhale & Traulsen (2014) review such probabilities for games with more players. For two-player games with $n$ strategies an isolated interior equilibrium exists with probability $2^{1-n}$ and is stable with probability at most $2^{-n}$. Module 01 (Section 2.6) checks a related value for three-player games.
- **Which equilibria can be seen by learning agents (papers 40, 45).** For games measured from simulations, the list of ESS of the estimated matrix is one summary of what a population of learning agents may converge to. Because an estimated matrix has errors, equilibria near a tie should not be trusted (Module 02, Section 3.6).

## Key takeaways

- An interior equilibrium is an ESS exactly when $A$ is negative definite on the directions with zero sum.
- In general one must include all best replies, not only the strategies in use: a positive definite block and a strictly copositive Schur complement.
- A random $n$-strategy game has no pure ESS with probability $(1 - 1/n)^n$; games with no ESS at all are rare, games with several are common.

**Code.** `ess.stability`: `is_ess`, `is_strictly_copositive`, `find_all_ess`; `ess.randomgames`. **Tests.** `test_exact_test_agrees_with_the_definition`, `test_degenerate_equilibrium_with_an_unused_best_reply`, `test_copositivity_examples`, `test_probability_of_no_pure_ess`.
