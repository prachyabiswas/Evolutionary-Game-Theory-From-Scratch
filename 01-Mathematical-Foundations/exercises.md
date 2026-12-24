# Module 01 · Exercises with Full Solutions

Try each problem before opening its solution. Every numerical answer below was checked with the code in `src/foundations`.

---

### Exercise 1 · Logistic growth (Chapter 01)

Solve $\dot x = 2x(1 - x)$ with $x(0) = 0.1$. When does $x$ reach $0.9$?

<details><summary>Solution</summary>

1. From Chapter 01, $\dfrac{x}{1-x} = \dfrac{x_0}{1-x_0}e^{rt}$ with $r = 2$, $x_0 = 0.1$.
2. At $x = 0.9$: $\dfrac{0.9}{0.1} = 9 = \dfrac{0.1}{0.9}e^{2t} = \dfrac19 e^{2t}$.
3. So $e^{2t} = 81$ and $t = \tfrac12\ln 81 = \ln 9 \approx 2.197$.

By symmetry, going from 0.1 to 0.5 takes half of this time.
</details>

---

### Exercise 2 · Classify a game (Chapter 02)

$R = 4$, $S = 0$, $T = 3$, $P = 1$. Which class is this? Find the interior rest point and the set of starting states that end in full cooperation.

<details><summary>Solution</summary>

1. $D_g = T - R = -1 \lt 0$ (no greed), $D_r = P - S = 1 \gt 0$ (fear): **Stag Hunt**.
2. $x^\ast = \dfrac{P - S}{R - S - T + P} = \dfrac{1}{4 - 0 - 3 + 1} = \dfrac12$.
3. All-C and all-D are stable and $x^\ast$ is unstable, so every $x(0) \gt 1/2$ goes to all-C and every $x(0) \lt 1/2$ goes to all-D.
</details>

---

### Exercise 3 · Hawk–Dove with delay (Chapters 02 and 07)

In the Hawk–Dove game with resource $V = 2$ and fight cost $C = 4$, call Dove "cooperate". Then $R = V/2 = 1$, $S = 0$, $T = V = 2$, $P = (V - C)/2 = -1$. Find the class, the stable mixture and the critical social delay $\tau_c$.

<details><summary>Solution</summary>

1. $D_g = 2 - 1 = 1 \gt 0$, $D_r = -1 - 0 = -1 \lt 0$: **Chicken**, so a stable mixture exists.
2. $x^\ast = D_r/(D_r - D_g) = -1/(-2) = 1/2$. Doves make up half of the population, so the hawk fraction is $V/C = 1/2$, as in the classical result.
3. $k = -D_gD_r/(D_g - D_r) = 1/2$, so $\tau_c = \pi/(2k) = \pi \approx 3.14$.
4. Check with the closed form: $\tfrac{\pi}{2}(1/D_g + 1/\lvert D_r\rvert) = \tfrac{\pi}{2}\cdot 2 = \pi$. The oscillation that appears at $\tau_c$ has period $4\tau_c \approx 12.6$.
</details>

---

### Exercise 4 · A linear system (Chapter 03)

Classify the origin of $\dot{\mathbf x} = A\mathbf x$ for

```math
A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix},
```

and find its eigenvalues and eigenvectors.

<details><summary>Solution</summary>

1. $\tau = -3$, $\Delta = 0\cdot(-3) - 1\cdot(-2) = 2$, $\tau^2 - 4\Delta = 1 \gt 0$: a **stable node**.
2. $\lambda = \tfrac{-3 \pm 1}{2}$, so $\lambda_1 = -1$ and $\lambda_2 = -2$.
3. For $\lambda = -1$: the first row of $A + I$ is $(1,\ 1)$, so $\mathbf v_1 = (1, -1)$. For $\lambda = -2$: the first row of $A + 2I$ is $(2,\ 1)$, so $\mathbf v_2 = (1, -2)$.
4. Trajectories approach the origin tangent to the slow direction $\mathbf v_1$.
</details>

---

### Exercise 5 · Routh–Hurwitz (Chapter 04)

For which $k$ do all roots of $\lambda^3 + 2\lambda^2 + 3\lambda + k$ have negative real part?

<details><summary>Solution</summary>

Here $a_1 = 2$, $a_2 = 3$, $a_3 = k$. The cubic conditions are $a_1 \gt 0$ (true), $a_3 \gt 0$, so $k \gt 0$, and $a_1a_2 \gt a_3$, so $6 \gt k$. Answer: $0 \lt k \lt 6$. At $k = 6$ a pair of roots sits on the imaginary axis, which is the Hopf point if $k$ is a parameter of the model.
</details>

---

### Exercise 6 · Rock–Paper–Scissors (Chapter 05)

With win payoff $a = 2$ and loss $b = 1$, compute $\frac{d}{dt}\ln(x_1x_2x_3)$ at $x = (0.5, 0.3, 0.2)$. What does the sign tell you?

<details><summary>Solution</summary>

1. $x_1x_2 + x_2x_3 + x_3x_1 = 0.15 + 0.06 + 0.10 = 0.31$.
2. $\frac{d}{dt}\ln(x_1x_2x_3) = (a - b)\bigl[1 - 3(0.31)\bigr] = 1 \times 0.07 = 0.07 \gt 0$.
3. The product grows. Since this holds everywhere except at the center, the population spirals into $(1/3, 1/3, 1/3)$.
</details>

---

### Exercise 7 · Linear delay equation (Chapter 07)

For $\dot x = -0.5\thinspace x(t - \tau)$, find the critical delay and the period of the oscillation that appears there. Is $\tau = 1$ oscillatory?

<details><summary>Solution</summary>

1. $k\tau = \pi/2$ gives $\tau_c = \pi/(2 \times 0.5) = \pi \approx 3.14$.
2. At onset $\omega = k = 0.5$, so the period is $2\pi/0.5 = 4\pi \approx 12.6 = 4\tau_c$.
3. At $\tau = 1$, $k\tau = 0.5 \gt 1/e \approx 0.368$, so the decay is oscillatory but damped.
</details>

---

### Exercise 8 · A learner with stale information (Chapter 07)

An agent updates $x_{t+1} = x_t - k\thinspace x_{t-2}$, using information two rounds old. What is the largest stable step $k$?

<details><summary>Solution</summary>

By Levin & May, $k_{\max} = 2\cos(2\pi/5) = 2\cos 72^\circ = \dfrac{\sqrt5 - 1}{2} \approx 0.618$, the golden-ratio conjugate. Without delay the bound would be 2, so a two-round lag cuts the safe step by more than a factor of three.
</details>

---

### Exercise 9 · Fixation probability (Chapter 09)

In a Moran process with $N = 50$, a mutant has relative fitness $r = 1.05$. Compute its fixation probability and compare it with neutral drift.

<details><summary>Solution</summary>

1. $\rho = \dfrac{1 - 1/r}{1 - r^{-N}}$, with $1/r = 0.95238$, $1 - 1/r = 0.04762$.
2. $r^{-50} = e^{-50\ln 1.05} = e^{-2.4395} = 0.0872$.
3. $\rho = 0.04762/0.9128 \approx 0.0522$.
4. Neutral drift gives $1/N = 0.02$, so a 5% fitness advantage makes fixation about 2.6 times more likely.
</details>

---

### Exercise 10 · Logit equilibrium (Chapter 10)

Against a fixed opponent, action 1 earns 1 and action 2 earns 0. Where does Boltzmann Q-learning with temperature $\tau = 0.5$ come to rest?

<details><summary>Solution</summary>

The rest point is $x = \mathrm{softmax}_{1/\tau}(1, 0)$, so $x_1 = \dfrac{e^{2}}{e^{2} + 1} \approx 0.881$. The learner plays the better action 88% of the time, never 100%, because exploration keeps entropy positive.
</details>

---

### Exercise 11 · One step of Hedge (Chapter 08)

From $x = (0.5, 0.5)$ with payoffs $u = (1, -1)$ and $\eta = 0.1$, compute one multiplicative-weights step and one Euler step of the replicator equation. Compare them.

<details><summary>Solution</summary>

1. Hedge: $x_1' = \dfrac{0.5e^{0.1}}{0.5e^{0.1} + 0.5e^{-0.1}} = \dfrac{1}{1 + e^{-0.2}} \approx 0.54983$.
2. Euler replicator: $\bar u = 0$, so $x_1' = 0.5 + 0.1 \times 0.5 \times (1 - 0) = 0.55$.
3. The difference, $1.7\times10^{-4}$, is of order $\eta^2 = 10^{-2}$ times a small constant, as Chapter 08 predicts.
</details>

---

### Exercise 12 · How many games to simulate? (Chapter 10)

A two-player empirical game has two meta-strategies per player. How many games per profile give every payoff to within $\varepsilon = 0.1$ with probability at least $0.99$? Payoffs lie in $[0, 1]$.

<details><summary>Solution</summary>

1. Profiles: $2\times2 = 4$; entries: $M = 4\times 2 = 8$.
2. $n \ge \dfrac{1}{2\varepsilon^2}\ln\dfrac{2}{1 - (1 - \delta)^{1/M}}$ with $\delta = 0.01$.
3. $(0.99)^{1/8} = 0.998745$, so $1 - 0.998745 = 0.0012555$ and $\ln(2/0.0012555) = 7.373$.
4. $n \ge 7.373/0.02 = 368.7$, so **369 games per profile**. Any Nash equilibrium of the estimated table is then a $0.2$-Nash equilibrium of the true one.
</details>

---

### Exercise 13 · Guilt in a Snowdrift game (Chapter 10)

For $R = 3$, $S = 1$, $T = 5$, $P = 0$, how much guilt $\beta$ (advantageous inequity aversion) makes full cooperation the only stable outcome?

<details><summary>Solution</summary>

1. The game is Chicken: $D_g = 2 \gt 0$, $D_r = -1 \lt 0$.
2. Guilt changes $T$ to $T' = T - \beta(T - S) = 5 - 4\beta$, and envy plays no role here.
3. Greed disappears when $T' \lt R$: $5 - 4\beta \lt 3$, so $\beta \gt 0.5$.
4. Then $D_g \lt 0$ and $D_r \lt 0$: the game becomes **Harmony**, and all-C is the only stable state.
</details>

---

### Exercise 14 · Volunteering in larger groups (Chapter 02)

In a volunteer's dilemma with benefit $b = 2$ and cost $c = 1$, find the stable share of volunteers $x^\ast$ for groups of $d = 2$, $5$ and $10$. In each case, how likely is it that nobody in a group volunteers?

<details><summary>Solution</summary>

1. From Section 2.6, $g(x) = b(1-x)^{d-1} - c$, so $x^\ast = 1 - (c/b)^{1/(d-1)} = 1 - 2^{-1/(d-1)}$.
2. $d = 2$: $x^\ast = 0.5$. $d = 5$: $x^\ast = 1 - 2^{-1/4} \approx 0.159$. $d = 10$: $x^\ast = 1 - 2^{-1/9} \approx 0.074$.
3. Nobody volunteers with probability $(1 - x^\ast)^d = (c/b)^{d/(d-1)}$: $0.25$, $0.420$ and $0.463$.
4. As $d \to \infty$ this tends to $c/b = 0.5$. Larger groups do not make the public good more secure: each member relies more on the others.
</details>

---

### Exercise 15 · A milder extortioner (Chapter 09)

For $T = 5$, $R = 3$, $P = 1$, $S = 0$, find the extortion strategy with $\chi = 2$ at half its largest $\phi$. What do the extortioner and an unconditional cooperator earn against each other?

<details><summary>Solution</summary>

1. Direction: $(S_X - 1) - 2(S_Y - 1) = (2, -1, 4, 0) - 2(2, 4, -1, 0) = (-2, -9, 6, 0)$, so $\mathbf p = (1 - 2\phi,\ 1 - 9\phi,\ 6\phi,\ 0)$.
2. The tightest constraint is $p_{CD} \ge 0$: $\phi \le 1/9$. Half of it, $\phi = 1/18$, gives $\mathbf p = (8/9,\ 1/2,\ 1/3,\ 0)$.
3. Against ALLC only $CC$ and $DC$ occur: $\Pr(CC) = p_{DC}/(1 - p_{CC} + p_{DC}) = \tfrac13\big/\tfrac49 = 3/4$.
4. $s_X = 3\cdot\tfrac34 + 5\cdot\tfrac14 = 3.5$ and $s_Y = 3\cdot\tfrac34 + 0\cdot\tfrac14 = 2.25$.
5. Check: $s_X - 1 = 2.5 = 2\thinspace (s_Y - 1)$. With $\chi = 3$ (Section 9.7) the cooperator got only $1.91$.
</details>

---

### Exercise 16 · A golden threshold (Chapter 06)

In the decaying-resource game of Section 6.7, keep $R_1 = 3$, $S_1 = 0$, $T_1 = 4$, $P_1 = 2$ but use $R_0 = 3$, $S_0 = 1$, $T_0 = 0$, $P_0 = 0$. Find the interior rest point and $\varepsilon_{crit}$.

<details><summary>Solution</summary>

1. Incentives: $\Delta^1_L = 1$, $\Delta^1_H = 2$, $\delta^0_L = 3$, $\delta^0_H = 1$; both corners are unstable.
2. $g(x,n) = (1-n)\bigl[3x + (1-x)\bigr] - n\bigl[x + 2(1-x)\bigr] = (1-n)(1+2x) - n(2-x)$.
3. $G(x) = g(x,x) = (1-x)(1+2x) - x(2-x) = 1 - x - x^2$, so $x^\ast = (\sqrt5 - 1)/2 \approx 0.618$, the golden-ratio conjugate. $G'(x^\ast) = -1 - 2x^\ast \lt 0$, so a Hopf bifurcation is possible.
4. $g_x = 2(1-n) + n = 2 - n$, which is $2 - x^\ast = (5 - \sqrt5)/2$ at the rest point. Since $x^{\ast2} = 1 - x^\ast$, $x^\ast(1 - x^\ast) = 2x^\ast - 1 = \sqrt5 - 2$.
5. $\varepsilon_{crit} = (\sqrt5 - 2)\cdot\dfrac{5 - \sqrt5}{2} = \dfrac{7\sqrt5 - 15}{2} \approx 0.326$.
6. Numerically, the late range of $x(t)$ is about $0.56$ for $\varepsilon = 0.3$ and zero for $\varepsilon = 0.35$.
</details>

---

### Exercise 17 · Why well-mixed populations never favour cooperation (Chapter 09)

On the complete graph with $N$ vertices, compute the coalescence times and $(b/c)^\ast$ by hand.

<details><summary>Solution</summary>

1. By symmetry all $\tau_{ij}$ with $i \ne j$ are equal, say to $\tau$. From $i$, a step lands on $j$ with probability $1/(N-1)$ and elsewhere otherwise. So $\tau = 1 + \tfrac12\cdot 2\cdot\dfrac{N-2}{N-1}\thinspace \tau$, which gives $\tau = N - 1$.
2. Let $r_n$ be the probability that an $n$-step walk is back at its start: $r_0 = 1$, $r_1 = 0$, $r_{n+1} = (1 - r_n)/(N-1)$. So $r_2 = \dfrac{1}{N-1}$ and $r_3 = \dfrac{N-2}{(N-1)^2}$.
3. $t_n = (N-1)(1 - r_n)$: $t_1 = N - 1$, $t_2 = N - 2$, $t_3 = N - 1 - \dfrac{N-2}{N-1}$.
4. $t_3 - t_1 = -\dfrac{N-2}{N-1} \lt 0$, so $(b/c)^\ast = t_2/(t_3 - t_1) = -(N-1)$. The value is negative for every $N$: only spite can be favoured. For $N = 7$, `critical_benefit_cost(complete_graph(7))` returns $-6$.
</details>
