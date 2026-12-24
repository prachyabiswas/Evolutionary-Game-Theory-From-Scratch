# Module 04 · Exercises with solutions

Nine problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Payoff that saves lives

Suppose payoff does not add births but reduces deaths: each type has birth rate $\beta$ and death rate $\delta - f_i(x)$. Which equation do the shares follow? What if payoff *multiplies* the birth rate, $\beta f_i$, with a common death rate $\delta$?

<details><summary>Solution</summary>

*Case 1.* $\dot N_i = N_i (\beta - \delta + f_i)$. This is Section 1.1 with the background rate $\beta - \delta$, which cancels. The shares follow the replicator equation unchanged.

*Case 2.* $\dot N_i = N_i(\beta f_i - \delta)$, so $\dot N = N(\beta \bar f - \delta)$ and $\dot x_i = \beta x_i (f_i - \bar f)$: the same orbits at speed $\beta$.

In both cases only payoff differences matter. This robustness is one reason why the replicator equation is used so widely.

</details>

---

### Exercise 2: Generations make cycles explode

Consider zero-sum Rock–Paper–Scissors ($a = b$) in discrete generations of length $h$: $x_i' = x_i (1 + h f_i)/(1 + h \bar f)$. Show that the centre is unstable for every $h \gt 0$.

<details><summary>Solution</summary>

At the centre all payoffs are 0, so the linearisation of the map is $I + hJ$, where $J$ is the Jacobian of the replicator equation. Its eigenvalues are $\lambda = \pm i a/\sqrt 3$ (Section 5.2 with $a = b$). The map has the eigenvalues $1 + h\lambda$ with modulus

```math
\lvert 1 + h \lambda \rvert = \sqrt{1 + \frac{h^2 a^2}{3}} \gt 1 .
```

Perturbations grow by this factor in every generation. The differential equation has closed orbits, the map spirals outwards. The effect is of second order in $h$, so it is invisible for short runs and decisive for long ones.

</details>

---

### Exercise 3: Same game or not?

Which of the following games have the same replicator orbits as the Prisoner's Dilemma with rows $(3, 0)$ and $(5, 1)$? (i) rows $(0, -1)$, $(2, 0)$; (ii) rows $(6, 0)$, $(10, 2)$; (iii) rows $(3, 1)$, $(5, 2)$; (iv) rows $(4, 0)$, $(5, 1)$.

<details><summary>Solution</summary>

Only $D_g = T - R$ and $D_r = P - S$ matter, up to a common positive factor. The original game has $(D_g, D_r) = (2, 1)$.

(i) $(2, 1)$: the same equation; it is the zero-diagonal form. (ii) $(4, 2)$: the same orbits at double speed. (iii) $(2, 1)$: the same equation, since 1 was added to the second column. (iv) $(1, 1)$: a different equation, although also a Prisoner's Dilemma.

</details>

---

### Exercise 4: From strategies to species

Translate the matrix of Section 3.4, with rows $(0, 6, -4)$, $(-3, 0, 5)$, $(-1, 3, 0)$, into a Lotka–Volterra system and find its coexistence point.

<details><summary>Solution</summary>

Use $r_i = a_{i3} - a_{33}$ and $B_{ij} = a_{ij} - a_{3j}$.

- $r_1 = -4$, $r_2 = 5$.
- $B_{11} = 0 + 1 = 1$, $B_{12} = 6 - 3 = 3$, $B_{21} = -3 + 1 = -2$, $B_{22} = 0 - 3 = -3$.

```math
\dot y_1 = y_1 (-4 + y_1 + 3 y_2), \qquad \dot y_2 = y_2 (5 - 2 y_1 - 3 y_2) .
```

Adding the two brackets at a rest point gives $1 - y_1 = 0$, so $y_1 = 1$ and then $y_2 = 1$. The shares are $x = (1, 1, 1)/3$, as expected.

</details>

---

### Exercise 5: How long does trust take?

In the Stag Hunt with $(R, S, T, P) = (4, 0, 3, 2)$ the population starts with 70 % cooperators. How long does it take to reach 99 %?

<details><summary>Solution</summary>

$D_g = -1$, $D_r = 2$, $x^\ast = 2/3$ and $h(x) = x - 2(1-x) = 3x - 2$. The time function of Section 4.3 is

```math
T(x) = -\frac{\ln x}{2} - \ln(1-x) + \frac{3}{2} \ln \lvert 3x - 2 \rvert .
```

- $T(0.99) = 0.0050 + 4.6052 + 1.5 \ln 0.97 = 4.5645$.
- $T(0.70) = 0.1783 + 1.2040 + 1.5 \ln 0.10 = -2.0716$.

The time is $6.636$. Most of it is spent near the start, because the state $0.70$ is close to the unstable point $0.667$, where the motion is slow.

</details>

---

### Exercise 6: A temporary subsidy

In the same Stag Hunt only 40 % cooperate at first. A subsidy $s$ is paid to every cooperator. (a) How large must $s$ be for cooperation to spread? (b) Must it be paid for ever?

<details><summary>Solution</summary>

(a) The subsidy lowers both greed and fear by $s$: $D_g = -1 - s$, $D_r = 2 - s$. The threshold becomes $x^\ast = (2 - s)/3$, and $x^\ast \lt 0.4$ requires $s \gt 0.8$.

(b) No. Once the share of cooperators has passed $2/3$, the threshold of the original game, cooperation completes its spread without the subsidy. Bistable systems can be moved by a temporary intervention, in contrast to the Prisoner's Dilemma, where the old state returns as soon as the subsidy ends.

</details>

---

### Exercise 7: One big win

In a Rock–Paper–Scissors game all losses are $0.9$. The wins are $w = (3, 0.5, 0.5)$. Do the three strategies coexist? What happens if one of the small wins falls to $0.45$?

<details><summary>Solution</summary>

Only the products count: $3 \cdot 0.5 \cdot 0.5 = 0.75$ against $0.9^3 = 0.729$. The difference $0.021$ is positive, so all interior orbits converge to the mixture, which is $(0.163, 0.297, 0.540)$. The real part of the eigenvalues is only $-0.0011$, so the convergence is extremely slow; in a simulation up to time 3000 the shares still oscillate visibly.

With $0.45$ the product is $0.675 \lt 0.729$ and the orbits approach the heteroclinic cycle. A change of 0.05 in one payoff separates coexistence from collapse.

</details>

---

### Exercise 8: The length of the visits

In a heteroclinic cycle with loss/win $= 1.2$ the visits grow by the factor 1.2. (a) After how many visits is a visit 100 times as long as the first? (b) What share of the total elapsed time does the latest visit take in the long run?

<details><summary>Solution</summary>

(a) $1.2^k \ge 100$ requires $k \ge \ln 100/\ln 1.2 = 25.3$, so 26 visits later.

(b) The visits form a geometric series, so the last one takes the fraction $1 - 1/1.2 = 1/6$ of the total. This fraction does not go to zero, which is why the time averages never converge.

</details>

---

### Exercise 9: Roles and delay in Hawk–Dove

Take the Hawk–Dove game with $0 \lt V \lt C$. (a) Show that with two roles the mixed equilibrium has the eigenvalues $\pm V(C-V)/(2C)$. (b) In a single population the eigenvalue at the ESS is $-V(C-V)/(2C)$. Which value of the resource $V$ makes the population most sensitive to delayed information, for given $C$?

<details><summary>Solution</summary>

(a) $\alpha = \frac{V-C}{2} - 0 - V + \frac{V}{2} = -\frac{C}{2}$, and $\beta = \alpha$ because $B = A^\top$. With $x^\ast = y^\ast = V/C$,

```math
\lambda = \pm x^\ast (1 - x^\ast) \frac{C}{2} = \pm \frac{V}{C} \cdot \frac{C - V}{C} \cdot \frac{C}{2} = \pm \frac{V (C-V)}{2C} .
```

For $V = 2$, $C = 3$ this is $\pm 1/3$. The stable direction is $x = y$, the unstable one is $x = -y$: the populations drift apart into different roles.

(b) For a real eigenvalue $\tau_c = \pi/(2 \lvert \lambda \rvert) = \pi C/[V(C-V)]$. It is smallest where $V(C-V)$ is largest, at $V = C/2$, with $\tau_c = 4\pi/C$. The population with equally many Hawks and Doves is the most sensitive one. For $V = 2$, $C = 3$ the critical delay is $3\pi/2 = 4.71$.

</details>
