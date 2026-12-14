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

1. $D_g = T - R = -1 < 0$ (no greed), $D_r = P - S = 1 > 0$ (fear): **Stag Hunt**.
2. $x^\ast = \dfrac{P - S}{R - S - T + P} = \dfrac{1}{4 - 0 - 3 + 1} = \dfrac12$.
3. All-C and all-D are stable and $x^\ast$ is unstable, so every $x(0) > 1/2$ goes to all-C and every $x(0) < 1/2$ goes to all-D.
</details>

---

### Exercise 3 · Hawk–Dove with delay (Chapters 02 and 07)

In the Hawk–Dove game with resource $V = 2$ and fight cost $C = 4$, call Dove "cooperate". Then $R = V/2 = 1$, $S = 0$, $T = V = 2$, $P = (V - C)/2 = -1$. Find the class, the stable mixture and the critical social delay $\tau_c$.

<details><summary>Solution</summary>

1. $D_g = 2 - 1 = 1 > 0$, $D_r = -1 - 0 = -1 < 0$: **Chicken**, so a stable mixture exists.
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

1. $\tau = -3$, $\Delta = 0\cdot(-3) - 1\cdot(-2) = 2$, $\tau^2 - 4\Delta = 1 > 0$: a **stable node**.
2. $\lambda = \tfrac{-3 \pm 1}{2}$, so $\lambda_1 = -1$ and $\lambda_2 = -2$.
3. For $\lambda = -1$: the first row of $A + I$ is $(1,\ 1)$, so $\mathbf v_1 = (1, -1)$. For $\lambda = -2$: the first row of $A + 2I$ is $(2,\ 1)$, so $\mathbf v_2 = (1, -2)$.
4. Trajectories approach the origin tangent to the slow direction $\mathbf v_1$.
</details>

---

### Exercise 5 · Routh–Hurwitz (Chapter 04)

For which $k$ do all roots of $\lambda^3 + 2\lambda^2 + 3\lambda + k$ have negative real part?

<details><summary>Solution</summary>

Here $a_1 = 2$, $a_2 = 3$, $a_3 = k$. The cubic conditions are $a_1 > 0$ (true), $a_3 > 0$, so $k > 0$, and $a_1a_2 > a_3$, so $6 > k$. Answer: $0 < k < 6$. At $k = 6$ a pair of roots sits on the imaginary axis, which is the Hopf point if $k$ is a parameter of the model.
</details>

---

### Exercise 6 · Rock–Paper–Scissors (Chapter 05)

With win payoff $a = 2$ and loss $b = 1$, compute $\frac{d}{dt}\ln(x_1x_2x_3)$ at $x = (0.5, 0.3, 0.2)$. What does the sign tell you?

<details><summary>Solution</summary>

1. $x_1x_2 + x_2x_3 + x_3x_1 = 0.15 + 0.06 + 0.10 = 0.31$.
2. $\frac{d}{dt}\ln(x_1x_2x_3) = (a - b)\bigl[1 - 3(0.31)\bigr] = 1 \times 0.07 = 0.07 > 0$.
3. The product grows. Since this holds everywhere except at the center, the population spirals into $(1/3, 1/3, 1/3)$.
</details>

---

### Exercise 7 · Linear delay equation (Chapter 07)

For $\dot x = -0.5\,x(t - \tau)$, find the critical delay and the period of the oscillation that appears there. Is $\tau = 1$ oscillatory?

<details><summary>Solution</summary>

1. $k\tau = \pi/2$ gives $\tau_c = \pi/(2 \times 0.5) = \pi \approx 3.14$.
2. At onset $\omega = k = 0.5$, so the period is $2\pi/0.5 = 4\pi \approx 12.6 = 4\tau_c$.
3. At $\tau = 1$, $k\tau = 0.5 > 1/e \approx 0.368$, so the decay is oscillatory but damped.
</details>

---

### Exercise 8 · A learner with stale information (Chapter 07)

An agent updates $x_{t+1} = x_t - k\,x_{t-2}$, using information two rounds old. What is the largest stable step $k$?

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

1. The game is Chicken: $D_g = 2 > 0$, $D_r = -1 < 0$.
2. Guilt changes $T$ to $T' = T - \beta(T - S) = 5 - 4\beta$, and envy plays no role here.
3. Greed disappears when $T' < R$: $5 - 4\beta < 3$, so $\beta > 0.5$.
4. Then $D_g < 0$ and $D_r < 0$: the game becomes **Harmony**, and all-C is the only stable state.
</details>
