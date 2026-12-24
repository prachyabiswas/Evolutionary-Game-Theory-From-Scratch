# 03 · Study A: Does the Update Rule Decide What Structure Does?

**Goal.** Compare imitation, aspiration and learning under equal conditions, on a lattice and in a mixed population, over the whole plane of two-player dilemmas. Two exact results serve as tests before the map is drawn.

## 3.1 The question and what is known

"Networks promote cooperation" is usually shown for players who imitate successful neighbours. Traulsen & Glynatsi (2023, paper 7) point out how many ways there are to set up such a model, down to the exact manner in which individuals copy others. Do the conclusions survive a change of the rule?

- Roca, Cuesta & Sánchez (2009) simulated several imitation rules on lattices and random networks. The effect of structure depends strongly on the rule. In Stag Hunts it helps cooperators under all of them. In the Prisoner's Dilemma the help practically disappears for every rule except the deterministic one that copies the best neighbour. Lattices without triangles, such as ours, show the weakest effects.
- Du, Wu & Wang (2015) studied aspiration dynamics on regular graphs under weak selection. The favoured strategy, the one with more than half of the players, is the same as in a mixed population. In the small examples that they simulated this also held for strong selection. For well-mixed finite populations the rule was analysed by Du et al. (2014, paper 39; Module 05).
- Bloembergen et al. (2015, paper 40) relate learning rules to evolutionary dynamics in mixed populations (Module 10).
- Amaral & Javarone (2018) mixed imitators with players who use the logit rule on one lattice, and found less cooperation in some mixtures than in the pure populations.

We did not find a comparison of the three families with the same payoffs, the same noise and the same measure from weak to strong selection. Our search was limited, so this is a statement about our knowledge and not about the literature.

## 3.2 The model sheet

| Item | Choice |
|---|---|
| Game | $R=1$, $P=0$, $T=1+D_g'$, $S=-D_r'$, both strengths from $-1$ to $1$ |
| Meetings | four co-players; payoff is the average over them |
| Lattice | $50\times50$ sites, the co-players are the four neighbours |
| Mixed population | the four co-players, and the role model of an imitator, are drawn anew for every update |
| Time | 2000 sweeps, average over the last 500 |
| Start | half of the players cooperate, at random places |

Both versions use *four* co-players. The only difference is whether they stay the same. This is the fair control of Section 1.8.

Let $\pi$ be the payoff of the chosen player and $K$ the noise.

| Rule | Decision | What the player must know |
|---|---|---|
| Imitation | copy a random neighbour $y$ with probability $1/(1+e^{-(\pi_y-\pi)/K})$ | payoff and strategy of another player |
| Aspiration | switch with probability $1/(1+e^{-(A-\pi)/K})$, with the level $A=\frac12$ | only the own payoff |
| Softmax learning | cooperate with probability $1/(1+e^{-(\pi_C-\pi_D)/K})$ | what both strategies would earn against the present co-players |

The last two are **self-referential**: nobody looks at the success of others.

**The mixed population in equations.** Let $x$ be the share of cooperators and $w_k(x)=\binom4k x^k(1-x)^{4-k}$ the probability of $k$ cooperators among the co-players. With $\ell(z)=1/(1+e^{-z/K})$ and $\pi_s(k)$ for the average payoff of strategy $s$,

$$
\begin{aligned}
\text{aspiration:}\quad \dot x &= (1-x)\sum_k w_k\thinspace\ell(A-\pi_D(k)) - x\sum_k w_k\thinspace\ell(A-\pi_C(k)),\\
\text{learning:}\quad \dot x &= \sum_k w_k\thinspace\ell(\pi_C(k)-\pi_D(k)) - x,\\
\text{imitation:}\quad \dot x &= x(1-x)\sum_{k,m} w_k w_m\thinspace\left[\ell(\pi_C(k)-\pi_D(m))-\ell(\pi_D(m)-\pi_C(k))\right].
\end{aligned}
$$

Simulations of the mixed population agree with these equations to three digits.

## 3.3 First check: strong noise

Expand the logistic function for large $K$: $\ell(z)\approx\frac12+\frac z{4K}$.

*Aspiration.* The two switching rates are $q_s\approx\frac12+\frac{A-\pi_s}{4K}$. In equilibrium $x=q_D/(q_C+q_D)\approx\frac12+\frac{q_D-q_C}{2}=\frac12+\frac{\pi_C-\pi_D}{8K}$. The payoffs have to be evaluated for $K\to\infty$, where strategies are random and half of the co-players cooperate: $\pi_C-\pi_D=\frac{R+S-T-P}{2}=-\frac{D_g'+D_r'}{2}$. For learning the same steps give a factor $4K$ instead of $8K$. Hence

$$
x_{\text{aspiration}}\approx\frac12-\frac{D_g'+D_r'}{16K},
\qquad
x_{\text{learning}}\approx\frac12-\frac{D_g'+D_r'}{8K} .
$$

The aspiration level has dropped out, as in paper 39.

**Why the graph does not appear.** Without payoffs both rules toss a coin, so the strategies of neighbours are independent on *any* graph. To first order, the probability of cooperation at a node follows from the balance of its two switching rates, averaged over this independent state, and the averages contain only the mean payoffs. The argument needs neither equal degrees nor an approximation, as long as payoffs are averages over neighbours. (Du, Wu & Wang used pair approximation for regular graphs and simulations for irregular ones.) Exact Markov chains confirm it: for $D_g'=0.4$, $D_r'=0.8$ and $K=100$ the hub and the leaves of a star, the nodes of a ring and those of a complete graph with six players all cooperate with probability $0.49925$, the value of the formula.

Imitation is different. Even without payoffs copying makes neighbours alike, and the first effect of the payoffs acts on a population that is already clustered. That is the source of rules such as $b/c\gt k$ (Module 08).

| $D_g'=D_r'=0.5$, $K=3$ | Formula | Lattice | Mixed |
|---|---|---|---|
| Aspiration | $0.4792$ | $0.4792$ | $0.4794$ |
| Softmax learning | $0.4583$ | $0.4582$ | $0.4584$ |

## 3.4 Second check: a magnet

Take the pure coordination game $D_g'=-d$, $D_r'=d$. If $k$ of the four neighbours cooperate, the learner compares

$$
\pi_C-\pi_D = d\thinspace\frac k4 - d\left(1-\frac k4\right) = \frac d4\left(k-(4-k)\right).
$$

Write $s_j=+1$ for a cooperating and $-1$ for a defecting neighbour. Then $k-(4-k)=\sum_j s_j$, and the learner cooperates with probability

$$
\frac{1}{1+e^{-2J\sum_j s_j}},
\qquad
J=\frac{d}{8K} .
$$

This is exactly the heat-bath dynamics of the **Ising model**, the standard model of a magnet, with coupling $J$. (Blume 1993 introduced this connection into game theory.) On the infinite square lattice its order is known exactly (Yang 1952). For $\sinh2J\gt1$ the majority has the share

$$
\frac12\left[1+\left(1-\frac{1}{\sinh^{4}2J}\right)^{1/8}\right],
$$

and for weaker coupling both strategies are equally common. The threshold $\sinh 2J=1$ means $d_c=4K\ln(1+\sqrt2)=3.53K$.

In the mixed population we linearise the equation for learning at $x=\frac12$. The derivative of $w_k$ there is $\frac{1}{16}\binom4k(4k-8)$, and the state $x=\frac12$ loses stability when

$$
\frac12\tanh\frac{d}{2K}+\tanh\frac{d}{4K}=1,
\qquad\text{that is}\qquad d=2.59K .
$$

| $d$ at $K=0.1$ | 0.30 | 0.375 | 0.40 | 0.50 | 0.60 |
|---|---|---|---|---|---|
| exact, lattice | 0.5 | 0.9241 | 0.9557 | 0.9898 | 0.9969 |
| simulation, lattice $100\times100$ | 0.505 | 0.9253 | 0.9561 | 0.9898 | 0.9969 |
| mixed population | 0.847 | 0.953 | 0.967 | 0.991 | 0.997 |

The program passes the test (Figure 3h). And the check has a message of its own: between $d=0.26$ and $0.35$ a mixed population agrees on one convention, while learners on a lattice remain divided. Fixed neighbourhoods make a *common* choice harder, because the regions on both sides of a border confirm their own convention.

## 3.5 The map

![Three update rules on a lattice and in a mixed population](../figures/fig03_rules.png)

**Figure 3.** (a–c) Share of cooperators on the lattice for three update rules ($K=0.1$). Upper right quadrant: Prisoner's Dilemma; lower right: Chicken; upper left: Stag Hunt; lower left: Harmony. (d–f) Difference between lattice and mixed population. (g) Mean absolute difference over the plane for four noise levels. (h) Test of the learning rule against the exact solution of Section 3.4.

Averages over the quadrants at $K=0.1$, mixed population → lattice:

| Dilemma | Imitation | Aspiration | Softmax learning |
|---|---|---|---|
| Prisoner's Dilemma | 0.00 → 0.00 | 0.36 → 0.32 | 0.04 → 0.04 |
| Chicken | 0.50 → 0.40 | 0.65 → 0.50 | 0.50 → 0.50 |
| Stag Hunt | 0.50 → 0.66 | 0.63 → 0.75 | 0.50 → 0.49 |
| Harmony | 1.00 → 1.00 | 0.95 → 0.96 | 0.96 → 0.96 |

1. **In the Prisoner's Dilemma none of the rules profits from the lattice** on this grid. Imitators keep a narrow window near the origin: for $D_r'=0$ cooperators survive up to $D_g'\approx0.07$. It falls between the grid points. Aspiration players cooperate *less* on the lattice.
2. **Imitation and aspiration share a pattern.** Both gain in the Stag Hunt and lose in Chicken, by similar amounts. For imitation this is the result of Roca et al.; for aspiration it appears only at low noise. The change concerns *how many* players cooperate, and rarely which strategy has the majority: the majority differs between lattice and mixed population at 11 of 441 points for aspiration, all of them in the Chicken quadrant, at 18 points for imitation and at none for learning. In this sense the criterion of Du, Wu & Wang survives strong selection almost everywhere.
3. **Softmax learning does not see the lattice.** The differences on the diagonal in Figure 3f are ties, in which the lattice picks one of two equal conventions at random. In parts of the Chicken quadrant there are deviations of about $0.1$ in both directions, where cooperators and defectors arrange themselves like a chessboard; they cancel in the mean.

**The role of noise** (Figure 3g; mean absolute effect on a coarser grid):

| $K$ | 0.03 | 0.1 | 0.3 | 1 |
|---|---|---|---|---|
| Imitation | 0.067 | 0.060 | 0.055 | 0.066 |
| Aspiration | 0.100 | 0.077 | 0.022 | 0.003 |
| Softmax learning | 0.031 | 0.027 | 0.003 | 0.001 |

For strong noise only imitation is left, as Section 3.3 predicts. For weak noise aspiration is the rule with the *largest* effect.

## 3.6 Why aspiration behaves like imitation when noise is small

Take the Stag Hunt with $D_g'=-0.5$ and $D_r'=0.4$, where the lattice raises cooperation under aspiration from $0.60$ to $0.93$. The probability to give up the present strategy at $K=0.1$ is:

| Cooperating neighbours | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| a cooperator switches | 1.00 | 1.00 | 0.88 | 0.18 | 0.01 |
| a defector switches | 0.99 | 0.98 | 0.92 | 0.78 | 0.50 |

A cooperator inside a cluster is satisfied and stays. A defector is never satisfied, wherever he is, and keeps trying. So clusters of cooperators are traps: players enter by chance and remain. In the mixed population the co-players change all the time, a satisfied cooperator soon meets three defectors, and the trap opens again. Win–stay, lose–shift in space produces clusters *without any copying*.

Softmax learners have no such memory of success. They respond to the neighbourhood of the moment, and the border between the two conventions lies where both strategies are equally good against a half-and-half neighbourhood, $D_r'=-D_g'$, with or without a lattice.

## 3.7 Which rule remembers its start?

We repeated one Stag Hunt ($D_g'=-0.5$, $D_r'=0.3$, mixed equilibrium at $37.5$% cooperators) from different starts:

| | Imitation, start 10%, 30%, 50% | Aspiration, any start | Softmax, any start |
|---|---|---|---|
| Mixed population | 0, 0, 1 | 0.64 | 0.99 |
| Lattice | 1, 1, 1 | 0.96 | 0.99 |

In a mixed population of imitators history decides. On the lattice a few clusters are enough, and the start is forgotten. The noisy self-referential rules forget it in both cases. A study that reports one starting condition would describe the imitators incompletely.

## 3.8 What we may conclude

- The sentence "structure promotes cooperation" is about *imitation* and about *coordination problems*. With another rule or in another quadrant it can be wrong.
- In the largest experiment with people on fixed networks, cooperation in the Prisoner's Dilemma was about the same as in unstructured populations (Gracia-Lázaro et al. 2012, paper 14; Module 08, Section 5.5). All three rules agree with this in most of the quadrant, so the level of cooperation cannot decide between them. (Another finding can: the participants responded to what their neighbours did, not to what they earned.) The three rules differ in Stag Hunts and in Chicken, and there an experiment would be informative.

**Limits of this study.** One lattice without triangles; one aspiration level; $50\times50$ sites and one run per point, enough for a map but not for precise thresholds; and the same number $K$ does not mean the same amount of randomness for three different formulas, which is why we varied it.

**Next steps**, from easy to hard: (1) lattices with triangles, where imitation is known to profit more; (2) aspiration levels that adapt to experience (Module 05); (3) populations in which the rules compete with each other; (4) the group games of Module 09; (5) a fit of the three rules to published records of human decisions.

## Key takeaways

- Self-referential rules ignore the graph when noise is strong, whatever the graph. The reason is simple: without payoffs, neighbours are independent.
- Softmax learning in a coordination game on a square lattice is the Ising model. Its exact solution is a perfect test for the program.
- At low noise aspiration reacts to a lattice like imitation, because satisfied players stay in clusters. Softmax learning does not react.
- In the Prisoner's Dilemma quadrant none of the three rules gained from this lattice.

**Code.** `rules.cooperation`, `rules.plane`, `rules.mixed_state`, `rules.weak_selection`, `rules.exact_shares`, `rules.ising_share` in `src/projects/`. **Tests.** The Ising solution, the strong-noise formulas on the lattice, in the mixed population and, with exact Markov chains, on irregular graphs, and two points of the imitation map.
