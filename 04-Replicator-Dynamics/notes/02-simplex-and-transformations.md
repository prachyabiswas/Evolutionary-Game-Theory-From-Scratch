# 02 · The simplex and payoff transformations

**Goal.** Read phase portraits of three strategies, know which changes of the payoff matrix leave the dynamics alone, and translate the replicator equation into the Lotka–Volterra equation of ecology.

## 2.1 Reading a triangle

Three shares with $x_1 + x_2 + x_3 = 1$ fill a triangle. A corner is a population with a single strategy, an edge a population in which one strategy is missing, and the distance from an edge is proportional to the share of the missing strategy. On each edge the dynamics is a two-strategy game (Chapter 04), so the first step of every analysis is to solve the three edges. The second step is to look for an interior rest point.

![Six phase portraits on the simplex](../figures/fig02_portraits.png)

**Figure 1.** Six replicator systems with three strategies. Filled circles are stable rest points, open circles unstable ones and the grey circle is a centre. (a) A dominant strategy takes over. (b) Pure coordination divides the triangle into three basins. (c) An interior attractor next to a stable corner (Chapter 03). (d–f) Rock–Paper–Scissors with a win larger than, equal to and smaller than the loss (Chapter 05).

## 2.2 Three transformations that keep the picture

**(i) Add a constant to a column.** Replace $a_{ij}$ by $a_{ij} + c_j$. Every payoff $f_i$ changes by the same amount $\sum_j c_j x_j$, and so does $\bar f$; the difference $f_i - \bar f$ is unchanged. Consequence: we may always subtract the diagonal entry from each column and work with zeros on the diagonal.

**(ii) Multiply all payoffs by $\kappa \gt 0$.** The orbits stay the same curves and are traversed $\kappa$ times as fast.

**(iii) Divide each column by a positive constant.** This is the less known and the most powerful one. Let $c_1, \dots, c_n \gt 0$ and change coordinates to

$$
y_i = \frac{c_i x_i}{S(x)}, \qquad S(x) = \sum_k c_k x_k .
$$

Because $x_j = S y_j / c_j$, the payoffs become $f_i = S g_i$ with $g_i = \sum_j b_{ij} y_j$ and $b_{ij} = a_{ij}/c_j$. The log-ratio rule of Chapter 01 gives

$$
\frac{d}{dt} \ln \frac{y_i}{y_j} = \frac{d}{dt} \ln \frac{x_i}{x_j} = S(x) \left[ g_i(y) - g_j(y) \right] .
$$

So $y$ follows the replicator equation of the matrix $B$, only at the variable speed $S(x) \gt 0$. Orbits are mapped to orbits. If $p$ is an interior rest point of $A$, the choice $c_i = 1/p_i$ moves it to the centre $(1/n, \dots, 1/n)$. **Without loss of generality the interior equilibrium sits in the middle of the simplex.**

*Example.* The matrix

```math
A = \begin{pmatrix} 0 & -1 & 3
\\ 2 & 0 & -1
\\ -2 & 1 & 0 \end{pmatrix}
```

has the interior rest point $p = (0.20, 0.56, 0.24)$: check $Ap = (0.16, 0.16, 0.16)$. Dividing column $j$ by $c_j = 1/p_j$ means multiplying it by $p_j$; the new matrix has the rows $(0, -0.56, 0.72)$, $(0.40, 0, -0.24)$, $(-0.40, 0.56, 0)$, and every row adds up to $0.16$, which is exactly the condition for a rest point at the centre.

## 2.3 The dilemma strengths as transformation-proof numbers

For two strategies, transformation (i) removes two of the four payoffs. What remains are the two differences

$$
D_g = T - R, \qquad D_r = P - S ,
$$

and transformation (ii) removes the unit of payoff. This is why the greed $D_g$ and the fear $D_r$ (Module 02), divided by $R - P$, carry the entire information about the replicator dynamics of a $2 \times 2$ game. Wang et al. (2015, paper 9, abstract only) and Ito & Tanimoto (2018, paper 10) ask how far this reduction survives in finite and structured populations; Module 07 follows that question.

## 2.4 The same equation in ecology

Set $y_i = x_i / x_n$ for $i \lt n$. The quotient obeys

$$
\dot y_i = y_i \left[ f_i - f_n \right] = x_n \thinspace y_i \left( r_i + \sum_{j \lt n} B_{ij} y_j \right), \qquad r_i = a_{in} - a_{nn}, \quad B_{ij} = a_{ij} - a_{nj} .
$$

*Proof.* Divide $f_i - f_n = \sum_j (a_{ij} - a_{nj}) x_j$ by $x_n$ and separate the term $j = n$. $\square$

Up to the positive speed factor $x_n$ this is the **Lotka–Volterra equation** for $n - 1$ species with growth rates $r_i$ and interactions $B_{ij}$. The equivalence is due to Hofbauer (1981). Evolution of $n$ strategies and ecology of $n - 1$ species are the same mathematics.

*Worked example.* Rock–Paper–Scissors with win 2 and loss 1 has the rows $(0, -1, 2)$, $(2, 0, -1)$, $(-1, 2, 0)$. Then

- $r_1 = a_{13} - a_{33} = 2$ and $r_2 = a_{23} - a_{33} = -1$;
- $B_{11} = 0 - (-1) = 1$, $B_{12} = -1 - 2 = -3$, $B_{21} = 2 - (-1) = 3$, $B_{22} = 0 - 2 = -2$.

The equivalent ecology is $\dot y_1 = y_1 (2 + y_1 - 3 y_2)$, $\dot y_2 = y_2(-1 + 3 y_1 - 2 y_2)$: a prey that grows alone and a predator that dies without it. The coexistence point solves $2 + y_1 = 3 y_2$ and $3 y_1 = 1 + 2 y_2$, so $y_1 = y_2 = 1$, which is $x = (1/3, 1/3, 1/3)$.

## 2.5 What the equivalence teaches

- **At most one interior rest point**, unless there is a whole line of them: the interior rest points solve linear equations.
- **No limit cycles with three strategies.** Two-dimensional Lotka–Volterra systems have no isolated periodic orbits, hence neither has the replicator equation with $n = 3$ (Hofbauer 1981; Zeeman 1980). Orbits converge, or approach the boundary, or fill a family of closed curves. A limit cycle in a three-strategy model therefore signals an additional ingredient: mutation, delay, environmental feedback or nonlinear payoffs. Papers 36 and 50 are examples of the last three.
- **From four strategies on**, limit cycles and chaotic attractors exist (Hofbauer & Sigmund 1998).
- All phase portraits with three strategies have been classified (Zeeman 1980; Bomze 1983).

## Key takeaways

- Solve the edges first, then the interior.
- Column constants do not matter, a common factor only changes the speed, and positive column factors only bend the coordinates. The interior equilibrium can always be moved to the centre.
- $n$ strategies under the replicator equation are equivalent to $n-1$ species under the Lotka–Volterra equation, which rules out limit cycles for three strategies.

**Code.** `replicator.transforms`. **Tests.** `test_replicator_core.py` (column constants, recentring, Lotka–Volterra equivalence).
