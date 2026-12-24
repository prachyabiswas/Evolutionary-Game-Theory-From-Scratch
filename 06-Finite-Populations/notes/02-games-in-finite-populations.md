# 02 · Games in finite populations: one third and one half

**Goal.** Let fitness depend on a game, find out when a mutant strategy beats chance, and define evolutionary stability for populations of size $N$.

## 2.1 Payoffs without self-interaction

A game is given by the matrix with rows $(a, b)$ for $A$ and $(c, d)$ for $B$. With $i$ players of type $A$ nobody plays against herself, so

$$
\pi_A(i) = \frac{a(i-1) + b(N-i)}{N-1}, \qquad \pi_B(i) = \frac{c\thinspace i + d(N - i - 1)}{N-1} .
$$

The payoff advantage $\Delta_i = \pi_A(i) - \pi_B(i)$ is linear in $i$. Fitness is an increasing function of payoff; we use $f = e^{\beta \pi}$ with the intensity of selection $\beta$. Then

$$
\gamma_i = \frac{f_B}{f_A} = e^{-\beta \Delta_i} .
$$

Nowak et al. (2004) used the linear form $f = 1 - w + w \pi$. Both agree for weak selection.

## 2.2 Weak selection

For small $\beta$ replace $\gamma_j$ by $1 - \beta \Delta_j$. Then $\prod_{j \le k} \gamma_j \approx 1 - \beta \sum_{j \le k} \Delta_j$, and the fixation formula becomes

$$
\rho_A \approx \frac{1}{N - \beta \sum_{k=1}^{N-1} \sum_{j=1}^{k} \Delta_j} \approx \frac{1}{N} + \frac{\beta}{N^2} \sum_{j=1}^{N-1} (N - j) \thinspace \Delta_j .
$$

The factor $N - j$ counts in how many of the partial sums $\Delta_j$ appears. States with few $A$ players appear in most of them: *a mutant must pass through the early states to get anywhere, so payoffs in these states count most.*

**Result.** $A$ is favoured over neutral drift, $\rho_A \gt 1/N$, if and only if

$$
\sum_{j=1}^{N-1} (N-j) \thinspace \Delta_j \gt 0 .
$$

## 2.3 The one-third law

For large $N$ the sum becomes an integral over $x = j/N$ with the weight $1 - x$:

$$
\int_0^1 (1 - x) \thinspace h(x) \thinspace dx \gt 0, \qquad h(x) = (a - c) x + (b - d)(1-x) .
$$

Since $\int_0^1 (1-x) x \thinspace dx = \frac{1}{6}$ and $\int_0^1 (1-x)^2 dx = \frac{1}{3}$, the condition is

$$
\frac{a - c}{6} + \frac{b-d}{3} \gt 0 \qquad \Longleftrightarrow \qquad a + 2b \gt c + 2d .
$$

In a coordination game ($a \gt c$, $d \gt b$) the unstable equilibrium is $x^\ast = \frac{d - b}{a - b - c + d}$, and the condition reads

$$
x^\ast \lt \frac{1}{3} .
$$

This is the **one-third law** (Nowak et al. 2004): selection favours a single $A$ mutant if $A$ already has the higher payoff when one third of the population plays $A$. The linear function $h$ averaged with the weight $1 - x$ takes its value at the centre of mass of that weight, which is $\frac{1}{3}$.

## 2.4 One half, one third, and which question is asked

Which strategy is *more successful*? Compare the two mutants: $\rho_B/\rho_A = \prod_j \gamma_j = e^{-\beta \sum_j \Delta_j}$. Hence $\rho_A \gt \rho_B$ if and only if $\sum_j \Delta_j \gt 0$, which is

$$
a (N - 2) + b N \gt c N + d (N-2),
$$

for **every** intensity of selection. For large $N$ this is $a + b \gt c + d$, risk dominance, or $x^\ast \lt \frac{1}{2}$.

Three questions about the same coordination game thus have three answers (Figure 1b in Chapter 01):

| $x^\ast$ | $\rho_A$ vs $1/N$ | $\rho_B$ vs $1/N$ | Comparison |
|---|---|---|---|
| below $1/3$ | above | below | $A$ clearly favoured |
| $1/3$ to $1/2$ | below | below | both opposed, $A$ less |
| $1/2$ to $2/3$ | below | below | both opposed, $B$ less |
| above $2/3$ | below | above | $B$ clearly favoured |

## 2.5 A common picture for three update rules

Module 05 found that aspiration dynamics favours the strategy with the higher payoff at $x = \frac{1}{2}$. All results can now be written as weighted averages of the payoff difference $h(x)$:

| Question | Weight on $h(x)$ |
|---|---|
| Is $A$ favoured by aspiration? | the point $x = \frac{1}{2}$ |
| Is $\rho_A \gt \rho_B$? | 1 on $[0, 1]$ |
| Is $\rho_A \gt 1/N$? | $1 - x$ on $[0, 1]$ |

For groups of $d$ players the same integrals, applied to the basis functions $\binom{d-1}{k} x^k (1-x)^{d-1-k}$, give the weights $\binom{d-1}{k}$, $1$ and $d - k$ for the payoff differences $a_k - b_k$. The last two are the multi-player conditions stated by Gokhale & Traulsen (2014, paper 31),

$$
\sum_{k=0}^{d-1} (d - k)(a_k - b_k) \gt 0 \quad \text{for } \rho_A \gt \frac{1}{N}, \qquad
\sum_{k=0}^{d-1} (a_k - b_k) \gt 0 \quad \text{for } \rho_A \gt \rho_B .
$$

To check the weight $d - k$ compute $\binom{d-1}{k} \int_0^1 x^k (1-x)^{d-k} dx = \binom{d-1}{k} \frac{k! (d-k)!}{(d+1)!} = \frac{d-k}{d(d+1)}$.

## 2.6 Worked example: a Stag Hunt

Take $(R, S, T, P) = (4, 0, 3, 2)$, that is $a = 4$, $b = 0$, $c = 3$, $d = 2$.

- $x^\ast = (2 - 0)/(4 - 0 - 3 + 2) = 2/3$. A cooperative mutant is not favoured, since $a + 2b = 4 \lt c + 2d = 7$.
- Cooperation is Pareto-dominant but not risk-dominant: $a + b = 4 \lt c + d = 5$.
- For $N = 100$ and $\beta = 0.1$ the exact values are $\rho_C = 2.6 \cdot 10^{-5}$ and $\rho_D = 4.8 \cdot 10^{-3}$, both below $1/N = 0.01$. Whichever convention is established is protected, defection about 180 times better than cooperation.

## 2.7 Evolutionary stability in finite populations

A strategy $B$ is evolutionarily stable in a population of size $N$, written $\mathrm{ESS}_N$ (Nowak et al. 2004), if

1. *selection opposes invasion:* a single $A$ player earns less than a $B$ player, $\Delta_1 \lt 0$;
2. *selection opposes replacement:* $\rho_A \lt 1/N$.

For large $N$ and weak selection this combines strict Nash equilibrium, $b \lt d$, with the reversed one-third law, $a + 2b \lt c + 2d$. A risk-dominated convention can be an ESS in the classical sense and fail the second condition.

In very small populations a new effect appears: **spite**. Harming others raises one's *relative* payoff when there are few others. In the example of the tests a strategy that pays $0.1$ to reduce the payoff of its co-player by $0.5$ can invade a population of three, but not a population of fifty.

Stewart & Plotkin (2013, paper 24) apply the second condition to repeated games. They call a memory-one strategy *evolutionarily robust* if no mutant is favoured to replace it, and find that generous strategies, not extortionate ones, are robust in populations that are not very small (Module 01, Section 9.7).

## Key takeaways

- Under weak selection $\rho_A \gt 1/N$ means that the payoff difference, averaged with the weight $1-x$, is positive; for two-player games this is the one-third law.
- $\rho_A \gt \rho_B$ means risk dominance and holds for every intensity of selection.
- Evolutionary stability in finite populations asks for protection against invasion *and* against replacement by chance.

**Code.** `finite.fixation`. **Tests.** `test_fixation.py` (expansion, one-third law, comparison at random intensities, ESS and spite).
