# 01 · Deriving the replicator equation

**Goal.** Obtain the central equation of evolutionary game theory in four independent ways, solve it formally, and see what it does and does not assume.

Notation: $n$ strategies with shares $x_1, \dots, x_n$ in a large well-mixed population, payoff matrix $A = (a_{ij})$, payoff of strategy $i$

$$
f_i(x) = (Ax)_i = \sum_{j} a_{ij} x_j, \qquad \bar f(x) = \sum_i x_i f_i(x) = x^\top A x .
$$

The replicator equation (Taylor & Jonker 1978; the name is due to Schuster & Sigmund 1983) is

$$
\dot x_i = x_i \left[ f_i(x) - \bar f(x) \right], \qquad i = 1, \dots, n .
$$

In words: *a strategy grows at a rate equal to its advantage over the average*.

## 1.1 Derivation from births

Let $N_i$ be the number of players of type $i$. Every type has the same background birth and death rates, with difference $\beta$, and each unit of payoff adds one unit of reproduction:

$$
\dot N_i = N_i \left( \beta + f_i(x) \right), \qquad x_i = \frac{N_i}{N}, \qquad N = \sum_j N_j .
$$

*Step 1.* The whole population grows at the rate $\dot N = \sum_j N_j(\beta + f_j) = N (\beta + \bar f)$.

*Step 2.* The quotient rule gives

$$
\dot x_i = \frac{\dot N_i}{N} - \frac{N_i}{N} \frac{\dot N}{N} = x_i(\beta + f_i) - x_i (\beta + \bar f) = x_i (f_i - \bar f) .
$$

The background rate $\beta$ cancels. The population may grow, shrink or stay constant; the shares follow the same equation in all cases.

## 1.2 Derivation from discrete generations

In non-overlapping generations of length $h$, the offspring numbers are proportional to $1 + h f_i$:

$$
x_i(t + h) = x_i(t) \frac{1 + h f_i}{1 + h \bar f} .
$$

Subtract $x_i(t)$, divide by $h$ and let $h \to 0$:

$$
\frac{x_i(t+h) - x_i(t)}{h} = x_i \frac{f_i - \bar f}{1 + h \bar f} \longrightarrow x_i (f_i - \bar f) .
$$

For finite $h$ the map and the differential equation can differ. In Rock–Paper–Scissors with equal stakes the map spirals outwards while the differential equation has closed orbits (Module 01, Chapter 08, treats this effect of discrete steps).

## 1.3 Derivation from imitation

Now nobody is born and nobody dies. At rate 1 each player looks at a randomly chosen other player and switches to that player's strategy with probability proportional to the payoff difference, if it is positive. With proportionality constant $s$, the flow from $j$ to $i$ is $s x_j x_i [f_i - f_j]^{+}$, where $[z]^{+} = \max(z, 0)$. The net change of $i$ is

$$
\dot x_i = s x_i \sum_j x_j \left( [f_i - f_j]^{+} - [f_j - f_i]^{+} \right) = s x_i \sum_j x_j (f_i - f_j) = s x_i (f_i - \bar f),
$$

because $[z]^{+} - [-z]^{+} = z$. This is the replicator equation at speed $s$. Schlag (1998) showed that, among rules based on imitation of one sampled individual, copying with a probability proportional to the payoff gain has the best worst-case performance, so this rule is not an arbitrary choice.

The derivation matters for the social sciences: the replicator equation describes **cultural** evolution without any reproduction. Module 05 replaces the linear copying probability by other rules and shows how the equation changes.

## 1.4 Derivation from learning

Let a single player keep a score $y_i$ for every strategy, add the payoff that strategy $i$ would earn, and choose with probabilities proportional to $e^{y_i}$:

$$
\dot y_i = f_i(x), \qquad x_i = \frac{e^{y_i}}{\sum_j e^{y_j}} .
$$

Then $\ln x_i - \ln x_j = y_i - y_j$, so

$$
\frac{d}{dt} \ln \frac{x_i}{x_j} = f_i - f_j .
$$

Multiply by $x_j$ and sum over $j$: the left side is $\dot x_i / x_i - \sum_j \dot x_j = \dot x_i/x_i$ and the right side is $f_i - \bar f$. This is again the replicator equation, now for the **mind of one learner**. Mertikopoulos & Sandholm (2016, paper 41) develop this view for a whole family of learning rules; Module 10 returns to it.

| Story | What changes | Speed |
|---|---|---|
| Births | numbers of individuals | 1 |
| Generations of length $h$ | shares per generation, $h \to 0$ | 1 |
| Imitation | strategies of living players | $s$ |
| Learning by scores | choice probabilities of one player | 1 |

## 1.5 A worked example of one step

Take $x = (0.2, 0.3, 0.5)$ and payoffs $f = (3, 2, 1)$.

*Births.* $\bar f = 0.6 + 0.6 + 0.5 = 1.7$, so $\dot x = (0.2 \cdot 1.3, \thinspace 0.3 \cdot 0.3, \thinspace 0.5 \cdot (-0.7)) = (0.26, 0.09, -0.35)$. The sum is 0, as it must be.

*Imitation with* $s = 1$. The flows are $3 \to 1$: $0.5 \cdot 0.2 \cdot 2 = 0.20$; $2 \to 1$: $0.3 \cdot 0.2 \cdot 1 = 0.06$; $3 \to 2$: $0.5 \cdot 0.3 \cdot 1 = 0.15$. Hence strategy 1 gains $0.26$, strategy 2 gains $0.15 - 0.06 = 0.09$ and strategy 3 loses $0.35$. The two calculations agree.

## 1.6 The log-ratio rule and the formal solution

The identity

$$
\frac{d}{dt} \ln \frac{x_i}{x_j} = f_i(x) - f_j(x)
$$

is the most useful single formula of this module. It follows directly from $\dot x_i / x_i = f_i - \bar f$. Integrating it from 0 to $t$ gives a formal solution. With the cumulative payoffs $F_i(t) = \int_0^t f_i(x(s)) \thinspace ds$,

$$
x_i(t) = \frac{x_i(0) \thinspace e^{F_i(t)}}{\sum_j x_j(0) \thinspace e^{F_j(t)}} .
$$

Three facts can be read off at once.

1. **Nothing is created.** If $x_i(0) = 0$ then $x_i(t) = 0$ for ever. The replicator equation contains selection but no innovation.
2. **Nothing dies out in finite time.** If $x_i(0) \gt 0$ then $x_i(t) \gt 0$ for all $t$. Extinction is a statement about $t \to \infty$.
3. **The simplex is invariant.** Shares stay between 0 and 1 and add up to 1, and so does every face of the simplex, that is, every set of states in which some strategies are absent.

The code integrates the logarithms of the shares (`replicator.core.trajectory`) because of this formula: near the boundary $\ln x_i$ is large but harmless, while $x_i$ itself would be lost in rounding errors.

## 1.7 Does selection increase the mean payoff?

Not in general. In the Prisoner's Dilemma cooperators vanish and the mean payoff falls from $R$ to $P$. It does increase in one special class, games of **common interest**, where both players always receive the same payoff, $a_{ij} = a_{ji}$. Then

$$
\frac{d \bar f}{dt} = 2 \sum_i \dot x_i f_i = 2 \sum_i x_i (f_i - \bar f) f_i = 2 \thinspace \mathrm{Var}(f) \ge 0 .
$$

The mean payoff grows at twice the variance of payoffs in the population. This is the form that Fisher's fundamental theorem of natural selection takes here, and it explains why population genetics, whose fitness matrices are symmetric, could speak of selection climbing a hill, while evolutionary game theory in general cannot.

## 1.8 What the equation assumes

| Assumption | Relaxed in |
|---|---|
| infinitely many players, no chance | Module 06 |
| everybody meets everybody | Module 08 |
| linear imitation of others, no own ideas | Module 05 |
| payoffs from pairs of players | Module 09 |
| no mutation or exploration | Module 10 |
| payoffs respond without delay | Chapter 07 of this module |

Traulsen & Glynatsi (2023, paper 7) review how the field moved from this single equation to stochastic and structured models, and which assumptions still hide in most papers.

## Key takeaways

- $\dot x_i = x_i(f_i - \bar f)$ follows from births, from discrete generations in the limit of short steps, from proportional imitation and from learning by cumulative scores.
- The logarithm of a ratio of shares changes at the rate of the payoff difference; the shares are a softmax of cumulative payoffs.
- Selection neither invents strategies nor removes them in finite time, and it raises the mean payoff only in special games.

**Code.** `replicator.core.replicator_field`, `trajectory`. **Tests.** `test_replicator_core.py` (log-ratio rule, invariance), `test_replicator_special.py` (variance formula).
