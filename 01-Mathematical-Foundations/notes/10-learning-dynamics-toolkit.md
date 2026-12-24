# 10 · The Learning-Dynamics Toolkit

**Goal.** Collect the mathematics that turns learning algorithms into evolutionary dynamics: softmax choice, entropy regularisation, the replicator limit of reinforcement learning, exploration terms, empirical games, and payoff transformations. This is the bridge from EGT to multi-agent AI that papers 40–48 build on.

## 10.1 Softmax is a regularised best response

A player holds a score $y_i$ for each action, for example an estimated value. Choosing the best action outright is brittle. A smooth alternative maximises the expected score plus an entropy bonus:

```math
\max_{x \in \Delta_n}\; \sum_i y_i x_i + \frac{1}{\beta}H(x), \qquad H(x) = -\sum_i x_i\ln x_i .
```

**Solution, step by step.**

1. Lagrangian with multiplier $\nu$ for $\sum_i x_i = 1$: $L = \sum_i y_ix_i - \frac1\beta\sum_i x_i\ln x_i - \nu\bigl(\sum_i x_i - 1\bigr)$.
2. Set $\partial L/\partial x_i = y_i - \frac1\beta(\ln x_i + 1) - \nu = 0$, so $\ln x_i = \beta y_i - 1 - \beta\nu$.
3. Hence $x_i = C\thinspace e^{\beta y_i}$, and normalising gives

```math
\boxed{\;x_i = \mathrm{softmax}_\beta(y)_i = \frac{e^{\beta y_i}}{\sum_j e^{\beta y_j}}\;}
```

4. The objective is strictly concave, because entropy is, so this is the unique maximiser. It is interior, because the derivative of $x\ln x$ tends to $-\infty$ at $0$.

The inverse temperature $\beta$ interpolates between uniform play ($\beta \to 0$) and the best response ($\beta \to \infty$). For two actions, $\mathrm{softmax}$ reduces to the logistic function of the score difference. This is the same function as the Fermi rule (Chapter 09) with $\beta = 1/K$.

**General regularisers (paper 41).** Mertikopoulos & Sandholm (2016) replace the entropy by any strongly convex penalty $h$ and define the **choice map** $Q(y) = \arg\max_{x\in\Delta}\lbrace\langle y, x\rangle - h(x)\rbrace$. The Gibbs entropy gives the logit map. The quadratic penalty $h(x) = \frac12\lVert x\rVert^2$ gives the Euclidean projection of $y$ onto the simplex. A penalty that is *steep* at the boundary (like entropy) always returns interior strategies; a non-steep one (like the quadratic) can return strategies that put zero weight on some actions.

## 10.2 From exponential learning to the replicator equation (paper 41)

Let each player accumulate payoffs and play the softmax of the accumulated scores:

```math
\dot y_i = v_i(x), \qquad x_i = \frac{e^{y_i}}{\sum_j e^{y_j}},
```

where $v_i(x)$ is the expected payoff of action $i$. Differentiate $x_i$ with the quotient rule:

```math
\dot x_i = \frac{\dot y_i e^{y_i}}{\sum_j e^{y_j}} - \frac{e^{y_i}\sum_j \dot y_j e^{y_j}}{\bigl(\sum_j e^{y_j}\bigr)^2} = x_i\Bigl(\dot y_i - \sum_j x_j\dot y_j\Bigr) = x_i\bigl(v_i(x) - \bar v(x)\bigr).
```

**Exponential reinforcement learning drives mixed strategies exactly by the replicator equation.** Mertikopoulos & Sandholm derive this (their equations XL and RD). They then extend several properties of exponential learning to all regularised learning dynamics: elimination of dominated strategies, asymptotic stability of strict Nash equilibria, and convergence of time-averaged trajectories in zero-sum games with an interior equilibrium. The discrete-time version of this process is the multiplicative weights update of Chapter 08.

## 10.3 Cross learning: replicator dynamics in expectation

Cross learning updates a policy $\pi$ directly. After choosing action $j$ and receiving reward $r \in [0,1]$:

```math
\pi(j) \leftarrow \pi(j) + \alpha r\bigl(1 - \pi(j)\bigr), \qquad \pi(i) \leftarrow \pi(i) - \alpha r\,\pi(i)\quad (i \ne j).
```

**Expected change, step by step.** Action $i$ is chosen with probability $\pi(i)$, and then $\pi(i)$ gains $\alpha E_i[r](1 - \pi(i))$. Any other action $j$ is chosen with probability $\pi(j)$, and then $\pi(i)$ loses $\alpha E_j[r]\thinspace \pi(i)$. Adding up,

```math
E[\Delta\pi(i)] = \alpha\,\pi(i)\Bigl(E_i[r] - \sum_j\pi(j)E_j[r]\Bigr).
```

This is the replicator equation with time step $\alpha$. Börgers & Sarin (1997) established this link, and Bloembergen et al. (2015, paper 40) use it as the starting point of their survey.

## 10.4 Boltzmann Q-learning: replicator plus exploration

If agents learn action values $Q_i$ and play $\mathrm{softmax}_{1/\tau}(Q)$, the continuous-time limit of (frequency-adjusted) Q-learning in a two-player game is (Tuyls et al. 2003; Bloembergen et al. 2015)

```math
\dot x_i = \underbrace{\frac{\alpha\,x_i}{\tau}\Bigl[(Ay)_i - x^\top A y\Bigr]}_{\text{selection (exploitation)}} \;-\; \underbrace{\alpha\,x_i\Bigl[\ln x_i - \sum_k x_k\ln x_k\Bigr]}_{\text{mutation (exploration)}} ,
```

and likewise for $y$ with $B^\top x$. The second term pushes $x$ toward higher entropy. It plays the role of mutation in a replicator–mutator equation (Chapter 07).

**Where does it come to rest?** Setting $\dot x_i = 0$ for all $i$ gives $\frac1\tau\bigl(f_i - \bar f\bigr) = \ln x_i - \sum_k x_k\ln x_k$, so $\ln x_i = f_i/\tau + \text{const}$ and

```math
x = \mathrm{softmax}_{1/\tau}(Ay).
```

The rest points are **logit (softmax) equilibria**: each player smoothly best-responds to the other. They converge to Nash equilibria as $\tau \to 0$. The test `test_faq_rest_point_is_softmax_of_payoffs` checks this numerically.

**Consequences reported in the survey (paper 40).** In Matching Pennies the exploration term turns the replicator's closed orbits into an inward spiral toward the mixed equilibrium (the fragility of centers, Chapter 03). In the Battle of the Sexes, lowering the temperature below $\tau_{\text{crit}} \approx 0.729$ splits one rest point into three, a pitchfork bifurcation (Chapter 02).

## 10.5 Why regularised learning cycles in zero-sum games (paper 44)

Write follow-the-regularised-leader in score coordinates: $\dot y_1 = A\thinspace Q_2(y_2)$ and $\dot y_2 = B^\top Q_1(y_1)$. Player 1's velocity depends only on player 2's scores, and vice versa. Every diagonal entry of the Jacobian is therefore zero, so the divergence of the vector field is zero. By Liouville's formula the flow preserves volume. Mertikopoulos, Papadimitriou & Piliouras (2018) combine this with the conserved Fenchel coupling (Chapter 05), which keeps orbits bounded. Poincaré's recurrence theorem then says that almost every trajectory returns arbitrarily close to its starting point infinitely often. Learning neither converges nor escapes; it cycles. The result holds for any regularisers, for positive-affine transformations of payoffs, and for networks of zero-sum games.

## 10.6 Deterministic limit of temporal-difference learning (paper 47)

Barfuss, Donges & Kurths (2019) treat multi-state environments (stochastic games). Each agent updates state–action values with a temporal-difference error,

```math
\tilde Q_{sa} \leftarrow \tilde Q_{sa} + \alpha\,\mathrm{TD}_{sa}, \qquad X_{sa} = \frac{e^{\beta\tilde Q_{sa}}}{\sum_b e^{\beta\tilde Q_{sb}}},
```

with a Boltzmann (softmax) policy. The key step separates two time scales. Agents interact for a long batch of $K$ steps before adapting. As $K \to \infty$, the noisy TD error is replaced by its expectation under the current policies, and learning becomes a **deterministic map** $X(t+1) = f\bigl(X(t)\bigr)$ (Chapter 08). They do this for Q-learning, SARSA and actor–critic learning. In two multi-agent, multi-state environments the resulting dynamics show fixed points, limit cycles and deterministic chaos. The mathematics used is the softmax of Section 10.1, the mean-field (expectation) argument of Chapter 09 and the map analysis of Chapter 08.

## 10.7 Empirical games: from simulations to payoff matrices (papers 42, 45)

Complex agents cannot be described by a small payoff matrix written down in advance. **Empirical game-theoretic analysis** measures one instead:

1. choose a few high-level strategies (trained policies, checkpoints, prompts);
2. play every profile many times and average the returns, giving an estimate $\hat r$ of the true payoff table $r$;
3. analyse $\hat r$ with the tools of this module, for example its replicator dynamics.

**How many samples? (paper 45).** Tuyls et al. (2018) show that if every entry satisfies $\lvert\hat r - r\rvert \le \varepsilon$, then every Nash equilibrium of $\hat r$ is a $2\varepsilon$-Nash equilibrium of $r$.

*Proof sketch.* For any player $i$, deviation $\pi_i$ and Nash equilibrium $x$ of $\hat r$: $r_i(\pi_i, x_{-i}) - r_i(x) \le [\hat r_i(\pi_i, x_{-i}) + \varepsilon] - [\hat r_i(x) - \varepsilon] \le 2\varepsilon$, because the bracketed difference is $\le 0$ at an equilibrium of $\hat r$. $\square$

With payoffs in $[0,1]$ and $n$ independent samples per entry, Hoeffding's inequality gives $P(\lvert\hat r - r\rvert \ge \varepsilon) \le 2e^{-2\varepsilon^2 n}$. For $M$ entries, the probability that all are accurate is at least $(1 - 2e^{-2\varepsilon^2 n})^M$. Requiring this to be at least $1 - \delta$ and solving for $n$:

```math
n \;\ge\; \frac{1}{2\varepsilon^2}\ln\frac{2}{1 - (1-\delta)^{1/M}} \;\approx\; \frac{1}{2\varepsilon^2}\ln\frac{2M}{\delta}.
```

**Worked example.** Two players with three meta-strategies each give $3\times3 = 9$ profiles and $M = 18$ payoff entries. For $\varepsilon = 0.05$ and $\delta = 0.05$, the exact formula gives $n = 1312$ games per profile (`hoeffding_samples`). The approximation gives 1316.

**Sequential social dilemmas (paper 42).** Leibo et al. (2017) apply the same idea to Markov games. They label trained policies as cooperative or defecting, estimate the empirical payoffs $(R, P, S, T)$ from rollouts, and call the Markov game a sequential social dilemma when these satisfy the social-dilemma inequalities. Plotting fear $P - S$ against greed $T - R$ places every learned game in the $(D_r, D_g)$ classification of Chapter 02. In their Gathering and Wolfpack environments, the empirical games that satisfy the dilemma inequalities are Prisoner's Dilemmas. Yet the two environments respond in opposite ways to the same manipulation, which a single payoff matrix cannot capture.

## 10.8 Inequity aversion as a payoff transformation (paper 46)

Hughes et al. (2018) give each agent the Fehr & Schmidt (1999) utility

```math
U_i = r_i - \frac{\alpha_i}{N-1}\sum_{j\ne i}\max(r_j - r_i, 0) - \frac{\beta_i}{N-1}\sum_{j\ne i}\max(r_i - r_j, 0),
```

where $\alpha$ is aversion to disadvantage ("envy") and $\beta$ is aversion to advantage ("guilt"). In Markov games, rewards arrive at different times, so they compare temporally smoothed rewards $e_j^t = \gamma\lambda\thinspace e_j^{t-1} + r_j^t$. This is an exponentially weighted sum with memory of about $1/(1 - \gamma\lambda)$ steps.

**Worked example: what inequity aversion does to a $2\times2$ game.** With two players, only the off-diagonal outcomes are unequal. If $T \gt S$:

```math
R' = R,\quad P' = P,\quad S' = S - \alpha\,(T - S),\quad T' = T - \beta\,(T - S).
```

So guilt lowers the temptation and envy lowers the sucker's payoff. In dilemma-strength terms, with a tilde marking the transformed game,

```math
\tilde D_g' = D_g' - \beta\,\frac{T - S}{R - P}, \qquad \tilde D_r' = D_r' + \alpha\,\frac{T - S}{R - P}.
```

For the Prisoner's Dilemma $R = 3$, $S = 0$, $T = 5$, $P = 1$:

- **Guilt removes greed.** $\tilde D_g' \lt 0$ as soon as $\beta \gt (T - R)/(T - S) = 0.4$. With $\beta = 0.6$ the game becomes a Stag Hunt ($D_g' = -0.5$, $D_r' = 0.5$), and mutual cooperation becomes a stable outcome.
- **Envy adds fear.** With $\alpha = 0.5$, $D_r'$ rises from $0.5$ to $1.75$ and the game stays a Prisoner's Dilemma. In a matrix game envy only makes things worse. Hughes et al. describe its role in Markov games as indirect: envious cooperators are motivated to punish defectors, an option that a $2\times2$ matrix does not contain.

`inequity_averse_game` implements this transformation, and `test_inequity_aversion_can_remove_greed` checks the guilt case.

## 10.9 Language-model agents (paper 48)

Akata et al. (2025) let large language models play finitely repeated $2\times2$ games for ten rounds, against each other, against simple strategies and against humans. GPT-4 does well in the Prisoner's Dilemma family because it is unforgiving: it never returns to cooperation after a single defection. It does poorly in coordination games such as the Battle of the Sexes, where it fails to follow an alternating pattern. Prompting it first to predict the other player's move ("social chain-of-thought") improves coordination, including with human players. The memory-one Markov-chain analysis of Chapter 09 is the natural tool for describing such agents: estimate $(p_{CC}, p_{CD}, p_{DC}, p_{DD})$ from transcripts and compute long-run payoffs and cooperation.

## Summary: algorithm to dynamics

| Learning rule | Limiting dynamics | Rest points | Section |
|---|---|---|---|
| Cross learning | replicator (in expectation) | Nash-related, as for replicator | 10.3 |
| Exponential weights, continuous | replicator, exactly | as for replicator | 10.2 |
| Multiplicative weights, discrete | replicator $+ O(\eta^2)$ | same; stability can differ | 08 |
| Boltzmann / FAQ Q-learning | replicator $+$ entropy term | logit equilibria | 10.4 |
| Regularised learning (FTRL) | choice-map dynamics | recurrent in zero-sum games | 10.5 |
| TD learning, large batches | deterministic map on policies | fixed points, cycles, chaos | 10.6 |

## Key takeaways

- Softmax is the unique maximiser of expected score plus entropy.
- Exponential learning gives exactly the replicator equation; Q-learning adds an entropy (mutation) term whose rest points are logit equilibria.
- Empirical payoff tables can be analysed with the tools of this module; Hoeffding's inequality tells you how many samples they need.
- Social preferences such as inequity aversion are payoff transformations, and their effect shows up directly in $D_g'$ and $D_r'$.

**Code.** `foundations.learning`: `softmax`, `gibbs_entropy`, `regularised_objective`, `exponential_learning_rhs`, `faq_rhs`, `inequity_averse_game`, `hoeffding_samples`. **Tests.** `tests/test_markov_learning.py`.
