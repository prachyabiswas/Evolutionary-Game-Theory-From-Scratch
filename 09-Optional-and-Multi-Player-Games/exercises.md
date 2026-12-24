# Module 09 · Exercises with solutions

Ten problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Moving house

Four friends are asked to help with a move. The job succeeds if at least three of them help; then everybody gets a benefit of 8. Helping costs 3. (a) Write down the sequence $d_j$. (b) What does the rule of signs say? (c) Find the interior equilibria.

<details><summary>Solution</summary>

(a) $n=4$, $m=3$: my help matters only if exactly two others help. $d = (-3, -3, 5, -3)$.

(b) Two sign changes, so there are zero or two interior equilibria.

(c) $g(x) = 8\cdot3x^{2}(1-x)-3 = 0$ means $x^{2}(1-x) = 0.125$. The maximum of the left side is $4/27 = 0.148$ at $x=2/3$, so there are two solutions: $x = 0.5$ (check: $0.25\cdot0.5 = 0.125$) and $x = 0.809$. The first is unstable, the second stable. Half of the friends must be willing to help before the idea takes off.

</details>

---

### Exercise 2: Witnesses

Calling an ambulance costs 1 (time, trouble); a rescued person is worth 10 to every witness. Compare the probability that nobody calls for 2, 5 and 20 witnesses in the stable state of the volunteer's dilemma.

<details><summary>Solution</summary>

The probability is $(c/b)^{n/(n-1)}$ with $c/b = 0.1$.

$n=2$: $0.1^{2} = 0.010$. $n=5$: $0.1^{1.25} = 0.056$. $n=20$: $0.1^{1.053} = 0.089$. More witnesses make help less likely. The limit for a large crowd is $0.1$.

</details>

---

### Exercise 3: Synergy

In a group of three every member receives $\frac b3(1+w+w^2)$ if all contribute, with $b=2.4$, $c=1$, $w=1.5$. Which outcome does the game have, and which critical mass is needed?

<details><summary>Solution</summary>

$g(0) = 0.8-1 = -0.2$ and $g(1) = 0.8\cdot2.25-1 = 0.8$: two stable states. The threshold is $x^\ast = \frac{(1/0.8)^{1/2}-1}{0.5} = \frac{1.118-1}{0.5} = 0.236$.

</details>

---

### Exercise 4: A small climate treaty

Four countries lose everything with probability $r$ unless two of them invest a fraction $c=0.2$ of their endowment. (a) From which risk on is cooperation possible? (b) Find the equilibria at $r=1$ numerically. (c) From which risk on is investing favoured by selection in the sense $\sum d_j\gt0$?

<details><summary>Solution</summary>

(a) $\bar x = \frac{1}{3}$ and $\bar\gamma = 3\cdot\frac13\cdot\frac49 = 0.444$. Cooperation is possible for $r \gt 0.2/0.444 = 0.45$.

(b) $3x(1-x)^2 = 0.2$ has the solutions $x = 0.079$ (unstable) and $x=0.689$ (stable).

(c) $\sum d_j = r-4c \gt 0$ requires $r\gt0.8$. Between $0.45$ and $0.8$ a cooperative equilibrium exists but is not the more frequent outcome under weak selection.

</details>

---

### Exercise 5: One-third law for three players

A symmetric three-player game has $d = (-1, d_1, 2)$. For which $d_1$ is a single cooperator in a large population favoured by weak selection? For which $d_1$ are cooperators more abundant?

<details><summary>Solution</summary>

First rule: $3\cdot(-1)+2d_1+1\cdot2\gt0$, so $d_1\gt\frac12$. Second rule: $-1+d_1+2\gt0$, so $d_1\gt-1$. Between $-1$ and $\frac12$ cooperators are the more frequent type in the long run although a single cooperator is at a disadvantage. The reason is that a single defector is at an even greater disadvantage.

</details>

---

### Exercise 6: The balance of loners

For groups of $n=3$ with $r=2.5$ and $\sigma=1$ find the interior equilibrium of the optional public goods game by hand.

<details><summary>Solution</summary>

$F(z) = 1+1.5z^{2}-\frac{2.5}{3}(1+z+z^{2}) = 0.6667z^{2}-0.8333z+0.1667$. The zeros are $z = 0.25$ and $z=1$; the second is always there and has no meaning for the game. So $\hat z=0.25$.

Among participants the share of cooperators is $\frac{\sigma}{r-1} = \frac23$. The equilibrium is $x = 0.5$, $y=0.25$, $z=0.25$.

</details>

---

### Exercise 7: How expensive is a good institution?

In a town of groups with ten members, a contribution costs 2. (a) How large must the fund per participant be to protect full cooperation by penalties? (b) How large to escape from full defection if taking part is compulsory? (c) What does paper 30 say if people may stay away?

<details><summary>Solution</summary>

(a) $c/n = 0.2$. (b) $c = 2$, ten times as much. (c) The smaller value $0.2$ is enough in the long run, because defectors are first replaced by non-participants, and from there cooperators can return.

</details>

---

### Exercise 8: Punishers and their friends

A group game has $n=4$, $r=2$, $c=1$, a fine of $\beta=0.5$ and a cost of $\gamma=0.2$ per punishment. (a) Which share of punishers holds defectors down? (b) How much more does a non-punishing cooperator earn than a punisher when 10% of the population defect?

<details><summary>Solution</summary>

(a) $z^\ast = \frac{1-2/4}{0.5\cdot3} = \frac13$. (b) $\gamma(n-1)y = 0.2\cdot3\cdot0.1 = 0.06$. The difference is small, but it never changes its sign: punishers lose ground until the last defector has gone.

</details>

---

### Exercise 9: Dividing a budget

Two partners share the return of a joint project equally. Partner 1 turns each unit into $1.6$ units, partner 2 into $1.2$. (a) How should a budget of 100 be divided to make full contribution as stable as possible? (b) Compare the necessary continuation probability with that of an equal division.

<details><summary>Solution</summary>

(a) $\frac{e_1}{e_2} = \sqrt{\frac{1.2\cdot0.8}{1.6\cdot0.4}} = \sqrt{1.5} = 1.225$, so $55$ and $45$.

(b) $\delta_{\min} = \sqrt{\frac{0.4\cdot0.8}{1.6\cdot1.2}} = 0.408$. With equal shares the less productive partner needs $\delta\ge\frac{2-1.2}{1.6} = 0.5$.

</details>

---

### Exercise 10: Setting a quota

A lake with capacity $R_m = 1000$ and growth rate $r=0.4$ is used by $N=1000$ families. (a) Which quota $b_m$ keeps the stock at half of its capacity if everybody obeys? (b) Violators take 50% more. Which expected fine $p\beta$ is needed to make this state stable? (c) What happens if the quota is raised to $0.45$?

<details><summary>Solution</summary>

(a) $e_C = b_m$ and $y = 1000(1-b_m/0.4) = 500$ give $b_m = 0.2$.

(b) $p\beta \gt \alpha b_m(1-e_C/r) = 0.5\cdot0.2\cdot0.5 = 0.05$.

(c) $e_C = 0.45 \gt r$: the stock vanishes, however strictly the quota is enforced.

</details>
