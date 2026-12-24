# Module 10 · Exercises with solutions

Eleven problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Two inferior strategies

Everybody plays strategy 1 and earns 4. Against this population strategy 2 earns 3 and strategy 3 earns 1. (a) How common are strategies 2 and 3 if adults switch at random with $\mu = 0.01$? (b) How common are they if there is no switching but 1% of all births are errors, split equally? (c) What changes in (b) if every payoff is raised by 6?

<details><summary>Solution</summary>

(a) Inflow over disadvantage: $x_2 = 0.01/1 = 0.010$ and $x_3 = 0.01/3 = 0.0033$. Numerical integration with $a_{12} = a_{13} = 2$, $a_{22} = a_{23} = 1$, $a_{32} = a_{33} = 0$ gives 0.0099 and 0.0033.

(b) Errors arrive at the rate $Q_{12}\cdot a_{11} = 0.005\cdot4 = 0.02$. So $x_2 = 0.02$ and $x_3 = 0.0067$ (numerically 0.0194 and 0.0066).

(c) The disadvantages stay at 1 and 3, but the inflow becomes $0.005\cdot10 = 0.05$. Now $x_2 = 0.05$ and $x_3 = 0.017$. The game is the same, the result is not: with errors at birth the baseline payoff has to be reported.

</details>

---

### Exercise 2: A Stag Hunt with switching

In the Stag Hunt with $R=3$, $S=0$, $T=2$, $P=1$ and random switching at rate $\mu$, how large may $\mu$ be if at least 80% of the population should cooperate in the better state?

<details><summary>Solution</summary>

With $q = 1$ the equation is $\dot x = (2x-1)\left[x(1-x) - \mu\right]$. The good state solves $x(1-x) = \mu$ with $x \gt \frac12$. For $x = 0.8$ this gives $\mu = 0.16$.

At $\mu = 0.16$ the bad state has 20% cooperators, and $\frac12$ is still the boundary between them. At $\mu = 0.25$ all three states merge.

</details>

---

### Exercise 3: A harmless delay

Snowdrift game with $R=2$, $S=1$, $T=3$, $P=0$; all payoffs are computed from shares that are $\tau$ old. (a) Show that random switching at rate $\mu$ gives $\alpha = \frac12$ and $\beta = -2\mu$ at the mixed state $\frac12$. (b) What is the critical delay for $\mu = 0.1$? (c) From which $\mu$ on is every delay harmless?

<details><summary>Solution</summary>

(a) $\dot x = x(1-x)\left[1 - 2x_\tau\right] - \mu(2x - 1)$, where $x_\tau$ is the old share. At $x = \frac12$ the derivative with respect to $x_\tau$ is $\frac14\cdot(-2) = -\frac12 = -\alpha$. The derivative with respect to the present $x$ is $-2\mu = \beta$, because the bracket vanishes at $\frac12$.

(b) $\tau_H = \arccos(-0.4)/\sqrt{0.25 - 0.04} = 1.982/0.458 = 4.33$, compared with $\pi = 3.14$ without mutation.

(c) The recipe needs $\alpha + \beta \gt 0$, that is $\mu \lt \frac14$. For $\mu \ge 0.25$ the damping by switching is stronger than the delayed feedback, and no delay causes an oscillation.

</details>

---

### Exercise 4: Hedge in numbers

A program chooses among four actions in 5000 rounds. Payoffs lie between 0 and 1. (a) Which learning rate does the theory recommend, and what is the guaranteed regret? (b) What changes if payoffs lie between 0 and 10? (c) How many rounds are needed for a regret of at most 0.005 per round?

<details><summary>Solution</summary>

(a) $\eta = \sqrt{8\ln4/5000} = 0.047$. The bound is $\sqrt{5000\ln4/2} = 58.9$, or $0.0118$ per round.

(b) Divide payoffs by 10, use the theory, multiply back: the bound becomes $589$ and the rate on the original payoffs $0.0047$.

(c) $\sqrt{\ln4/(2T)} \le 0.005$ means $T \ge \ln4/(2\cdot0.005^2) = 27{,}726$ rounds.

</details>

---

### Exercise 5: Discrete steps

(a) Two Hedge learners with $\eta = 0.2$ play Matching Pennies. Player 1 uses $(0.8, 0.2)$, player 2 $(0.5, 0.5)$. By how much does the distance $D$ to the equilibrium grow in this round? (b) One population uses Hedge in the Snowdrift game $R=3$, $S=1$, $T=5$, $P=0$. Which learning rates are safe?

<details><summary>Solution</summary>

(a) Player 1's payoffs are $Ay = (0, 0)$: her strategy and her part of $D$ do not change. Player 2's payoffs are $-(0.6)$ and $+0.6$. His part grows by $\ln\left(\frac12e^{-0.12} + \frac12e^{0.12}\right) - 0 = \ln\cosh0.12 = 0.00718$. The second-order rule gives $\frac12\eta^2\cdot0.36 = 0.0072$.

(b) $x^\ast = \frac{S-P}{(S-P)+(T-R)} = \frac13$ and $g' = R - S - T + P = -3$. The limit is $\eta = 2/\left(\frac29\cdot3\right) = 3$. For larger rates the population alternates between states with few and with many cooperators.

</details>

---

### Exercise 6: The learner as a small population

Two medicines succeed with probability 0.9 and 0.8. A Cross learner starts undecided and uses $\alpha = 0.1$. (a) With which probability does it end at the better medicine? (b) How small must $\alpha$ be for 95%? (c) Why is a fast learner dangerous here?

<details><summary>Solution</summary>

(a) $k = 2/0.1 + 1 = 21$ and $\rho = 0.85$. $\varphi = \frac{1 - (0.85/0.9)^{21}}{1 - (0.8/0.9)^{21}} = \frac{1 - 0.301}{1 - 0.084} = 0.763$.

(b) Solving $\varphi = 0.95$ numerically gives $\alpha = 0.039$, so $k \approx 52$.

(c) Both medicines usually succeed, and every success strengthens the one that was just used. A fast learner decides after a few lucky cases. The small difference of the success rates shows only in long experience, and that requires a small $\alpha$.

</details>

---

### Exercise 7: A critical temperature

A population of Q-learners plays a coordination game with payoff 3 for agreeing on A, 1 for agreeing on B and 0 otherwise. Above which temperature does the convention B disappear?

<details><summary>Solution</summary>

The advantage of A is $3x - (1-x) = 4x - 1$. Rest points solve $\ln\frac{x}{1-x} = (4x-1)/\tau$. Two of them merge where the slopes agree, $\frac{1}{x(1-x)} = \frac4\tau$, so $\tau = 4x(1-x)$.

Insert: $\ln\frac{x}{1-x} = \frac{4x-1}{4x(1-x)}$. The solution below $\frac14$ is $x = 0.0753$, which gives $\tau = 0.279$.

For $\tau$ just above this value all learners end near A; at $\tau = 0.5$ the only equilibrium has 99.7% A.

</details>

---

### Exercise 8: Taking turns

Two states, in both the dilemma $R=4$, $S=0$, $T=6$, $P=1$. Equal actions change the state with probability 0.1, different actions with probability 0.9. In state 1 player 1 exploits player 2, in state 2 the roles are exchanged. (a) From which discount factor on is this an equilibrium for the exploited player? (b) Is it a good idea?

<details><summary>Solution</summary>

(a) $H - L = \frac{6(1-\gamma)}{1+0.8\gamma}$. Defecting instead of being exploited gains $P = 1$ now and lowers the probability of a change by 0.8. The condition $0.8\gamma(H-L) \ge (1-\gamma)P$ becomes $4.8\gamma \ge 1 + 0.8\gamma$, so $\gamma \ge 0.25$.

(b) The average payoff is $\frac{T+S}{2} = 3$ and mutual cooperation gives 4. Turn-taking is an equilibrium but not efficient, because $T + S \lt 2R$.

</details>

---

### Exercise 9: Three fishers

Three fishers play the tipping environment with $c=2$, $r=1.5$, $m=-4$, $q_c=0.3$, $q_r=0.05$. (a) Find $\gamma_C$ and $\gamma_D$. (b) How much guilt is needed so that players with $\gamma = 0.5$ can sustain cooperation?

<details><summary>Solution</summary>

(a) $A = \frac{0.3\cdot(2\cdot0.5 + 4)}{2\cdot1.5} = 0.5$, so $\gamma_C = \frac{1}{0.5 + 0.95} = 0.690$. $B = \frac{0.3\cdot4}{3} = 0.4$, so $\gamma_D = \frac{1}{0.4 + 1 - 0.35} = 0.952$.

(b) $\gamma_C = 0.5$ requires $A + 0.95 = 2$, that is $A = 1.05$. With guilt the denominator is $2(1.5 - 3\beta_g)$, so $1.5 = 2.1\cdot(1.5 - 3\beta_g)$ and $\beta_g = 0.262$.

</details>

---

### Exercise 10: How many bots?

(a) In a donation game with $\beta c = 0.5$, which share of committed cooperators that people imitate makes everybody cooperate? What does a share of 20% achieve? (b) In the Snowdrift game $R=3$, $S=1$, $T=5$, $P=0$ people do not imitate bots. Which bots, and how many, bring all people to cooperate? Is the result desirable?

<details><summary>Solution</summary>

(a) $z_c = 1 - e^{-0.5} = 0.393$. For $z = 0.2$: $x^\ast = \frac{0.2}{0.8\cdot(e^{0.5} - 1)} = 0.385$.

(b) Without bots $x^\ast = \frac13$. Defecting bots are needed, $z \ge 1 - x^\ast = \frac23$. All people then cooperate, but two thirds of the population are defectors who live on them. The total share of cooperators is still $\frac13$. The behaviour of the people and their welfare are different questions.

</details>

---

### Exercise 11: Reading a transcript

A chat agent plays many short repeated games. After the outcome CD (it cooperated, the partner defected) it cooperated in 3 of 12 cases, after DD in 0 of 40 cases. (a) Estimate $p_{CD}$ and $p_{DD}$ with 95% intervals and the prior $\mathrm{Beta}(\frac12,\frac12)$. (b) Can you exclude that the agent forgives one third of all defections? (c) What would you do next?

<details><summary>Solution</summary>

(a) $p_{CD}$: posterior $\mathrm{Beta}(3.5, 9.5)$, mean $0.27$, interval 0.08 to 0.53. $p_{DD}$: posterior $\mathrm{Beta}(0.5, 40.5)$, mean $0.012$, interval 0.00 to 0.06.

(b) No. One third lies well inside the first interval. The data are compatible with a generous strategy and with a nearly unforgiving one. For DD we can say much more: the agent almost never leaves mutual defection by itself.

(c) Collect more CD cases: use a partner that defects at random, also early in the conversation while the agent still cooperates. About 70 visits narrow the interval to roughly $\pm0.1$.

</details>
