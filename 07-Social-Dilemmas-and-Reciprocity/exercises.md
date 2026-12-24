# Module 07 · Exercises with solutions

Ten problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Counting help

In a village cooperators receive help in 60 % of their encounters and defectors in 30 %. Helping costs 1. How large must the benefit be for cooperation to pay? Which of the five mechanisms is at work?

<details><summary>Solution</summary>

The assortment is $a = 0.6 - 0.3 = 0.3$, so $b \gt 1/0.3 = 3.33$. The numbers do not reveal the mechanism. The same assortment could come from repeated encounters with $w = 0.3$, from reputations known with $q = 0.3$, from relatedness $r = 0.3$ or from groups with $m/(n+m) = 0.3$. To find out, one has to observe *why* cooperators are helped more often.

</details>

---

### Exercise 2: From dilemma to coordination

The game $(R, S, T, P) = (3, 0, 5, 1)$ is repeated with $w = 0.6$. (a) Which class does it belong to now? (b) Which share of reciprocators is needed for reciprocity to spread?

<details><summary>Solution</summary>

(a) $D_g' = 1$ and $D_r' = 0.5$ become $0.4 - 0.6 = -0.2$ and $0.4 \cdot 0.5 = 0.2$: a Stag Hunt.

(b) The unstable point is $x^\ast = \frac{D_r'}{D_r' - D_g'} = \frac{0.2}{0.4} = 0.5$. Reciprocity is protected once it is common, but half of the population must adopt it first.

</details>

---

### Exercise 3: Groups that compete

There are 12 groups with at most 10 members. Which benefit-to-cost ratio does group selection require (a) by the exact weak-selection formula, (b) by the approximation $1 + n/m$? Why are the two different?

<details><summary>Solution</summary>

(a) $1 + \frac{10}{12 - 2} = 2$. (b) $1 + \frac{10}{12} = 1.83$. With few groups a splitting group replaces a noticeable part of its competitors, and the within-group disadvantage contains the term $b$ from helping competitors. Both corrections vanish for many groups.

</details>

---

### Exercise 4: Even clones can disagree

Apply kin selection with $r = 1$ to an arbitrary game. For which games does the dilemma persist? Interpret the condition.

<details><summary>Solution</summary>

The map gives $D_g' \to \frac{D_g' - D_r' - 1}{2}$ and $D_r' \to \frac{D_r' - D_g' - 1}{2}$. The new greed is positive if $D_g' - D_r' \gt 1$, which is $S + T \gt 2R$. The new fear is positive if $D_r' - D_g' \gt 1$, which is $S + T \lt 2P$.

For clones only the sum of payoffs counts. In the first case a mixed pair earns more than two cooperators, and the best family is not uniform: the game becomes a Chicken game about who does what. In the second case mixed pairs are so inefficient that clones face a coordination problem.

</details>

---

### Exercise 5: Two papers, one line

One paper studies the Snowdrift game with $r = \frac{c}{2b-c}$, another the Hawk–Dove game with $V/C$. The first reports that a network inhibits cooperation at $r = 0.7$. To which value of $V/C$ should the second paper compare its results? What are the coordinates in the dilemma plane?

<details><summary>Solution</summary>

Both parametrisations lie on the line $D_r' = D_g' - 1$ with $D_g' = r$ and $D_g' = V/C$. So $r = 0.7$ corresponds to $V/C = 0.7$ and to the point $(0.7, -0.3)$. If the papers use the same update rule, their noise must also be scaled: $\beta' = \beta(R - P)$ with $R - P = b - \frac{c}{2}$ in the first and $\frac{C}{2}$ in the second.

</details>

---

### Exercise 6: What a Chicken game loses

A Chicken game has $D_g' = 0.5$ and $D_r' = -0.25$. Compute the evolutionary outcome, the mean payoff and the social efficiency deficit. Network reciprocity with $k = 4$ is added. What happens to the deficit?

<details><summary>Solution</summary>

$x^\ast = \frac{0.25}{0.75} = \frac{1}{3}$ and $\bar y = (1 + 0.5) \cdot \frac{1}{3} = 0.5$. Since $G = 0.75 \le 1$, the optimum is full cooperation with value 1 and the deficit is $0.5$.

With $k = 4$: $\eta = \frac{4 - 0.25}{10} = 0.375$, so the new point is $(0.125, -0.625)$, still Chicken, with $x^\ast = \frac{0.625}{0.75} = 0.83$. In the *original* payoffs the population earns $\bar y(0.83) = 1.75 \cdot 0.833 - 0.75 \cdot 0.694 = 0.94$. The deficit falls from $0.5$ to $0.06$.

</details>

---

### Exercise 7: How forgiving may I be?

You play the repeated game $(R, S, T, P) = (3, 0, 5, 1)$ with a long future. You always reward cooperation. With which probability may you forgive a defection and still be a partner?

<details><summary>Solution</summary>

$q^\ast = \min \left( 1 - \frac{T-R}{R-S}, \frac{R-P}{T-P} \right) = \min \left( 1 - \frac{2}{3}, \frac{2}{4} \right) = \frac{1}{3}$. The first bound protects against co-players who alternate between defection and cooperation, the second one against permanent defectors. Here the alternators are the more dangerous ones.

</details>

---

### Exercise 8: A state without value

In a stochastic game the poor state offers no gain at all, $b_2 = c$. Only mutual cooperation leads to the good state. When is Win-Stay Lose-Shift stable? Compare with a permanent good state.

<details><summary>Solution</summary>

$2b_1 - b_2 \ge 2c$ becomes $2 b_1 \ge 3c$, so $b_1 \ge 1.5c$ instead of $2c$. The poorer the poor state, the stronger the threat: each unit of $b_2$ that is lost there allows $b_1$ to be half a unit smaller.

</details>

---

### Exercise 9: The price of a good name

In a community two members meet again in later rounds with $w = 0.5$ per round, as donors or recipients with equal probability. Which benefit-to-cost ratio do the leading eight need if there are no errors? What if $w \to 1$?

<details><summary>Solution</summary>

$\frac{b}{c} \gt \frac{2}{w} - 1 = 3$. For $w \to 1$ the ratio approaches 1: in a permanent community any useful help can be sustained by reputation.

</details>

---

### Exercise 10: Repairing image scoring

Image scoring uses only the action. Change as few of its eight entries as possible to obtain one of the leading eight. Which moral principle did you add?

<details><summary>Solution</summary>

Image scoring says: help is good, refusal is bad, for all four combinations of reputations. Compare with Figure 5(a). The first four rows agree with image scoring. The fifth row, "good donor refuses bad", must change from B to G. With this single change the entries for a bad recipient are: good donor helps G, bad donor helps G, bad donor refuses B. This is norm 5. The added principle is *justified punishment*. Under this norm a bad donor must help a bad recipient to regain a good name.

</details>
