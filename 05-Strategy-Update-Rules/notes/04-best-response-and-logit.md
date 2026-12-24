# 04 · Best response, fictitious play and logit choice

**Goal.** Study players who think instead of copy: the dynamics is piecewise linear, can be solved exactly, reaches equilibria in finite time, or runs into a triangle that classical game theory did not predict.

## 4.1 Best-response dynamics

When a player gets a revision opportunity, she switches to a best reply to the current population (Gilboa & Matsui 1991):

$$
\dot x = BR(x) - x .
$$

As long as strategy $i$ is the unique best reply, the right side is $e_i - x$ and the solution is a straight line towards corner $i$:

$$
x(t) = (1 - s) \thinspace e_i + s \thinspace x(0), \qquad s = e^{-t} .
$$

The direction changes only where two payoffs tie. Because payoffs are linear in $x$, the time of the next tie can be computed exactly. The function `best_response_path` jumps from tie to tie without any numerical integration.

**Two strategies.** The phase line has the same arrows as the replicator equation, with two differences: absent strategies can appear, and the mixed equilibrium of Chicken is reached in *finite* time. From $x_0 \lt x^\ast$ the population moves as $1 - x = (1 - x_0) e^{-t}$ and arrives after $\ln \frac{1 - x_0}{1 - x^\ast}$.

## 4.2 Rock–Paper–Scissors: a triangle appears

With win $a$ larger than loss $b$ the path spirals to the centre through infinitely many turns, which take a finite total time. From $(0.5, 0.3, 0.2)$ with $a = 2$, $b = 1$ the centre is reached at $t = 0.875$.

With $a \lt b$ the path converges to a closed triangle.

*Derivation of its corners.* On the limit path each side is a move towards the next corner by the same factor $s$. Let $V$ be the corner at which the population turns towards $e_1$, and let the next corner be its cyclic shift.

1. If the next corner is $(r, p, q)$ and $V = (p, q, r)$, the move $(1 - s) e_1 + s V$ gives $r = 1 - s + s p$, $p = s q$, $q = s r$.
2. Hence $p = s^2 r$, $q = s r$ and $r = 1/(1 + s + s^2)$.
3. At the corner $(r, p, q)$ strategy 1, the current best reply, ties with strategy 2, which beats it: $-bp + aq = ar - bq$. Dividing by $r$: $b s^2 - (a+b) s + a = 0$, with the solutions $s = 1$ (the centre) and $s = a/b$.

The corners are therefore the cyclic shifts of

$$
\frac{(b^2, \thinspace a^2, \thinspace ab)}{a^2 + ab + b^2} .
$$

For $a = 1$, $b = 2$ they are the shifts of $(4, 1, 2)/7$. This **Shapley triangle** goes back to Shapley's (1964) example of a game in which learning never settles.

![One game under six update rules](../figures/fig02_same_game.png)

**Figure 3.** Rock–Paper–Scissors with win 1 and loss 2 under six rules, all started near the centre. (a) Imitation runs into the heteroclinic cycle along the boundary. (b) Best responses converge to the Shapley triangle (red). (c–e) Logit, Smith and Brown–von Neumann–Nash dynamics approach limit cycles of different size and shape (red). (f) Aspiration returns to the centre at once.

Figure 3 is the message of this module in one picture. One payoff matrix, six behavioural rules, four qualitatively different long-run outcomes. A prediction from the payoff matrix alone does not exist.

## 4.3 Fictitious play is best response in logarithmic time

Two players meet repeatedly, and each plays a best reply to the empirical frequencies of the past (Brown 1951). In a symmetric setting the frequencies follow

$$
x_{t+1} = x_t + \frac{BR(x_t) - x_t}{t + 1} .
$$

With the new time $\tau = \ln t$ the step size $1/(t+1)$ is $d\tau$, so fictitious play is best-response dynamics in slow motion: every turn takes a constant *factor* of rounds longer than the last. In zero-sum games the frequencies converge to equilibrium; in the game of Figure 3 they follow the Shapley triangle for ever, and the time spent on each side grows geometrically.

**A bridge to Module 04.** The heteroclinic cycle of the replicator equation also spends geometrically growing times near the corners. Its time averages behave like fictitious play and approach the *same* triangle (Gaunersdorfer & Hofbauer 1995). The test `test_time_averages_of_the_heteroclinic_cycle_visit_the_same_triangle` shows this numerically. Two very different rules, one common average.

## 4.4 Logit choice

Real choices contain errors. In the logit dynamic

$$
\dot x_i = \frac{e^{\beta f_i(x)}}{\sum_j e^{\beta f_j(x)}} - x_i
$$

better strategies are chosen more often, and all are chosen sometimes. The rest points are the logit equilibria (quantal response equilibria) of Module 02, Chapter 07. The two limits are uniform randomisation for $\beta \to 0$ and best response for $\beta \to \infty$. Perc et al. (2017, paper 5) recommend this rule as more akin to a rational analysis than imitation and note that it has rarely been applied to public goods games.

**How much noise destroys a convention?** In a coordination game let $h(x)$ be the payoff advantage of strategy 1. Logit equilibria solve $x = 1/(1 + e^{-\beta h(x)})$. The logistic function has slope $\frac{1}{4}$ at its centre, so at a symmetric point $x = \frac{1}{2}$ with $h(\frac{1}{2}) = 0$ the slope of the right side is $\beta h'/4$. Several equilibria exist only if it exceeds 1:

$$
\beta_c = \frac{4}{h'(\frac{1}{2})} .
$$

*Example.* $h(x) = 2x - 1$ gives $\beta_c = 2$. Below it the population is half and half, above it one of two conventions forms, in a pitchfork bifurcation.

If the two conventions are not equally good, the symmetry is broken. For $h(x) = 1.8x - 0.8$ the unstable point is $x^\ast = 0.44$, so strategy 1 has the larger basin. Figure 5(c) in Chapter 06 shows the consequence: coming from high noise, the only branch leads continuously to the convention of strategy 1, and the other convention appears later, disconnected, through a saddle-node bifurcation. **Slowly decreasing noise selects the risk-dominant convention.** Kandori, Mailath & Rob (1993) and Young (1993) obtained the corresponding selection result for finite populations with rare mistakes (Module 06).

**Noise can also stabilise.** At the centre of Rock–Paper–Scissors the payoff matrix has the eigenvalue $(b-a)/2 \pm i \sqrt 3 (a+b)/2$ on the tangent space. The softmax function multiplies it by $\beta/3$, and the term $-x$ subtracts 1. The centre is stable as long as

$$
\frac{\beta (b - a)}{6} \lt 1, \qquad \text{that is} \qquad \beta \lt \beta_c = \frac{6}{b - a} \quad (b \gt a) .
$$

For win 1 and loss 2 the critical value is $\beta_c = 6$: the numerical eigenvalues have the real part $-0.017$ at $\beta = 5.9$ and $+0.017$ at $\beta = 6.1$. Imprecise players coexist peacefully, precise players cycle.

## Key takeaways

- Best-response paths are chains of straight lines; they reach interior equilibria in finite time or converge to a Shapley triangle.
- Fictitious play is best response in logarithmic time and governs the time averages of the replicator equation.
- Logit noise merges conventions below $\beta_c = 4/h'$, selects the risk-dominant one, and stabilises cyclic games below $\beta_c = 6/(b-a)$.

**Code.** `updating.bestreply`, `updating.protocols.logit`. **Tests.** `test_protocols.py` (triangle corners, finite-time convergence, critical noise in both games).
