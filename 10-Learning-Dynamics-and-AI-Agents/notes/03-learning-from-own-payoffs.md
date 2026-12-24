# 03 · Learning from One's Own Payoffs

**Goal.** Take away the information about actions not chosen. Derive the mean dynamics of the standard learning rules, and see where a single noisy learner departs from them.

## 3.1 Cross learning and the price of a fast learner

A learner with mixed strategy $p$ chooses an action, receives a reward $r$ between 0 and 1, and moves its strategy towards that action by the fraction $\alpha r$ (Cross 1973). In expectation this is the replicator equation with time step $\alpha$ (Börgers & Sarin 1997; Module 01, Section 10.3; Bloembergen et al. 2015, paper 40). Over any fixed stretch of time and for small $\alpha$ the learner follows that equation closely. In the long run it does not.

**The learner locks in.** Every reward pushes the strategy towards the action just used, also when it is the worse one. Sooner or later one action has probability 1 and the learning is over. Which one?

Let the two actions succeed with probability $r_1 \gt r_2$, and let $x$ be the probability of action 1. In one step:

1. Mean change: $\alpha\thinspace x(1 - x)(r_1 - r_2)$.
2. Mean square: $\alpha^2\bigl[xr_1(1 - x)^2 + (1 - x)r_2x^2\bigr] = \alpha^2x(1 - x)\bigl[(1 - x)r_1 + xr_2\bigr]$.
3. The probability $\varphi(x)$ of ending at $x = 1$ satisfies the backward equation $m\varphi' + \frac{v}{2}\varphi'' = 0$ with these two moments $m$ and $v$ (Module 06, Chapter 07). So

```math
-\frac{\varphi''}{\varphi'} = \frac{2m}{v} = \frac{2(r_1 - r_2)}{\alpha\thinspace[r_1 - (r_1 - r_2)x]} .
```

4. Integrate once: $\varphi'(x)$ is proportional to $[r_1 - (r_1 - r_2)x]^{2/\alpha}$. Integrate again with $\varphi(0) = 0$ and $\varphi(1) = 1$:

```math
\boxed{\;\varphi(x_0) = \frac{1 - (\rho/r_1)^k}{1 - (r_2/r_1)^k}, \qquad \rho = (1 - x_0)r_1 + x_0r_2, \quad k = \frac{2}{\alpha} + 1\;}
```

This is our derivation, and simulations confirm it (Figure 3a). The formula looks like a fixation probability in the Moran process, with $k$ in the place of the population size. **The inverse learning rate is the learner's population size.** A learner with $\alpha = 0.1$ carries about as much memory as a population of 20 individuals.

**Worked example.** For $r_1 = 0.6$, $r_2 = 0.4$ and $x_0 = \frac{1}{2}$:

| Learning rate $\alpha$ | $k$ | Ends at the better action |
|---|---|---|
| 0.05 | 41 | 99.9% |
| 0.1 | 21 | 97.8% |
| 0.3 | 7.7 | 78.8% |
| 0.5 | 5 | 68.9% |

## 3.2 Q-learning

A stateless **Q-learner** keeps an estimate $Q_i$ of the value of each action. After action $i$ with reward $r$ it updates $Q_i \leftarrow Q_i + \alpha(r - Q_i)$ (Watkins & Dayan 1992). It chooses by softmax with **temperature** $\tau$: $x_i \propto e^{Q_i/\tau}$.

**Mean dynamics.** Suppose each $Q_i$ were updated at the same speed, $\dot Q_i = \alpha\thinspace(f_i - Q_i)$ with $f_i$ the current mean payoff of action $i$.

1. Differentiate the softmax: $\dot x_i = \dfrac{x_i}{\tau}\Bigl(\dot Q_i - \sum_kx_k\dot Q_k\Bigr)$.
2. Insert $\dot Q_i$: $\dot x_i = \dfrac{\alpha x_i}{\tau}\Bigl[(f_i - \bar f) - \bigl(Q_i - \sum_kx_kQ_k\bigr)\Bigr]$.
3. Since $Q_i = \tau\ln x_i + \text{const}$, the second bracket is $\tau\bigl(\ln x_i - \sum_kx_k\ln x_k\bigr)$. Hence

```math
\dot x_i = \frac{\alpha}{\tau}\thinspace x_i(f_i - \bar f) - \alpha\thinspace x_i\Bigl(\ln x_i - \sum_kx_k\ln x_k\Bigr) .
```

Selection plus an entropy term that acts like mutation (Tuyls, Verbeeck & Lenaerts 2003; paper 40). In the standard algorithm step 0 is wrong: the estimate of a frequently used action is updated more often. **Frequency-adjusted Q-learning** divides the learning rate by the probability of the action and follows the equation (paper 40). Figure 3b shows two such learners in Matching Pennies. They spiral into the equilibrium and then fluctuate around it.

For two actions with payoff difference $d(x)$ the equation reduces to

```math
\dot x = \alpha\thinspace x(1 - x)\Bigl[\frac{d(x)}{\tau} - \ln\frac{x}{1 - x}\Bigr],
```

and the rest points solve $\ln\frac{x}{1 - x} = d(x)/\tau$: logit equilibria (Module 05, Chapter 04).

## 3.3 Temperature selects equilibria

A cold learner finds every strict equilibrium. A hot one plays at random. In between, equilibria disappear one after the other.

**Worked example 1: Battle of the Sexes.** Paper 40 reports that three rest points merge into one at $\tau \approx 0.729$ in the game with payoffs $(2,1)$ and $(1,2)$ for the two agreements and $0$ otherwise. We can check this by hand.

1. If player 2 chooses the first action with probability $y$, player 1's advantage of it is $2y - (1 - y) = 3y - 1$. For player 2 it is $x - 2(1 - x) = 3x - 2$.
2. Rest points solve $\ln\frac{x}{1-x} = (3y - 1)/\tau$ and $\ln\frac{y}{1-y} = (3x - 2)/\tau$. One solution is symmetric, $y = 1 - x$, with $\ln\frac{x}{1-x} = (2 - 3x)/\tau$.
3. It loses stability when the product of the two slopes is 1: $\bigl[3x(1 - x)/\tau\bigr]^2 = 1$, so $\tau = 3x(1 - x)$.
4. Insert: $\ln\frac{x}{1-x} = \frac{2 - 3x}{3x(1-x)}$ has the solution $x = 0.5841$, and $\tau = 0.7288$. This agrees with the published value.

**Worked example 2: unequal agreements.** In the coordination game with payoffs 2 and 1 for the two agreements, one population of Q-learners has three rest points at low temperature. The state in which all choose the worse agreement disappears at $\tau = 0.321$ (Figure 3c). Above it every learner ends near the better one. **Noise that is large enough helps coordination, noise that is too large destroys it**: at $\tau = 1$ only 80% choose the better action. Slow cooling, from hot to cold, exploits this. The learners follow the surviving branch into the better equilibrium.

## 3.4 EXP3: Hedge without seeing everything

Hedge needs the payoffs of all actions. **EXP3** (Auer, Cesa-Bianchi, Freund & Schapire 2002) works with the payoff of the chosen action only. It mixes Hedge with a little uniform exploration and corrects for what it does not see:

```math
p_i = (1 - \gamma)\frac{w_i}{\sum_jw_j} + \frac{\gamma}{n}, \qquad \hat u_i = \frac{u_i}{p_i}\ \text{ if } i \text{ was chosen, else } 0, \qquad w_i \leftarrow w_i\thinspace e^{\gamma\hat u_i/n} .
```

**Why divide by $p_i$?** Because then the estimate is right on average: action $i$ is seen with probability $p_i$, so $E[\hat u_i] = p_i\cdot\frac{u_i}{p_i} + (1 - p_i)\cdot 0 = u_i$.

**Mean dynamics.** For small $\gamma$ the normalised weights $s_i = w_i/\sum_jw_j$ obey on average

```math
E[\Delta s_i] \approx \frac{\gamma}{n}\thinspace s_i(u_i - \bar u), \qquad p_i = (1 - \gamma)s_i + \frac{\gamma}{n} .
```

This is the replicator equation with time step $\gamma/n$, seen through uniform exploration, a replicator–mutator system in disguise (Figure 3d). The factor $1/n$ is the price of partial information. It also appears in the guarantee. With the best $\gamma$ the expected regret is at most $2\sqrt{e - 1}\sqrt{Tn\ln n}$, against $\sqrt{T\ln n/2}$ for Hedge. The ratio grows like $\sqrt n$: who sees only one of $n$ payoffs needs about $n$ times as many rounds.

## 3.5 Forgiving learners (paper 40)

In the Stag Hunt a beginner who tries to cooperate is punished, because the others are beginners too. A **lenient** learner collects $\kappa$ rewards for an action and learns from the best of them only. Let $y$ be the share of cooperators.

- Cooperation earns $S$ only if all $\kappa$ partners defect, so its lenient value is $R - (R - S)(1 - y)^\kappa$.
- Defection, with $T \ge P$, has the value $T - (T - P)(1 - y)^\kappa$.

Set them equal: $(1 - y)^\kappa\bigl[(R - T) + (P - S)\bigr] = R - T$. Therefore

```math
\boxed{\;y_\kappa^\ast = 1 - \Bigl[\frac{R - T}{(R - T) + (P - S)}\Bigr]^{1/\kappa}\;}
```

For $\kappa = 1$ this is the ordinary threshold $\frac{P - S}{(R - T) + (P - S)}$. In the game $R = 4$, $S = 0$, $T = 3$, $P = 1$ it falls from $0.5$ to $0.29$ for $\kappa = 2$, to $0.13$ for $\kappa = 5$ and to $0.03$ for $\kappa = 25$ (Figure 3e). In the Prisoner's Dilemma leniency does not help: with $T \gt R$ the best reward of defection is still the larger one.

![Rules that learn from own payoffs](../figures/fig03_own_payoffs.png)

**Figure 3.** (a) Probability that Cross learning ends at the better of two actions; lines: formula, circles: 4000 simulated learners each. (b) Two frequency-adjusted Q-learners in Matching Pennies and the mean dynamic. (c) Logit equilibria of two coordination games; small dots are unstable. (d) EXP3 with $\gamma = 0.05$ on three actions, its mean dynamic, and Hedge with the same rate. (e) Cooperation threshold of lenient learners in Stag Hunt games. (f) Three gradient learners in Matching Pennies.

## 3.6 Climbing the gradient (paper 40)

Agents with many parameters usually follow the gradient of their expected payoff. In a $2\times2$ game player 1 has the single parameter $x$, and the gradient is $d(y)$, the payoff difference of the two actions against $y$. Three rules are compared in paper 40:

| Rule | Learning rate | Matching Pennies |
|---|---|---|
| IGA (gradient ascent) | constant | closed orbits, averages converge |
| WoLF ("win or learn fast", Bowling & Veloso 2002) | small when winning, large when losing | converges |
| WPL (weighted policy learner) | $x$ if $d \lt 0$, $1 - x$ if $d \gt 0$ | converges |

"Winning" means earning more than the equilibrium strategy would earn against the same co-player.

**Why does WoLF converge?** Write $u = x - \frac{1}{2}$, $v = y - \frac{1}{2}$. In Matching Pennies $\dot u = 4\alpha_1v$ and $\dot v = -4\alpha_2u$. Player 1 wins while $uv \gt 0$, player 2 while $uv \lt 0$.

1. Quadrant $uv \gt 0$: $\alpha_1 = \alpha_{\min}$, $\alpha_2 = \alpha_{\max}$. The orbit is a piece of the ellipse $\alpha_{\max}u^2 + \alpha_{\min}v^2 = \text{const}$. It starts at $(0, v_0)$ and ends at $(u_1, 0)$ with $u_1 = v_0\sqrt{\alpha_{\min}/\alpha_{\max}}$.
2. Next quadrant: the roles change, and the ellipse is turned by 90 degrees. Again the distance shrinks by the factor $\sqrt{\alpha_{\min}/\alpha_{\max}}$.
3. A full turn multiplies the distance by $(\alpha_{\min}/\alpha_{\max})^2$.

With $\alpha_{\min} = \frac{1}{2}\alpha_{\max}$ every turn brings the players four times closer to equilibrium (Figure 3f). A difference between two learning rates is enough to turn a centre into a stable focus. Module 01, Chapter 03, warned that centres are fragile; here the fragility is useful.

## 3.7 A map of the rules

| Rule | Mean dynamics | Dominated actions | Zero-sum games |
|---|---|---|---|
| Cross learning | replicator | vanish, but a noisy learner can lock in to them | cycles in the mean, then lock-in |
| Q-learning, softmax | replicator + entropy | stay at $e^{-\text{gap}/\tau}$ | spirals into the logit equilibrium |
| EXP3 | replicator, slowed by $n$, + uniform exploration | stay at $\gamma/n$ | averages converge |
| lenient Q-learning | as Q-learning, with the best of $\kappa$ payoffs | as Q-learning | no advantage expected |
| gradient ascent | projected gradient | vanish in finite time | cycles |
| WoLF, WPL | gradient with variable rate | vanish | converge |

None of these rules imitates others. All the same, their mean dynamics are the ones that Modules 04 and 05 derived for populations. This is the reason why evolutionary game theory has become a tool for multi-agent learning.

## Key takeaways

- Learning rules that see only their own payoffs still follow replicator-type equations on average.
- A single learner is a small population: Cross learning with rate $\alpha$ fixes the wrong action with the probability of a Moran-like process of size $2/\alpha + 1$.
- Softmax exploration acts as mutation and can remove inferior equilibria; the published critical temperature of the Battle of the Sexes follows from two lines of algebra.
- Seeing one payoff instead of $n$ costs a factor $\sqrt n$ in regret.
- Leniency and unequal learning rates are small changes with large effects: a bigger basin for cooperation, convergence instead of cycles.

**Code.** `learners.bandits`: `cross_lock_in`, `cross_runs`, `q_learning`, `logit_equilibria`, `exp3`, `exp3_mean_path`, `exp3_bound`, `lenient_payoffs`, `lenient_threshold`, `gradient_path`; `foundations.learning.faq_rhs`. **Tests.** `tests/test_learners.py`.
