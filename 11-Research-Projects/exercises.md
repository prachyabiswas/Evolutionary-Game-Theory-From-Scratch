# Module 11 · Exercises with solutions

Twelve problems, ordered by chapter. Try each one before opening the solution.

---

### Exercise 1: Planning a run

A pilot run gives a standard deviation of $\sigma = 0.04$ and a correlation time of $\tau_{\mathrm{int}} = 25$ sweeps. (a) How many sweeps are needed for a 95% interval of $\pm0.002$? (b) You have 8 processor cores, and every run needs a warm-up of 1000 sweeps. How many sweeps does each core compute, and which part of the work is warm-up?

<details><summary>Solution</summary>

(a) $n = \tau_{\mathrm{int}}\thinspace(1.96\thinspace\sigma/h)^2 = 25\cdot(39.2)^2 = 38{,}416$ sweeps.

(b) Each core measures $38{,}416/8 = 4802$ sweeps after 1000 sweeps of warm-up, together 5802. About 17% of the work is warm-up. With 80 short runs instead of 8 it would be 68%. Many short runs waste time, a single long run hides several stable states; a few medium runs are a good compromise.

</details>

---

### Exercise 2: Better than independent

A series alternates: values above the mean are usually followed by values below it, with $\rho(k) = (-a)^k$ and $0 \lt a \lt 1$. Compute $\tau_{\mathrm{int}}$. What does the result mean for $a = \frac12$?

<details><summary>Solution</summary>

The geometric series gives $\tau_{\mathrm{int}} = 1 + 2\sum_{k\ge1}(-a)^k = 1 - \frac{2a}{1+a} = \frac{1-a}{1+a}$. For $a = \frac12$ this is $\frac13$.

Deviations cancel each other, so $n$ values are worth $3n$ independent ones. An interval that ignores the correlation is too *long* by the factor $\sqrt3$. A simulated series of 200,000 values gives $0.331$.

Our function `autocorrelation_time` never returns less than 1. This is a deliberate choice: it keeps the interval on the safe side.

</details>

---

### Exercise 3: Translating the noise

A paper uses a lattice with eight neighbours, sums of payoffs and noise $K = 0.5$. (a) Which $K$ do you need in a program that works with averages? (b) Why is there no such translation for a scale-free network?

<details><summary>Solution</summary>

(a) Sums are eight times the averages, so all payoff differences shrink by the factor 8. The same probabilities result for $K = 0.5/8 = 0.0625$.

(b) The factor is the number of neighbours, and it differs from player to player. With sums a hub earns more than a leaf even if both do equally well per meeting. With averages this advantage disappears. No value of $K$ can turn one model into the other (Module 08, Chapter 05).

</details>

---

### Exercise 4: A result without a game

All payoffs are zero. Players copy random neighbours and explore with rate $\mu \gt 0$. (a) What is the long-run share of cooperators in a game with cooperators, defectors and loners, and in a game without loners? (b) What would a direct comparison of the two suggest? (c) What does the fair control of Section 5.2 give?

<details><summary>Solution</summary>

(a) Without payoffs copying favours nobody, and exploration draws all strategies equally often. The average shares are $\frac13$ and $\frac12$.

(b) "Loners reduce cooperation by 17 percentage points", although there is no game at all.

(c) The control has the strategies cooperate, defect and defect again. It contains $\frac13$ cooperators as well, so the gain from freedom is zero, as it should be.

Running a study with all payoffs set to zero is a cheap test for unfair comparisons.

</details>

---

### Exercise 5: Rounding or disagreement?

The table shows printed values and our values from Chapter 02. For which of them can rounding in the paper alone explain the difference? (a) 0.729 and 0.728765, (b) 0.78 and 0.78387, (c) 1.74 and 1.74459, (d) 3.74 and 3.7297, (e) 24 and 24.41.

<details><summary>Solution</summary>

Round our value to the number of printed digits: (a) 0.729, (b) 0.78, (c) 1.74. These three agree with the printed values completely.

(d) 3.73 is not 3.74. Our value is the end of a search with 6 steps in an interval of length 0.6, so its resolution is 0.009, and it comes from a lattice of $60\times60$ sites. The difference is within the uncertainty of our simulation.

(e) The printed value is the limit of a very large network, ours belongs to 802 nodes. The difference has a known cause and shrinks with the size: with 402 nodes it is 0.8.

Each deviation needs its own explanation. A single tolerance for everything would hide this.

</details>

---

### Exercise 6: An approximation and its error

For strictly one-way networks the exact critical ratio is $1/\lambda$ with $\lambda = 1-\sqrt{1-2/k}$, and pair approximation gives $k-1$. (a) Compute both for $k = 6$, $10$ and $20$. (b) Show that the difference tends to $\frac12$.

<details><summary>Solution</summary>

(a)

| $k$ | 6 | 10 | 20 |
|---|---|---|---|
| exact | 5.449 | 9.472 | 19.487 |
| approximation | 5 | 9 | 19 |

(b) For small $u = 2/k$ we have $\sqrt{1-u} \approx 1 - \frac u2 - \frac{u^2}{8}$, so $\lambda \approx \frac1k + \frac{1}{2k^2} = \frac1k\left(1 + \frac{1}{2k}\right)$ and $1/\lambda \approx k\left(1 - \frac{1}{2k}\right) = k - \frac12$.

The relative error falls from 8% at $k=6$ to 2.5% at $k=20$. Whether that matters depends on the question.

</details>

---

### Exercise 7: Strong noise

(a) Use the formulas of Section 3.3 for $D_g' = 1$, $D_r' = 0.2$ and $K = 2$. Compare with the values of the simulation: 0.462 for aspiration and 0.432 for learning. (b) For which games do both rules favour cooperation? Name the class of dilemma in which this never happens.

<details><summary>Solution</summary>

(a) Aspiration: $\frac12 - \frac{1.2}{32} = 0.4625$. Learning: $\frac12 - \frac{1.2}{16} = 0.425$. The first value agrees, the second is 0.007 too low, because learning reacts twice as strongly to payoffs and the next term of the expansion is no longer negligible.

(b) Both formulas give more than one half if $D_g' + D_r' \lt 0$, that is $R + S \gt T + P$: cooperation must be the better choice against a random partner. In the Prisoner's Dilemma both strengths are positive, so this never happens. In the Stag Hunt and in Chicken it depends on which of the two is larger, and in Harmony it always holds.

</details>

---

### Exercise 8: When do learners agree?

Softmax learners play a coordination game with $-D_g' = D_r' = d = 1$. (a) Up to which noise $K$ do they agree on one convention on a square lattice, and up to which in a mixed population? (b) What happens at $K = 0.33$? (c) Which share follows the common convention on the lattice at $K = 0.25$?

<details><summary>Solution</summary>

(a) On the lattice agreement needs $d \gt 3.53K$, so $K \lt 0.284$. In the mixed population it needs $d \gt 2.59K$, so $K \lt 0.386$.

(b) $K = 0.33$ lies between the two limits. The mixed population agrees (85% follow the majority), the lattice does not (simulation: 49.9%).

(c) Only the ratio $d/K$ matters. $d/(4K) = 1$ gives $\sinh 1 = 1.1752$ and the share $\frac12\left[1 + (1 - 1.1752^{-4})^{1/8}\right] = 0.956$. A simulation gives 0.955.

</details>

---

### Exercise 9: Another Snowdrift game

Take $R=3$, $S=1$, $T=5$, $P=0$ with $\beta = 1$ and without exploration. Compute the equilibrium, the critical delay, and $N$ times the variance of the shares for no delay and for half the critical delay.

<details><summary>Solution</summary>

$x^\ast = \frac{S-P}{S-P+T-R} = \frac13$ and $g' = R-S-T+P = -3$. Hence $a = x^\ast(1-x^\ast)\frac{\beta\cdot3}{2} = \frac13$ and $\tau_c = \frac{\pi}{2a} = 4.71$ sweeps.

Without delay $NV = \frac{1}{\beta\lvert g'\rvert} = 0.333$. At half the critical delay $a\tau = \frac\pi4$, and the variance grows by the factor $\frac{1+\sin(\pi/4)}{\cos(\pi/4)} = 1 + \sqrt2 = 2.41$, which gives $0.805$. Simulations with 1600 players give 0.331 and 0.799.

The factor $1+\sqrt2$ at half the critical delay does not depend on the game.

</details>

---

### Exercise 10: Very selective players

Let $\beta$ grow without limit in the Snowdrift game of Chapter 04, at a fixed delay $\tau$. (a) What happens to the critical delay? (b) Show that $y = \ln\frac{x}{1-x}$ then follows a triangular wave of height $\tau$ and period $4\tau$. (c) What is the smallest share of cooperators for $\tau = 3$?

<details><summary>Solution</summary>

(a) $a$ is proportional to $\beta$, so $\tau_c = \frac{\pi}{2a}$ goes to zero. Every delay leads to oscillation.

(b) The function $f$ becomes the sign function: $\dot y(t) = -1$ if $y(t-\tau) \gt 0$ and $+1$ if $y(t-\tau) \lt 0$. After $y$ has crossed zero from below it keeps rising for the time $\tau$, because the players still see the old situation. So the top is at $\tau$, and one period consists of four pieces of length $\tau$.

(c) The smallest share is $\frac{1}{1+e^{\tau}} = 0.047$ for $\tau = 3$. The function `delay.cycle` with $\beta = 1000$ gives 0.048.

Perfectly rational reactions to old information produce the largest swings.

</details>

---

### Exercise 11: Half of the players read the news in time

In the Snowdrift game of Chapter 04 a share $1-p$ of the players knows the present composition of the population, the others see the composition $\tau$ sweeps ago. There is no exploration. (a) Write down the linear equation for the deviation $\xi$. (b) For which $p$ can no delay destabilise the equilibrium? (c) Compute the critical delay for $p = \frac34$ and compare it with $p = 1$.

<details><summary>Solution</summary>

(a) Informed players react to $\xi(t)$, the others to $\xi(t-\tau)$, each with their share of the total reaction: $\dot\xi = -a(1-p)\thinspace\xi(t) - ap\thinspace\xi(t-\tau)$.

(b) This is the equation of Section 4.2 with delayed feedback $ap$ and immediate damping $a(1-p)$. It can lose stability only if the feedback is the stronger one, $p \gt \frac12$. **If at least half of the players are informed in time, the coexistence is stable for every delay.**

(c) $\tau_c = \frac{\arccos(-(1-p)/p)}{a\sqrt{2p-1}} = \frac{\arccos(-1/3)}{0.25\cdot0.7071} = 10.8$ sweeps, compared with $6.28$ for $p=1$. Numerical integration for two groups of players confirms it: at $\tau = 10.6$ oscillations die out, at $\tau = 11.2$ they persist.

This answers question 4 of Section 6.2 for an infinite population. What happens to the lifetime of coexistence in a small group is open.

</details>

---

### Exercise 12: Your own model sheet

Choose one of the ten questions of Section 6.2. Write the question as one sentence with population, factor, quantity, comparison and range. Fill in the model sheet of Section 1.2. Name a limiting case with a known answer, a fair control, and a result that would prove your expectation wrong.

<details><summary>One possible solution, for question 3</summary>

*Question.* On a square lattice with $N$ players of a Snowdrift game, how does the mean time until one strategy is lost depend on the delay $\tau$ with which players see their neighbours, compared with a mixed population of the same size, for delays from 0 to twice the critical delay of the mixed population?

*Sheet.* Two strategies; $R=2$, $S=1$, $T=3$, $P=0$; four neighbours; average payoffs, computed from the neighbours' strategies $\tau$ sweeps ago; one random player at a time compares himself with a random neighbour; Fermi rule with $\beta=1$; no exploration; one sweep is $N$ updates; start with half cooperators at random places and a constant history; output is the lifetime, averaged over 200 runs, with intervals; stop after 400,000 sweeps and report the share of runs that did not end.

*Known limit.* For $\tau = 0$ and new random co-players at every update the program must give the exact lifetimes of the mixed population.

*Fair control.* The mixed population must also use four co-players per payoff, not the whole population. Otherwise sampling noise and structure change at the same time.

*Expectation that can fail.* Regions of a lattice oscillate out of step, so local swings should cancel and the lifetime should fall less with the delay than in the mixed population. If it falls as fast or faster, the expectation is wrong.

</details>
