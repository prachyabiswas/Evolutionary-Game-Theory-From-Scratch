# 01 · Mutation and Exploration

**Goal.** Add mistakes, mutation and exploration to the replicator equation, and find out what they do to inferior strategies, to coordination, to cycles and to systems with delay.

## 1.1 Two ways to change strategy without a reason

Selection alone never brings back a strategy that is gone. Real populations and learning programs keep trying other things. The **replicator–mutator equation** contains two sources of variation (Mittal, Mukhopadhyay & Chakraborty 2020, paper 50):

```math
\dot x_i = \underbrace{\sum_j x_jf_j(x)\thinspace Q_{ji}}_{\text{births, some with errors}} - x_i\bar f(x) - \underbrace{\mu\thinspace(n x_i - 1)}_{\text{random switching}} .
```

- **Errors at birth.** A child of a $j$-player becomes an $i$-player with probability $Q_{ji}$. Every row of $Q$ sums to 1. For the simplest case, a copy is correct with probability $q$ and all other strategies are equally likely.
- **Random switching.** Every adult changes at rate $n\mu$ to a strategy drawn uniformly at random. Strategy $i$ gains $\mu$ and loses $n\mu x_i$, which is the last term.

With $q = 1$ and $\mu = 0$ the replicator equation is back. The equation with errors at birth is old: Hadeler (1981) analysed it for selection between genotypes, and Page & Nowak (2002) show that the replicator, the replicator–mutator and the Price equation are different views of one framework. For a learning agent, switching is **exploration**: with a small probability it ignores what it has learned and tries something at random.

## 1.2 How common is an inferior strategy?

Take a strict equilibrium in which everybody plays $r$, and a rare strategy $j$ that earns $a_{jr} \lt a_{rr}$ there. Selection removes $j$ at the rate $a_{rr} - a_{jr}$. New $j$-players appear at the rate $Q_{rj}a_{rr} + \mu$. In equilibrium inflow and outflow balance:

```math
\boxed{\;x_j \approx \frac{Q_{rj}\thinspace a_{rr} + \mu}{a_{rr} - a_{jr}}\;}
```

**An inferior strategy sits at inflow divided by disadvantage.** The formula is the first order in the mutation rate.

**Worked example: cooperators in a donation game.** Defection pays $c$ more than cooperation, whatever the others do. With switching only,

```math
\dot x = -c\thinspace x(1 - x) + \mu(1 - 2x) = 0 .
```

1. Multiply out: $c x^2 - (c + 2\mu)x + \mu = 0$.
2. Solve: $x = \dfrac{c + 2\mu - \sqrt{c^2 + 4\mu^2}}{2c}$.
3. Expand for small $\mu$: $x = \mu/c - (\mu/c)^2 + \dots$

For $c = 1$ and $\mu = 0.01$ the exact share is $0.0099$ and the simple rule gives $0.01$. When $\mu$ is much larger than $c$, the share approaches $\frac{1}{2}$: random switching drowns selection (Figure 1a).

**Warning: errors at birth depend on the zero of the payoff scale.** Adding a constant to all payoffs changes nothing in the replicator equation. With errors at birth it does, because more births mean more errors. In the donation game with $b = 3$, $c = 1$ and $q = 0.99$ the share of cooperators is 1.0%, 4.9% or 16.6% when a baseline payoff of 1, 5 or 20 is added. A paper that uses this version has to state its baseline. Switching at rate $\mu$ does not have this problem.

**Exploration in learning rules works differently.** An agent that chooses by softmax with temperature $\tau$ keeps an inferior action at $e^{-\text{gap}/\tau}$, relative to the best one. Uniform exploration keeps it at a level proportional to $1/\text{gap}$. The first punishes bad actions exponentially, the second only in proportion. Chapter 03 returns to this difference.

## 1.3 Too many errors remove equilibria (paper 50)

Mittal and co-authors work with the Stag Hunt with payoffs $R = 3$, $S = 0$, $T = 2$, $P = 1$. For this game the equation for the share $x$ of cooperators factorises:

```math
\dot x = (2x - 1)\Bigl[-x^2 + (2q - 1)x - (1 - q + \mu)\Bigr].
```

(Multiply out to check.) One rest point is always $x = \frac{1}{2}$. The bracket gives the two others,

```math
x_\pm = \tfrac12\Bigl[2q - 1 \pm \sqrt{4q^2 - 4\mu - 3}\Bigr],
```

which exist only if $q \ge q_1 = \frac{1}{2}\sqrt{3 + 4\mu}$. Three regimes follow (Figure 1b, with $\mu = 0$):

| Copying accuracy | Rest points | Meaning |
|---|---|---|
| $q \gt q_2 = (7 + 4\mu)/8$ | $x_-$ and $x_+$ stable, $\frac{1}{2}$ unstable | bistable, as without errors |
| $q_1 \lt q \lt q_2$ | $x_-$ and $\frac{1}{2}$ stable, $x_+$ in between unstable | still bistable, but the better state is now a half-and-half mixture |
| $q \lt q_1$ | only $\frac{1}{2}$ | history no longer matters |

At $q_2$ the rest points $x_+$ and $\frac{1}{2}$ meet and exchange stability. That is a transcritical bifurcation (Module 01, Chapter 02). At $q_1$ the pair $x_\pm$ merges and disappears. With switching alone ($q = 1$) the bracket is $x(1 - x) - \mu$, so the two stable states approach each other and disappear at $\mu = \frac{1}{4}$.

**Lesson for models.** A little exploration keeps the picture of the replicator equation and rounds off its corners. Beyond a threshold the picture itself changes. A simulation with a "small" exploration rate should therefore be repeated with half and with twice the rate.

## 1.4 A quantity that keeps growing

For some games one can prove that mutation never creates cycles.

**Partnership games.** Let $A$ be symmetric, so that both players always earn the same, and let mutation be random switching. Define

```math
V(x) = \tfrac12\thinspace x^\top Ax + \mu\sum_i\ln x_i , \qquad g_i = \frac{\partial V}{\partial x_i} = (Ax)_i + \frac{\mu}{x_i} .
```

1. The mean of $g$ is $\bar g = \sum_k x_kg_k = x^\top Ax + n\mu$.
2. The equation of motion becomes $\dot x_i = x_i(g_i - \bar g)$: multiply out and compare with Section 1.1.
3. Therefore $\dot V = \sum_i g_i\dot x_i = \sum_i x_ig_i(g_i - \bar g) = \sum_i x_i(g_i - \bar g)^2 \ge 0$.

$V$ grows until all $g_i$ are equal. Every solution climbs a hill, and there is no room for oscillations. The logarithm keeps the hilltop away from the boundary. The replicator equation has the same structure with $\mu = 0$ (Module 04, Chapter 02).

**Zero-sum cycles.** In Rock-Paper-Scissors with equal wins and losses, $L = \sum_i\ln x_i$ is constant without mutation, and the orbits are closed. With switching,

```math
\dot L = \mu\Bigl(\sum_i\frac{1}{x_i} - n^2\Bigr) \ge 0 ,
```

because the harmonic mean of the shares is at most their arithmetic mean $1/n$. Equality holds only at the centre. The slightest exploration turns all closed orbits into spirals that end in the uniform mixture.

## 1.5 When cycles survive

Now let a loss cost more than a win brings: win $w$, loss $\ell \gt w$. Without mutation the population spirals outwards and visits the corners for ever longer times (Module 04, Chapter 05). How much switching is needed to hold it at the centre?

1. At the uniform state the replicator equation has the complex eigenvalues $\frac{1}{3}\lambda$, where $\lambda = w\omega + (-\ell)\omega^2$ or its conjugate, with $\omega = e^{2\pi i/3}$. The real part is $\frac{1}{3}\cdot\frac{\ell - w}{2} = \frac{\ell - w}{6}$.
2. The switching term $-\mu(3x_i - 1)$ adds $-3\mu$ to each eigenvalue.
3. The real part vanishes at

```math
\boxed{\;\mu_c = \frac{\ell - w}{18}\;}
```

Above $\mu_c$ all strategies coexist at $\frac{1}{3}$. Below, a **limit cycle** surrounds the centre: mutation keeps the orbit away from the corners, selection keeps it away from the centre. For $w = 1$, $\ell = 1.9$ the threshold is $0.05$. In simulations the share of Rock swings between $0.146$ and $0.567$ at $\mu = 0.04$ and between $0.016$ and $0.867$ at $\mu = 0.01$ (Figure 1c). Mobilia (2010) analysed this bifurcation and showed that in finite populations random fluctuations keep the oscillation going even where the deterministic model comes to rest (as stated in the abstract). Module 04, Section 5.5, found the same kind of cycle in a model with empty sites (paper 3).

![Mutation: rare strategies, lost equilibria, limit cycles, delay](../figures/fig01_mutation.png)

**Figure 1.** (a) Share of a dominated strategy with random switching (solid) and the rule inflow over disadvantage (dotted). (b) Rest points of the Stag Hunt of paper 50 against the copying accuracy. (c) Range of the oscillation in Rock-Paper-Scissors and the threshold of Section 1.5. (d) A Stag Hunt in which defectors react to old information: without errors defection wins, with 15% errors the population oscillates, with 30% it comes to rest.

## 1.6 Delay and mutation together (papers 49 and 50)

Module 04, Chapter 07, showed that old information can turn a stable mixed equilibrium into an oscillation. Wesson & Rand (2015, paper 49; only the abstract was available to us) study such Hopf bifurcations in delayed replicator dynamics. Paper 50 adds mutation. Let the payoffs of cooperators and defectors be computed from shares that are $\tau$ time units old, for one of the two or for both. Near a rest point the deviation obeys

```math
\dot\xi(t) = \beta\thinspace\xi(t) - \alpha\thinspace\xi(t - \tau), \qquad \lambda + \alpha e^{-\lambda\tau} = \beta .
```

Here $\beta$ collects everything that reacts at once and $\alpha$ everything that reacts late. Put $\lambda = i\omega$ and separate real and imaginary parts: $\alpha\cos\omega\tau = \beta$ and $\alpha\sin\omega\tau = \omega$. Squaring and adding gives $\omega^2 = \alpha^2 - \beta^2$, hence

```math
\boxed{\;\tau_H = \frac{\arccos(\beta/\alpha)}{\sqrt{\alpha^2 - \beta^2}}\;} \qquad\text{if}\qquad \alpha \gt \max(0, \beta)\ \text{ and }\ \alpha + \beta \gt 0 .
```

The two conditions are the recipe of paper 50. If they fail, no delay starts an oscillation.

**Worked example 1: mutation delays the onset.** In the Snowdrift game with $R = 2$, $S = 1$, $T = 3$, $P = 0$ and delay in both payoffs, the mixed state $\frac{1}{2}$ has $\alpha = \frac{1}{2}$, $\beta = 0$ without mutation, so $\tau_H = \pi$. With $q = 0.95$ and $\mu = 0.05$ we get $\alpha = 0.45$, $\beta = -0.25$ and $\tau_H = 5.77$. Mutation adds damping that does not suffer from the delay.

**Worked example 2: delay needs mutation.** In the Stag Hunt of Section 1.3 let only the defectors use old information. At $x = \frac{1}{2}$ with $\mu = 0$,

```math
\alpha = \frac{2q - 1}{4}, \qquad \beta = 4.5\thinspace q - 3.75 .
```

- Without errors, $\alpha = 0.25 \lt \beta = 0.75$. The first condition fails: whatever the delay, there is no oscillation.
- The first condition holds for $q \lt 0.875$, the second for $q \gt 0.8$. Between these values a long delay makes the population oscillate.
- For $q = 0.85$: $\alpha = 0.175$, $\beta = 0.075$, $\tau_H = 7.13$. In simulations the oscillation dies out for $\tau = 6$. For $\tau = 8$ the share of cooperators swings between $0.33$ and $0.62$ with mean $0.46$ (Figure 1d).

This is the qualitative message of paper 50: mutation alone never produces oscillations with two strategies, because the state moves on a line. Delay alone does not always do so either. Together they can, and then cooperators survive in games in which defection would otherwise take over. We derived the numbers above from the equations; the authors study all four classes of games and also delays in the births themselves.

## 1.7 Three kinds of exploration

| Source | Term in the equation | Level of a bad strategy | Appears in |
|---|---|---|---|
| random switching, uniform exploration | $-\mu(nx_i - 1)$ | proportional to $1/\text{gap}$ | EXP3 and $\varepsilon$-greedy agents (Chapter 03) |
| errors at birth, imperfect copying | $\sum_j x_jf_jQ_{ji} - x_i\bar f$ | proportional to $\text{payoff}/\text{gap}$ | biology, language learning |
| softmax choice, entropy bonus | $-\tau x_i\bigl(\ln x_i - \sum_kx_k\ln x_k\bigr)$ | $e^{-\text{gap}/\tau}$ | Q-learning (Chapter 03) |

In a finite population mutation has one more role: without it the process ends in a uniform state, with it there is a stationary distribution (Module 06, Chapters 05 and 06).

## Key takeaways

- An inferior strategy stays at inflow divided by disadvantage.
- With errors at birth the baseline of the payoffs matters; with random switching it does not.
- Small mutation rounds off the replicator picture, larger mutation removes equilibria: in the Stag Hunt at $q_1$ and $q_2$, in Rock-Paper-Scissors at $\mu_c = (\ell - w)/18$.
- In partnership games mutation cannot create cycles, since a potential grows along every solution.
- Delay and mutation together can produce oscillations that neither produces alone.

**Code.** `learners.mutation`: `velocity`, `trajectory`, `two_strategy_rest_points`, `rare_level`, `potential`, `cyclic_threshold`, `delay_coefficients`, `hopf_delay`, `delayed_trajectory`. **Tests.** `tests/test_learners.py`.
