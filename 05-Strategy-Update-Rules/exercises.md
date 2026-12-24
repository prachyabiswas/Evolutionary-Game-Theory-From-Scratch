# Module 05 · Exercises with solutions

Nine problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Imitating the successful

A player who revises copies a random player with a probability proportional to *that player's* payoff: $\rho_{ij} = x_j f_j$, with all payoffs positive. Which population dynamics follows?

<details><summary>Solution</summary>

Insert the protocol into the mean dynamic:

```math
\dot x_j = \sum_i x_i x_j f_j - x_j \sum_i x_i f_i = x_j f_j - x_j \bar f = x_j (f_j - \bar f) .
```

The replicator equation once more. In Section 1.2 players looked only at their own payoff, here they look only at the payoff of the model, and proportional imitation uses both. The mean dynamics cannot tell these three behaviours apart; individual data could.

</details>

---

### Exercise 2: Weak dilemma, strong selection

In a dilemma with $D_g = D_r = 0.05$ players follow the Fermi rule with $K = 0.1$. How long does cooperation take to fall from 99 % to 1 %? How long would it take with $K \to 0$?

<details><summary>Solution</summary>

$h = -0.05$ is constant and $\beta = 10$, so $\dot x = -x(1-x) \tanh(0.25)$ with $\tanh(0.25) = 0.245$. The logit $\ln \frac{x}{1-x}$ falls from $\ln 99$ to $-\ln 99$ at this rate:

```math
t = \frac{2 \ln 99}{0.245} = \frac{9.19}{0.245} = 37.5 .
```

For $K \to 0$ the factor $\tanh$ becomes 1 and $t = 9.19$. The dilemma is weak, but with sharp comparison players react to it as if it were strong.

</details>

---

### Exercise 3: A conserved amount of traffic

Show that under the Fermi rule the total number of switches between cooperators and defectors per unit of time does not depend on the payoffs. What does this mean for a population at the mixed equilibrium of Chicken?

<details><summary>Solution</summary>

The flow from D to C is $x(1-x) p(h)$ and the flow from C to D is $x(1-x) p(-h)$. Since $p(z) + p(-z) = 1$, the total traffic is $x(1-x)$ for all payoffs.

At the mixed equilibrium $h = 0$, each flow is $x^\ast (1 - x^\ast)/2$. The shares are constant, but individuals keep changing. Under proportional imitation the traffic at equilibrium would be zero. In a finite population this difference is visible: the Fermi rule produces much larger fluctuations around the same equilibrium.

</details>

---

### Exercise 4: A slightly disappointed society

Players of the Prisoner's Dilemma with $(R, S, T, P) = (3, 0, 4, 1)$ follow aspiration dynamics with $\omega = 0.1$ and aspiration level 2. Estimate the share of cooperators. What changes if the aspiration level rises to 2.5?

<details><summary>Solution</summary>

At $x = \frac{1}{2}$ cooperators earn $(3 + 0)/2 = 1.5$ and defectors $(4 + 1)/2 = 2.5$. Section 3.2 gives

```math
x^\ast \approx \frac{1}{2} + \frac{0.1}{8} (1.5 - 2.5) = 0.4875 .
```

The numerical rest point is $0.4875$. To first order in $\omega$ the level does not matter, so a change to 2.5 has almost no effect.

</details>

---

### Exercise 5: The volunteer's dilemma under two rules

In a group of $d$ players everybody receives $b$ if at least one player volunteers, and volunteers pay $c$. Find the conditions under which volunteering is favoured under weak selection (a) by imitation, (b) by aspiration. Compare them for $d = 4$, $b = 5$, $c = 1$.

<details><summary>Solution</summary>

A volunteer earns $b - c$ in every group: $a_k = b - c$. A non-volunteer earns $b_0 = 0$ and $b_k = b$ for $k \ge 1$. The differences are $b - c$ for $k = 0$ and $-c$ otherwise.

(a) Equal weights: $b - dc \gt 0$, so $b \gt d c$.

(b) Binomial weights: $b - c \sum_k \binom{d-1}{k} = b - 2^{d-1} c \gt 0$, so $b \gt 2^{d-1} c$.

For $d = 4$ the thresholds are $4c$ and $8c$. With $b = 5$, $c = 1$ imitation favours volunteering and aspiration does not. The volunteer matters only when nobody else volunteers. At $x = \frac{1}{2}$, where aspiration keeps the population, this is rare in large groups; imitation also gives weight to states with few volunteers.

</details>

---

### Exercise 6: Arriving on time

In a Chicken game with mixed equilibrium $x^\ast = 0.4$ the population starts at $x_0 = 0.1$ and follows best-response dynamics. When does it reach the equilibrium? When does the replicator equation reach it?

<details><summary>Solution</summary>

Below $x^\ast$ cooperation is the best reply, so $1 - x(t) = 0.9 \thinspace e^{-t}$. The equilibrium is reached when $0.9 \thinspace e^{-t} = 0.6$, at $t = \ln 1.5 = 0.405$. The replicator equation approaches the equilibrium exponentially and never reaches it exactly.

</details>

---

### Exercise 7: A bigger triangle

Compute the corners of the Shapley triangle for win 1 and loss 3. What is the largest share that a strategy ever has in the long run? What happens to the triangle when the loss approaches the win?

<details><summary>Solution</summary>

With $a = 1$, $b = 3$: $(b^2, a^2, ab)/(a^2 + ab + b^2) = (9, 1, 3)/13$ and its cyclic shifts. The largest share is $9/13 = 0.69$. For $b \to a$ all three numbers approach $1/3$: the triangle shrinks to the centre. For $b \to \infty$ its corners approach the corners of the simplex.

</details>

---

### Exercise 8: How firm is a convention?

Two conventions pay 1 to matching players and 0 otherwise. Players choose by logit with $\beta = 3$. Which shares are possible in the long run? Which noise level $1/\beta$ would erase the conventions?

<details><summary>Solution</summary>

$h(x) = 2x - 1$, and $x = 1/(1 + e^{-3(2x-1)})$ has the solutions $0.071$, $0.5$ and $0.929$. The middle one is unstable. About 7 % of the population deviates from the convention at any time.

The conventions disappear when $\beta h'(\frac{1}{2})/4 = \beta/2 \lt 1$, that is for $\beta \lt 2$ or noise above $\frac{1}{2}$.

</details>

---

### Exercise 9: How long does a dominated twin last?

A strategy earns $\delta = 0.05$ less than another one against every opponent. (a) How long does the replicator equation need to reduce the ratio of their shares by a factor of 100? (b) Why does the answer not carry over to Smith dynamics?

<details><summary>Solution</summary>

(a) The logarithm of the ratio falls at rate $\delta$, so $t = \ln 100 / 0.05 = 92$. A small handicap means slow elimination, but elimination is certain.

(b) Under Smith dynamics the ratio also has an inflow term: players of *other* strategies move to the twin whenever it beats their current strategy, and the size of this flow does not depend on $\delta$. In a game that keeps cycling the flow never stops, and the twin settles at a positive average share (Figure 4c).

</details>
