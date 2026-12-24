# 02 · Hedge, Regret and Cycles

**Goal.** Study a learner who sees the payoffs of all actions. Prove that it does nearly as well as the best fixed action, find out what this means in games, and explain why its play nevertheless cycles, drifts to the boundary or becomes chaotic.

## 2.1 Hedge and its regret

Module 01, Section 8.4, introduced the **multiplicative weights** or **Hedge** rule (Freund & Schapire 1997). The learner keeps a score $S_i$, the sum of all past payoffs of action $i$, and plays

```math
x_{t,i} = \frac{e^{\eta S_{t,i}}}{\sum_j e^{\eta S_{t,j}}}, \qquad S_{t+1,i} = S_{t,i} + u_{t,i} .
```

To first order in the learning rate $\eta$ this is an Euler step of the replicator equation. The learner's mind is a population of actions, and the score is accumulated fitness.

The **regret** after $T$ rounds compares the learner with the best fixed action in hindsight:

```math
\mathrm{Reg}_T = \max_i\sum_{t=1}^T u_{t,i} - \sum_{t=1}^T x_t\cdot u_t .
```

**The bound, step by step.** Let all payoffs lie in $[0,1]$ and let $W_t = \sum_i e^{\eta S_{t,i}}$, so $W_1 = n$.

1. *One round.* $\dfrac{W_{t+1}}{W_t} = \sum_i x_{t,i}\thinspace e^{\eta u_{t,i}}$. This is the mean of $e^{\eta u}$ for a random variable $u$ in $[0,1]$ with mean $x_t\cdot u_t$. Hoeffding's lemma bounds it: $\ln\dfrac{W_{t+1}}{W_t} \le \eta\thinspace x_t\cdot u_t + \dfrac{\eta^2}{8}$.
2. *All rounds.* Sum over $t$: $\ln\dfrac{W_{T+1}}{n} \le \eta\sum_t x_t\cdot u_t + \dfrac{\eta^2T}{8}$.
3. *From below.* $W_{T+1}$ is at least its largest term: $\ln W_{T+1} \ge \eta\max_iS_{T+1,i}$.
4. *Combine* and divide by $\eta$:

```math
\boxed{\;\mathrm{Reg}_T \le \frac{\ln n}{\eta} + \frac{\eta T}{8}\;} \qquad\text{and with }\ \eta = \sqrt{8\ln n/T}: \qquad \mathrm{Reg}_T \le \sqrt{\tfrac{1}{2}T\ln n} .
```

Nothing was assumed about where the payoffs come from. They may be random, or chosen by an opponent who knows the algorithm. The regret per round goes to zero like $1/\sqrt T$. For $n = 2$ and $T = 1000$ the best rate is $\eta = 0.074$ and the regret is at most $18.6$. An opponent who always gives the payoff to the action that the learner uses less achieves $9.3$; random payoffs give about $5$ (Figure 2a).

## 2.2 What no regret means in a game

Now all players use rules with vanishing regret and play each other.

**Two-player zero-sum games.** Let player 1 earn $x\cdot Ay$ and player 2 the opposite. Denote time averages by a bar.

Player 1 is judged against the average $\bar y$ of the co-player, and player 2 against $\bar x$:

```math
\mathrm{Reg}^{(1)}_T = T\max_i(A\bar y)_i - \sum_tx_t\cdot Ay_t, \qquad \mathrm{Reg}^{(2)}_T = \sum_tx_t\cdot Ay_t - T\min_j(\bar x^\top A)_j .
```

Add them. The realised payoffs cancel:

```math
\max_i(A\bar y)_i - \min_j(\bar x^\top A)_j = \frac{\mathrm{Reg}^{(1)}_T + \mathrm{Reg}^{(2)}_T}{T} .
```

The left side is what the two players could gain together by deviating from the averages. It vanishes only at an equilibrium. So the **average strategies** of two no-regret learners approach the equilibrium at the rate of their regret. This also proves the minimax theorem without fixed points.

**General games.** For every player the average joint play $\bar z = \frac{1}{T}\sum_tx_t\otimes y_t$ satisfies: no fixed action would have earned more than $\mathrm{Reg}_T/T$ in addition. In the limit $\bar z$ is a **coarse correlated equilibrium** (Hart & Mas-Colell 2000 obtain the stronger correlated equilibria with a related rule). This set can be much larger than the set of Nash equilibria.

**Worked example: Shapley's game.** Off the diagonal exactly one player earns 1, and the other would like to move on:

```math
A = \begin{pmatrix} 0 & 1 & 0
\\ 0 & 0 & 1
\\ 1 & 0 & 0 \end{pmatrix}, \qquad
B = \begin{pmatrix} 0 & 0 & 1
\\ 1 & 0 & 0
\\ 0 & 1 & 0 \end{pmatrix} .
```

The only Nash equilibrium is uniform play with payoff $\frac{1}{3}$ each. Two Hedge learners with $\eta = 0.1$ chase each other through the six profitable cells. After $20{,}000$ rounds their average regret is below $0.001$, but the averages of their strategies are far from uniform, and the diagonal, on which nobody earns anything, is almost never visited. They earn $0.57$ and $0.43$ on average, **more than in the Nash equilibrium**. Learners that "fail" to converge can be better off.

## 2.3 Continuous time: perfect regret and eternal cycles (papers 41 and 44)

Replace the sum of payoffs by an integral. The rule "maximise accumulated payoff minus a convex penalty $h$" gives the **regularised learning dynamics**; the entropy penalty gives the replicator equation (Module 01, Chapter 10). Mertikopoulos, Papadimitriou & Piliouras (2018, paper 44) prove three facts about it.

1. **Regret is constant.** Whatever the others do, the average regret is at most $\Omega/t$ with $\Omega = \max h - \min h$. For entropy $\Omega = \ln n$. This is Section 2.1 without its second term: that term is the price of discrete steps.
2. **Recurrence.** In a two-player zero-sum game with an interior equilibrium, almost every orbit returns arbitrarily close to its starting point, infinitely often. The same holds in networks of zero-sum games and after positive affine changes of the payoffs.
3. **No interior equilibrium.** Then play approaches the face of the simplex spanned by the equilibrium of largest support, and cycles there. If the only equilibrium is pure, play converges to it.

So fast regret minimisation does not imply convergence. The averages look perfectly settled while the strategies of the day keep moving. Mertikopoulos & Sandholm (2016, paper 41) show the averages do converge to equilibrium in these games for every penalty.

## 2.4 Discrete rounds: the distance grows (paper 43)

Bailey & Piliouras (2018, paper 43) prove that with multiplicative weights in zero-sum games with an interior equilibrium the strategies move away from the equilibrium and towards the boundary (we had access to the abstract only). Here is a short argument for constant $\eta$.

Let $(p, q)$ be an interior equilibrium of the zero-sum game $A$, and measure the distance by $D_t = D_{\mathrm{KL}}(p\Vert x_t) + D_{\mathrm{KL}}(q\Vert y_t)$.

1. For any learner, $\ln x_{t+1,i} = \ln x_{t,i} + \eta u_i - \ln\sum_kx_{t,k}e^{\eta u_k}$. Therefore

```math
D_{\mathrm{KL}}(p\Vert x_{t+1}) - D_{\mathrm{KL}}(p\Vert x_t) = \ln\sum_kx_{t,k}\thinspace e^{\eta u_k} - \eta\thinspace p\cdot u .
```

2. Jensen's inequality: $\ln\sum_kx_ke^{\eta u_k} \ge \eta\thinspace x\cdot u$, with equality only if $u$ is constant on the actions in use.
3. Add both players, with $u = Ay_t$ and $u' = -A^\top x_t$:

```math
D_{t+1} - D_t \ge \eta\bigl[x_t\cdot Ay_t - y_t\cdot A^\top x_t\bigr] - \eta\bigl[p\cdot Ay_t - q\cdot A^\top x_t\bigr] = 0 - \eta\thinspace[v - v] = 0 .
```

The first bracket vanishes because the game is zero-sum. The second vanishes because an interior equilibrium makes the co-player indifferent: $p\cdot Ay = v$ for all $y$ and $x\cdot Aq = v$ for all $x$. $\square$

**The distance to the equilibrium never decreases**, whatever the learning rate. To second order the growth is $\frac{\eta^2}{2}$ times the sum of the two payoff variances. In Matching Pennies, starting from $(0.6, 0.4)$ and $(0.5, 0.5)$ with $\eta = 0.1$, the distance grows by $0.00020$ in the first round, exactly as this formula says, from $0.02$ to $5.9$ after 3000 rounds. The averages meanwhile come within $0.02$ of equilibrium (Figure 2b).

| | Continuous time | Discrete rounds |
|---|---|---|
| regret per round | at most $\ln n/t$ | at most $\sqrt{\ln n/(2T)}$ |
| average strategies in zero-sum games | converge | converge up to order $\eta$ |
| strategies of the round | return again and again | drift to the boundary |

## 2.5 One population with a large learning rate

A whole population can use Hedge against itself: every player updates with the payoffs of the current population. For two strategies with payoff difference $g(x)$ the log-odds move by $\eta g(x)$:

```math
\ln\frac{x_{t+1}}{1 - x_{t+1}} = \ln\frac{x_t}{1 - x_t} + \eta\thinspace g(x_t) .
```

In a Snowdrift game $g$ falls and crosses zero at $x^\ast$. The derivative of the map at $x^\ast$ is $1 + \eta\thinspace x^\ast(1 - x^\ast)\thinspace g'(x^\ast)$, and stability requires it to be larger than $-1$:

```math
\boxed{\;\eta \lt \frac{2}{x^\ast(1 - x^\ast)\thinspace\lvert g'(x^\ast)\rvert}\;}
```

The replicator equation knows no such limit. For $R = 1$, $S = 0.6$, $T = 2.2$, $P = 0$ we have $x^\ast = \frac{1}{3}$ and $g' = -1.8$, so the limit is $\eta = 5$. Beyond it the population alternates between two states, from about $7$ between four, from $7.8$ between eight, and at $\eta = 8$ the motion is chaotic (Figure 2c).

**A fact that survives chaos.** Sum the equation over $T$ rounds and divide by $T$. The left side is the change of a bounded quantity divided by $T$, so it goes to zero. The mean of $g(x_t)$ is therefore zero, and because $g$ is linear,

```math
\frac{1}{T}\sum_{t=1}^Tx_t \longrightarrow x^\ast .
```

The time average equals the mixed equilibrium even when the population never comes near it. An observer who records only averages cannot tell equilibrium from chaos.

![Hedge: regret, averages, bifurcations, penalties](../figures/fig02_hedge.png)

**Figure 2.** (a) Regret of Hedge with the best learning rate for each horizon. (b) Matching Pennies: possible gain from deviating, for the strategies of the round (dashed) and for average strategies (solid). (c) Shares visited by a population that uses Hedge in a Snowdrift game. (d) Probability of a dominated action under the entropy penalty and under the quadratic penalty.

## 2.6 Other penalties: when do bad actions disappear? (paper 41)

The entropy penalty becomes infinitely steep at the boundary of the simplex, so every action keeps a positive probability forever. The quadratic penalty $\frac{1}{2}\Vert x\Vert^2$ does not. Its choice map is the projection of the scores onto the simplex. For two actions whose scores differ by $d\thinspace t$:

```math
\text{entropy: }\ x_2 = \frac{1}{1 + e^{d t}}, \qquad\qquad \text{quadratic: }\ x_2 = \max\Bigl(0, \frac{1 - d t}{2}\Bigr) .
```

The first decays exponentially and never reaches zero. The second is exactly zero after the time $1/d$ (Figure 2d). Paper 41 proves in general:

- dominated strategies disappear under every penalty, also those that become dominated after others are gone, and whatever the other players do;
- with a penalty that is nowhere steep they disappear in finite time;
- strict Nash equilibria are asymptotically stable, and a state that attracts an orbit must be a Nash equilibrium.

The choice of the penalty is a modelling decision, like the choice of the imitation rule in Module 05. It changes speeds and supports, not the list of possible end points.

## Key takeaways

- Hedge has regret at most $\sqrt{T\ln n/2}$ against any sequence of payoffs.
- No regret makes averages optimal: Nash in zero-sum games, coarse correlated equilibrium in general. It says nothing about the current strategies.
- In zero-sum games continuous learning cycles for ever and discrete learning drifts outwards. The proof needs only Jensen's inequality.
- A population that learns too fast oscillates or becomes chaotic, but its time average stays at the mixed equilibrium.
- Steep penalties never give up an action; flat ones drop it in finite time.

**Code.** `learners.hedge`: `play`, `regret`, `regret_bound`, `self_play`, `duality_gap`, `coarse_gap`, `spread`, `population_map`, `largest_stable_rate`, `attractor`, `project`. **Tests.** `tests/test_learners.py`.
