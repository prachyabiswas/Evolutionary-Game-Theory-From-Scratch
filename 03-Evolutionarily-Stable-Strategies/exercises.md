# Exercises · Module 03

Try each problem before opening its solution. The code in `src/ess` can check every answer.

---

### Exercise 1 · Two conditions (Chapter 02)

For each matrix, decide whether strategy 1 is a strict equilibrium, an ESS, neutrally stable, or none of these.

```math
A_1 = \begin{pmatrix} 3 & 0 \\ 2 & 1 \end{pmatrix}, \qquad A_2 = \begin{pmatrix} 2 & 3 \\ 2 & 1 \end{pmatrix}, \qquad A_3 = \begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}, \qquad A_4 = \begin{pmatrix} 2 & 0 \\ 2 & 1 \end{pmatrix}.
```

<details><summary>Solution</summary>

1. $A_1$: $u(1,1) = 3 \gt 2 = u(2,1)$. Strict, hence an ESS.
2. $A_2$: $u(1,1) = u(2,1) = 2$, so the second condition decides: $u(1,2) = 3 \gt 1 = u(2,2)$. An ESS, but not strict.
3. $A_3$: equality in the first condition and $u(1,2) = 1 = u(2,2)$. Neutrally stable only.
4. $A_4$: equality again, but $u(1,2) = 0 \lt 1 = u(2,2)$. A Nash equilibrium that is not even neutrally stable.
</details>

---

### Exercise 2 · How many cheaters? (Chapter 02)

In a Stag Hunt with $R = 5$, $S = 0$, $T = 3$, $P = 1$, how large may a group of hare hunters be before a population of stag hunters breaks down? Express the general barrier in terms of $D_g'$ and $D_r'$.

<details><summary>Solution</summary>

1. $a = R - T = 2$, $b = R - S - T + P = 3$: barrier $a/b = \tfrac23$.
2. In general $a = -D_g$ and $b = -D_g + D_r$, so $\bar\varepsilon = \dfrac{-D_g'}{D_r' - D_g'} = 1 - x^\ast$.
3. Check: $D_g' = -\tfrac12$, $D_r' = \tfrac14$, and $\tfrac12/\tfrac34 = \tfrac23$. The weaker the fear, the larger the barrier.
</details>

---

### Exercise 3 · Costly displays (Chapter 03)

In the Hawk–Dove game let two Doves waste $t$ each in a long display before one of them gives up, so that Dove against Dove earns $V/2 - t$. Find the ESS for $V \lt C$ and check it for $V = 2$, $C = 3$, $t = 0.2$.

<details><summary>Solution</summary>

1. Indifference: $\frac{V-C}{2}h + V(1-h) = \bigl(\frac V2 - t\bigr)(1-h)$.
2. Collect terms: $\bigl(\frac V2 + t\bigr)(1-h) = \frac{C - V}{2}h$, so $h^\ast = \dfrac{V + 2t}{C + 2t}$.
3. For the numbers: $2.4/3.4 \approx 0.706$ instead of $0.667$. Costly displays make Hawks more common, because they lower the value of being a Dove.
4. It is an ESS: Hawk is the better reply when $h \lt h^\ast$ and Dove when $h \gt h^\ast$, so $u(p,q) - u(q,q) = (h^\ast - h)\cdot(\text{Hawk advantage at } h) \gt 0$.
</details>

---

### Exercise 4 · The opposite convention (Chapter 03)

"Anti-Bourgeois" plays Dove as owner and Hawk as intruder. Show that for $V \lt C$ it is also a strict equilibrium in the game with Hawk, Dove and Anti-Bourgeois. What happens when Bourgeois and Anti-Bourgeois meet?

<details><summary>Solution</summary>

1. Two Anti-Bourgeois players never fight: the intruder always wins, and each earns $V/2$ on average.
2. The payoffs against Hawk and Dove are the same as for Bourgeois, because the labels only swap: $u(\text{Hawk}, X) = (3V - C)/4$ and $u(\text{Dove}, X) = V/4$. Both are below $V/2$ for $V \lt C$. So it is strict.
3. Bourgeois against Anti-Bourgeois: if Bourgeois is the owner, both play Hawk; if it is the intruder, both play Dove. The average is $\tfrac12\cdot\tfrac{V-C}{2} + \tfrac12\cdot\tfrac V2 = \tfrac{2V - C}{4} \lt \tfrac V2$. Each convention resists the other. Which one is established is a matter of history.
</details>

---

### Exercise 5 · An ESS that ignores a tied strategy (Chapter 05)

Let $A$ have the rows $(0, 3, 1)$, $(3, 0, 2)$, $(1, 2, \alpha)$ and let $x = (\tfrac12, \tfrac12, 0)$. Show that all strategies are best replies to $x$ and find all $\alpha$ for which $x$ is an ESS.

<details><summary>Solution</summary>

1. $Ax = (\tfrac32, \tfrac32, \tfrac32)$.
2. $A$ is symmetric. With $z = (-s-w,\ s,\ w)$: $z^\top A z = 2\bigl[3z_1z_2 + z_1z_3 + 2z_2z_3\bigr] + \alpha w^2 = 2\bigl[-3s(s+w) - w(s+w) + 2sw\bigr] + \alpha w^2 = -6s^2 - 4sw - 2w^2 + \alpha w^2$.
3. So $-z^\top A z = 6s^2 + 4sw + (2 - \alpha)w^2$. Schur complement: $(2 - \alpha) - 2\cdot\tfrac16\cdot2 = \tfrac43 - \alpha$.
4. $x$ is an ESS exactly for $\alpha \lt \tfrac43$. Compare with the pure mutant 3 alone: $u(x, e_3) = \tfrac32 \gt \alpha$ would give $\alpha \lt \tfrac32$. For $\tfrac43 \le \alpha \lt \tfrac32$ a pure 3-mutant is repelled, but the mixed mutant $(0, \tfrac14, \tfrac34)$, the worst direction found in step 3, is not.
</details>

---

### Exercise 6 · No pure stability (Chapter 05)

What is the probability that a random symmetric $10 \times 10$ game has no pure ESS? What is the probability that a random $3\times3$ game has exactly two pure ESS?

<details><summary>Solution</summary>

1. $(1 - \tfrac1{10})^{10} = 0.9^{10} \approx 0.349$.
2. Each column independently has a strict diagonal maximum with probability $\tfrac13$. Exactly two of three: $3\cdot(\tfrac13)^2\cdot\tfrac23 = \tfrac29 \approx 0.222$.
</details>

---

### Exercise 7 · The commons as a continuous trait (Chapter 06)

Players harvest effort $x$ from a common resource. A mutant with effort $y$ among residents with effort $x$ earns $P(y, x) = y(1 - x) - \tfrac12 y^2$ (yield per effort falls with the residents' effort; effort is costly). Find the singular strategy, classify it, and compare it with the effort that would maximise everybody's payoff.

<details><summary>Solution</summary>

1. The slope of $P(y, x)$ in $y$, taken at $y = x$, is $D(x) = 1 - x - x = 1 - 2x$, so $x^\ast = \tfrac12$.
2. $\partial^2_y P = -1 \lt 0$: it cannot be invaded. $D' = -2 \lt 0$: it attracts. A continuously stable strategy.
3. If everybody uses $x$, the payoff is $x(1-x) - \tfrac12x^2 = x - \tfrac32x^2$, largest at $x = \tfrac13$ with value $\tfrac16$. At $x^\ast$ it is $\tfrac18$.
4. Evolution leads to fifty per cent more effort than is good for the group and loses a quarter of the possible payoff: a tragedy of the commons with a continuous strategy.
</details>

---

### Exercise 8 · From ESS to branching (Chapter 06)

In the continuous Snowdrift game keep $b_1 = 6$, $b_2 = -1.4$ and let $c_2$ vary, with $c_1$ chosen so that $x^\ast = 0.6$. For which $c_2$ is $x^\ast$ a continuously stable strategy, a branching point, a repeller? What is $c_1$ at $c_2 = -2$?

<details><summary>Solution</summary>

1. Stable for $c_2 \gt b_2 = -1.4$; branching for $-2.8 \lt c_2 \lt -1.4$; repeller for $c_2 \lt -2.8$.
2. $c_1 = b_1 + (4b_2 - 2c_2)x^\ast = 6 + 0.6(-5.6 - 2c_2)$. At $c_2 = -2$: $c_1 = 6 - 0.96 = 5.04$.
3. With these values the cost $C(x) = 5.04x - 2x^2$ increases on $[0, 1]$ (its slope at $1$ is $1.04 \gt 0$), so the example makes sense.
</details>
