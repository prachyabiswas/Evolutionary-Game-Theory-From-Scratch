# Module 08 · Exercises with solutions

Ten problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Temperatures

Compute the temperatures of the path with three nodes. Is the graph isothermal? Use exact reasoning to find the fixation probability of a mutant with fitness $r=2$ that starts in the middle, under birth-death updating.

<details><summary>Solution</summary>

The end nodes have one neighbour, the middle node has two. $T_{\text{middle}} = 1 + 1 = 2$ and $T_{\text{end}} = 1/2$ each. The graph is not isothermal.

Let $A$ be the probability of fixation from "middle only", $B$ from "one end only", $C$ from "middle and one end", $D$ from "both ends". Only events that change the state matter.

Middle only: the middle spreads at rate $r = 2$, the two residents at the ends replace it at rate $1+1 = 2$. So $A = \frac{2}{4}C$.

One end only: the end takes the middle at rate $2$; the resident middle replaces the mutant end at rate $1/2$; the other end changes nothing. So $B = \frac{2}{2.5}C = 0.8\thinspace C$.

Middle and one end: the middle spreads to the last end at rate $2\cdot\frac12 = 1$; the resident end takes the middle at rate $1$. So $C = \frac12\cdot1 + \frac12B$.

From the last two equations $C = \frac{0.5}{1-0.4} = 0.833$, hence $A = 0.417$ and $B = 0.667$. The average over the starting nodes is $(0.417+2\cdot0.667)/3 = 0.583$. The Moran process gives $\frac{1-1/2}{1-1/8} = 0.571$, so the path is a weak amplifier.

</details>

---

### Exercise 2: One rule, two numbers

A mutant is 10% fitter than the residents. Estimate its fixation probability in a population of 1000 that is (a) well-mixed, (b) a star with birth-death updating, (c) a star with death-birth updating.

<details><summary>Solution</summary>

(a) $1-1/1.1 = 0.091$. (b) $1-1/1.21 = 0.174$. (c) $r/N = 0.0011$, hardly more than the neutral value $0.0010$. The same graph makes selection twice as effective or almost blind.

</details>

---

### Exercise 3: Walks and similarity

On a large random graph every player has five neighbours. (a) What is the similarity between direct neighbours and between players at distance two? (b) Verify $g_2 = g_1$ with these numbers. (c) Which benefit is needed under death-birth and under imitation updating if cooperation costs 1?

<details><summary>Solution</summary>

(a) $\lambda_1 = 1/4$ and $\lambda_2 = 1/16$. (b) $g_2 = \frac15 + \frac45\cdot\frac1{16} = 0.2+0.05 = 0.25 = g_1$. (c) More than $5$ under death-birth and more than $7$ under imitation updating.

</details>

---

### Exercise 4: Stag Hunt on a graph

For the game $R=5$, $S=0$, $T=4$, $P=3$ find the largest degree $k$ of a large regular graph for which death-birth updating favours the efficient strategy.

<details><summary>Solution</summary>

The condition is $\sigma(R-P) \gt T-S$, so $\sigma \gt 4/2 = 2$. With $\sigma = \frac{k+1}{k-1}$ we get $k+1 \gt 2k-2$, that is $k \lt 3$. Only the cycle with $k=2$ ($\sigma = 3$) works. At $k=3$ the condition holds with equality.

</details>

---

### Exercise 5: Snowdrift on two rules

Consider the Snowdrift game with $r = 0.4$ on a large graph with $k=5$. Compute the stable share of cooperators under weak selection for (a) pairwise comparison and (b) death-birth updating. Compare with the well-mixed population.

<details><summary>Solution</summary>

$R=1$, $S=0.6$, $T=1.4$, $P=0$; well-mixed: $x^\ast = 0.6$.

(a) $H = \frac{1-2r}{k-2} = \frac{0.2}{3} = 0.067$, so $x^\ast = 0.667$.

(b) $H = \frac{(k+1)R+S-T}{(k+1)(k-2)} = \frac{6-0.8}{18} = 0.289$, so $S' = 0.889$, $T' = 1.111$ and $x^\ast = \frac{0.889}{0.889+1.111-1} = 0.889$.

Both rules raise cooperation here, death-birth updating much more.

</details>

---

### Exercise 6: Who pays for the hub?

On two joined stars with ten leaves each, all players produce a good with fixed benefit $b$ and fixed cost $c=1$ (ff good). (a) Compute the payoff of a hub and of a leaf. (b) For which $b$ does a leaf have a positive payoff? (c) Compare with the critical ratio $0.461$.

<details><summary>Solution</summary>

A leaf has one neighbour and gives it the whole $b$. A hub has eleven neighbours and gives $b/11$ to each.

(a) Hub: $10b+\frac{b}{11}-1$. Leaf: $\frac b{11}-1$. At $b = 0.553$ these are $4.58$ and $-0.95$.

(b) Only for $b \gt 11$.

(c) Between $0.461$ and $11$ producers are favoured by selection although the 20 leaves would be better off if nobody produced. This is harmful prosociality for more than 90% of the population.

</details>

---

### Exercise 7: Thresholds on another lattice

Repeat the counting argument of Nowak and May for a lattice with *four* neighbours and self-interaction. For which $b$ can both strategies invade along a straight front and at a corner of a large block?

<details><summary>Solution</summary>

A cooperator inside a cluster scores $5$. At a straight front a cooperator scores $4$ (itself, two in its row, one behind), a defector opposite sees one cooperator and scores $b$. Cooperators win the front if $4 \gt b$, unless the defector finds a better defector to copy, which is not the case at a straight front.

A corner defector of a rectangular block sees two cooperators and scores $2b$. Its cooperating neighbours have three cooperating neighbours or more and score $4$; behind them there are cooperators with the full score $5$. The corner grows if $2b \gt 5$, that is $b \gt 2.5$.

Both strategies invade for $2.5 \lt b \lt 4$. The interval is wider than with nine interactions, and it lies at larger $b$.

</details>

---

### Exercise 8: Choosing partners

Players meet in the donation game with $b/c = 2$. Links between cooperators are cut with probability $0.1$ and all other links with probability $\beta$ when a pair is considered; missing links form with probability $0.2$. Links change much faster than strategies. For which $\beta$ is cooperation stable against rare defectors?

<details><summary>Solution</summary>

Let $c=1$, $b=2$: $R = 1$, $T = 2$. Cooperation is stable if $\varphi_{CC}R \gt \varphi_{CD}T$.

$\varphi_{CC} = \frac{0.2}{0.3} = \frac23$ and $\varphi_{CD} = \frac{0.2}{0.2+\beta}$. The condition is $\frac23 \gt \frac{0.4}{0.2+\beta}$, so $\beta \gt 0.4$. Links to defectors must be cut at least four times as fast as links between cooperators.

</details>

---

### Exercise 9: Transitions between games

Farmers have eight neighbours. Helping costs $1$. While both help, the benefit is $b_1$; after any other outcome it drops to $b_2 = b_1-0.8$. (a) Which $b_1$ is needed under death-birth updating? (b) How large would the drop have to be under birth-death updating? (c) What is the class of the effective game in case (b)?

<details><summary>Solution</summary>

(a) $b_1 \gt 8-\frac{7}{2}\cdot0.8 = 5.2$ instead of $8$.

(b) $\Delta b \gt 2$, whatever $b_1$ is.

(c) $R = b_1-1$, $T = b_1-\Delta b \lt b_1-2$, so $R \gt T$; $P = 0 \gt S = -1$. The effective game is a Stag Hunt in which cooperation is risk dominant.

</details>

---

### Exercise 10: Helping by weakening

In the invasion model all rates are $1$. A farmer weakens species 1, which he wants to get rid of, to $z_1 = 0.4$. (a) What happens to its density in a large population? (b) What would happen if he weakened species 0 instead?

<details><summary>Solution</summary>

The densities are proportional to $(z_1, z_2, z_0)$.

(a) $(0.4, 1, 1)/2.4 = (0.167, 0.417, 0.417)$. Species 1 becomes *more* common: from $0.333$ to $0.417$. Species 2 is now attacked less often, becomes common, and removes species 0, the predator of species 1.

(b) With $z_0 = 0.4$ the densities are $(1, 1, 0.4)/2.4$. Species 1 also rises to $0.417$, because its predator attacks less often. To reduce species 1 he must lower $z_2$, the rate of the species that attacks its predator: $(1, 0.4, 1)/2.4$ gives $0.167$.

</details>
