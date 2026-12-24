# 02 · Evolutionary Stability

**Goal.** Define an evolutionarily stable strategy (ESS), prove that three definitions agree, and compute how large an invasion a population can repel.

## 2.1 The definition

Take a population in which everybody plays $x$. A small share $\varepsilon$ switches to a mutant strategy $y$. The average opponent now plays $(1-\varepsilon)x + \varepsilon y$.

**Definition (Maynard Smith & Price 1973).** $x$ is an **evolutionarily stable strategy** if for every $y \ne x$ there is a threshold $\bar\varepsilon_y \gt 0$ such that for all $0 \lt \varepsilon \lt \bar\varepsilon_y$

```math
u\bigl(x,\; (1-\varepsilon)x + \varepsilon y\bigr) \;>\; u\bigl(y,\; (1-\varepsilon)x + \varepsilon y\bigr) .
```

In words: after any sufficiently small invasion, residents do better than mutants.

## 2.2 The two conditions

Because $u$ is linear in its second argument, the inequality reads

```math
(1-\varepsilon)\,\bigl[u(x,x) - u(y,x)\bigr] + \varepsilon\,\bigl[u(x,y) - u(y,y)\bigr] > 0 .
```

For very small $\varepsilon$ the first bracket decides, unless it is zero. Therefore $x$ is an ESS exactly when for every $y \ne x$

1. **equilibrium condition**: $u(x, x) \ge u(y, x)$;
2. **stability condition**: if $u(x, x) = u(y, x)$, then $u(x, y) \gt u(y, y)$.

*Proof.* If the first bracket is negative, the inequality fails for small $\varepsilon$, so condition 1 is necessary. If it is positive, the inequality holds for small $\varepsilon$ whatever the second bracket is. If it is zero, the inequality holds exactly when the second bracket is positive. $\square$

The second condition is what the example of Section 1.4 violates: $u(1, 1) = u(2, 1) = 1$, but $u(1, 2) = 1 \lt 2 = u(2, 2)$.

A strategy that satisfies condition 1 strictly for all $y$ is a **strict** equilibrium and needs no second condition. So every strict symmetric equilibrium is an ESS.

## 2.3 The invasion barrier

How small is "sufficiently small"? Write $a = u(x,x) - u(y,x)$ and $b = (x - y)^\top A (x - y)$. The resident's advantage at mutant share $\varepsilon$ is

```math
(x - y)^\top A\,\bigl[(1-\varepsilon)x + \varepsilon y\bigr] = (x-y)^\top A\,x - \varepsilon\,(x-y)^\top A\,(x-y) = a - \varepsilon\,b .
```

It is a straight line in $\varepsilon$ that starts at $a \ge 0$. So

```math
\bar\varepsilon_y = \begin{cases} 1 & \text{if } b \le a \text{ and } (a > 0 \text{ or } b < 0), \\ a/b & \text{if } 0 < a < b . \end{cases}
```

**Worked example: the Stag Hunt** with $R = 4$, $S = 0$, $T = 3$, $P = 2$.

1. Resident Stag, mutant Hare: $a = 4 - 3 = 1$ and $b = 4 - 0 - 3 + 2 = 3$. Barrier $\tfrac13$.
2. Resident Hare, mutant Stag: $a = 2 - 0 = 2$ and again $b = 3$. Barrier $\tfrac23$.
3. The two barriers add up to one, and both are distances to the mixed equilibrium $x^\ast = \tfrac23$: a population of stag hunters breaks down once more than a third hunt hares.

![Invasion of a strict equilibrium and the Hawk-Dove game](../figures/fig01_invasion.png)

**Figure 1.** (a) Payoffs of residents and mutants in the Stag Hunt against the share of mutants. The lines cross at the invasion barrier. (b) Payoffs in the Hawk–Dove game of Chapter 03 against the share of Hawks. The dashed curve is $u(p^\ast, q) - u(q, q)$, the advantage of the ESS $p^\ast$ in a population that plays $q$; it is positive everywhere except at the ESS itself.

**One barrier for all mutants.** In a finite game an ESS has a *uniform* barrier: a single $\bar\varepsilon \gt 0$ that works against every mutant (Weibull 1995, Chapter 2). The barrier along a ray from $x$ shrinks in proportion to the distance of the mutant, so the smallest one belongs to mutants on the boundary of the simplex. `uniform_barrier` uses this.

## 2.4 Local superiority

**Theorem (Hofbauer, Schuster & Sigmund 1979).** $x$ is an ESS if and only if

```math
u(x, y) > u(y, y) \qquad\text{for all } y \ne x \text{ close to } x .
```

*Idea.* Every $y$ near $x$ can be written as $(1-\varepsilon)x + \varepsilon z$ with $z$ on a face of the simplex that does not contain $x$. Subtract $(1 - \varepsilon) u(x, y)$ from both sides of $u(x,y) \gt u(y,y) = (1-\varepsilon)u(x,y) + \varepsilon u(z,y)$: what remains is $u(x, y) \gt u(z, y)$, the invasion condition for mutant $z$ at share $\varepsilon$. The uniform barrier supplies one $\varepsilon$ that is good for all $z$. $\square$

This form does not mention mutants at all. It says that in every nearby *population state* $y$, the strategy $x$ earns more than the average. That is exactly the inequality that makes the relative entropy $D_{\mathrm{KL}}(x\Vert y)$ decrease along the replicator equation (Module 01, Section 5.3). So an ESS attracts all nearby states. Module 04 makes this precise.

## 2.5 Neutral stability

Replace the strict inequality in the definition by $\ge$. The strategy is then called **neutrally stable** (NSS): no mutant can do better than residents, but some may do equally well and drift in.

The standard example is reciprocity. In a population of Tit-for-Tat players everybody cooperates all the time. An unconditional cooperator does exactly as well, so the second condition holds with equality, and Tit-for-Tat is neutrally stable at best. Unconditional cooperators can accumulate by chance until defectors find enough victims. Module 07 follows this story through finite populations.

## 2.6 What the concept leaves open

1. *One mutant at a time.* The definition considers one mutant strategy, not several at once.
2. *Infinite population.* With $N$ individuals the smallest possible invasion has size $1/N$, and chance matters. An ESS can be replaced, and a strategy that is not an ESS can persist for a long time (Module 06).
3. *Resistance, not reachability.* An ESS resists invasion. Nothing in the definition says that evolution finds it. Chapter 06 shows a trait value that no mutant can invade but that evolution walks away from.
4. *No structure.* Everybody meets everybody. On a network, a strategy that is not an ESS of the matrix game can survive in clusters (Module 08).

## Key takeaways

- $x$ is an ESS if residents beat every sufficiently rare mutant; equivalently, $x$ is a best reply to itself and beats its alternative best replies on their own ground.
- The resident's advantage is linear in the mutant share, which gives the invasion barrier $a/b$ in closed form.
- An ESS earns more than the average in every nearby population state. This is the link to dynamics.
- Neutral stability allows drift, which is how cooperation by Tit-for-Tat can erode.

**Code.** `ess.stability`: `invasion_barrier`, `uniform_barrier`, `is_ess`. **Tests.** `test_exact_test_agrees_with_the_definition`, `test_invasion_barrier_worked_example`, `test_invasion_barrier_is_where_the_advantage_vanishes`.
