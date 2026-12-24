# Module 06 · Exercises with solutions

Nine problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: A head start

In a population of 20 a type has a relative fitness of 1.05. Compare its chance of taking over when it starts with one copy and with five copies.

<details><summary>Solution</summary>

From $i$ copies the geometric series of Section 1.4 gives $\varphi_i = (1 - r^{-i})/(1 - r^{-N})$.

- One copy: $0.0476/(1 - 1.05^{-20}) = 0.0476/0.6231 = 0.076$, compared with $0.05$ for a neutral type.
- Five copies: $0.2165/0.6231 = 0.347$, compared with $0.25$.

A small advantage in a small population is a weak predictor of the outcome.

</details>

---

### Exercise 2: Waiting for a good idea to spread

A better technology has a 2 % advantage and appears again and again as a single copy in a large population. How often must it be invented, on average, before it takes over?

<details><summary>Solution</summary>

For large $N$ the success probability is $1 - 1/r = 1 - 1/1.02 = 0.0196$. The number of attempts until the first success is geometric with mean $1/0.0196 = 51$. As a rule of thumb, the success probability is about equal to the advantage, and the number of attempts is about its inverse.

</details>

---

### Exercise 3: On the border

Show that in the Stag Hunt with $(R, S, T, P) = (5, 0, 3, 1)$ a cooperative mutant is, in a large population and to first order, neither favoured nor opposed relative to drift. What decides in a finite population?

<details><summary>Solution</summary>

$a + 2b = 5$ and $c + 2d = 3 + 2 = 5$: equality in the one-third law. The unstable point is $x^\ast = (d-b)/(a-b-c+d) = 1/3$.

In a finite population the exact criterion is $\sum_j (N-j) \Delta_j \gt 0$. Computing it for $N = 10$, $100$ and $1000$ gives a slightly negative value each time ($N \rho_C = 0.9985$ for $\beta = 10^{-3}$). The missing self-interaction, a term of order $1/N$, tips the balance against cooperation.

</details>

---

### Exercise 4: Three criteria for the volunteer

In the volunteer's dilemma with $d$ players (benefit $b$ if at least one volunteers, cost $c$) find the smallest $b/c$ at which volunteering (a) beats drift, (b) has the larger of the two fixation probabilities, (c) is favoured by aspiration. Evaluate for $d = 3$.

<details><summary>Solution</summary>

The payoff differences are $b - c$ for $k = 0$ and $-c$ for $k \ge 1$. Use the weights of Section 2.5.

(a) Weights $d - k$: $d \thinspace b - c \sum_{k=0}^{d-1} (d - k) = d \thinspace b - c \thinspace d(d+1)/2$, so $b/c \gt (d+1)/2$.

(b) Weights 1: $b/c \gt d$.

(c) Weights $\binom{d-1}{k}$: $b/c \gt 2^{d-1}$.

For $d = 3$ the thresholds are 2, 3 and 4. A rare volunteer meets mostly groups without volunteers, where she is pivotal. The more weight a criterion puts on states with few volunteers, the easier it is to satisfy.

</details>

---

### Exercise 5: Generosity in a village and in a town

In the donation game with $b = 5$, $c = 1$ compute the effective disadvantage $\kappa$ of a cooperator for $N = 6$ and for $N = 101$. For $\beta = 0.1$ compare the fixation probability of a cooperator with the neutral level in the small population.

<details><summary>Solution</summary>

$\kappa = c + b/(N-1)$. For $N = 6$ it is $1 + 1 = 2$, for $N = 101$ it is $1.05$. In the small population helping others is twice as costly as it looks, because every recipient is a competitor for the same few places.

$\rho_C = (e^{0.2} - 1)/(e^{1.2} - 1) = 0.2214/2.3201 = 0.095$, compared with $1/6 = 0.167$.

</details>

---

### Exercise 6: How large must a population be to coexist?

A Chicken game has $D_g = 0.8$ and $D_r = -0.2$; players use the Fermi rule with $\beta = 0.5$. Which strategy is lost first, and how large must the population be for the lifetime exponent $NS$ to reach 10?

<details><summary>Solution</summary>

$S_0 = \frac{\beta}{2} \cdot \frac{D_r^2}{D_g + \lvert D_r \rvert} = 0.25 \cdot 0.04 = 0.01$ and $S_1 = 0.25 \cdot 0.64 = 0.16$. The smaller exponent belongs to the loss of cooperators ($x^\ast = 0.2$ is close to 0). $NS_0 = 10$ requires $N = 1000$.

With 100 players the exponent is only 1, and the "stable" mixture disappears quickly, although the replicator equation promises coexistence for ever.

</details>

---

### Exercise 7: Is this mutation rate small?

A population of $N = 100$ players uses the Fermi rule. No pair of strategies coexists, and typical fixation times are 50 generations. Is $u = 0.001$ per update step small enough for the rare-mutation limit? What about $u = 10^{-5}$?

<details><summary>Solution</summary>

Fifty generations are $50 \cdot 100 = 5000$ steps. With $u = 0.001$ about 5 new mutants arrive while the first one is still on its way: the limit is not justified. With $u = 10^{-5}$ the expected number is $0.05$, and the population is uniform most of the time.

For lost mutants the time is much shorter than for successful ones, so the estimate is on the safe side.

</details>

---

### Exercise 8: Biased against the generous

Consider the Stag Hunt with rows $(1, -0.5)$ and $(0.5, 0)$. In an infinite population its unstable point is $\frac{1}{2}$. Which strategy is more abundant in a population of 10 with mutation? Why does the bias disappear for large $N$?

<details><summary>Solution</summary>

The condition for cooperation is $a(N-2) + bN \gt cN + d(N-2)$, here $8 - 5 = 3 \gt 5$, which is false. Defection is more abundant for every intensity of selection and every mutation rate below $\frac{1}{2}$. For $\beta = 0.2$ and $u = 0.01$ the mean share of cooperators is $0.462$.

A cooperator meets one cooperator less than a defector does, because she cannot meet herself. This difference is one player out of $N - 1$ and vanishes for large $N$. For $N = 1000$, $\beta = 0.02$, $u = 0.01$ the mean is $0.4999$.

</details>

---

### Exercise 9: Twice as noisy, twice as strong

Under weak selection the Moran process has the drift $\beta x(1-x) h$ and the variance $2x(1-x)/N$ per generation. Compare with the Fermi process. How can the two processes have equal fixation probabilities?

<details><summary>Solution</summary>

For weak selection the Fermi process has the drift $\frac{\beta}{2} x(1-x) h$ and the variance $x(1-x)/N$. Both are exactly half of the Moran values. The Fermi process is the Moran process in slow motion, at half speed. The fixation probability depends only on the ratio $2\mu/\sigma^2$, which is $N \beta h$ in both cases, while all times double. This agrees with the neutral conditional times $N(N-1)$ and $2(N-1)^2$.

</details>
