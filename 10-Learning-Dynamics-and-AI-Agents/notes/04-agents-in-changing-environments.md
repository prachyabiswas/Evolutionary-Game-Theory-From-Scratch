# 04 · Agents in Changing Environments

**Goal.** Let the actions change the situation in which the agents meet next. Derive the deterministic limit of temporal-difference learning, reproduce published examples, and test how far real, noisy learners follow it.

## 4.1 Markov games

A **Markov game** (also: stochastic game) has a set of states $s$, and in every state the agents choose actions $a = (a^1, \dots, a^N)$. Agent $i$ receives $R^i(s, a)$, and the next state $s'$ occurs with probability $T(s, a, s')$. Module 07, Chapter 06, used such games with a resource that prospers or decays (paper 25). There, strategies spread by imitation. Here, every agent learns alone.

A **policy** $X^i(s, a)$ is the probability that agent $i$ chooses $a$ in state $s$. Future rewards are discounted by $\gamma$. We normalise returns by $1 - \gamma$, so that values have the scale of one reward.

**Values.** Fix all policies. Agent $i$ then faces a Markov chain with mean reward vector $r$ and transition matrix $M$, both averaged over all actions. The value of a state is the reward now plus the discounted value of the next state:

```math
V = (1 - \gamma)\thinspace r + \gamma\thinspace MV \qquad\Longrightarrow\qquad V = (1 - \gamma)\thinspace(\mathbf 1 - \gamma M)^{-1}r .
```

The value of using $a$ once in state $s$ and following the policy afterwards is

```math
Q(s, a) = (1 - \gamma)\thinspace\langle R\rangle(s, a) + \gamma\sum_{s'}\langle T\rangle(s, a, s')\thinspace V(s') ,
```

where the brackets are averages over the other agents' policies.

## 4.2 From noisy learning to a deterministic map (paper 47)

A temporal-difference learner corrects its estimates after every step by the error

```math
\mathrm{TD}(s, a) = (1 - \gamma)R + \gamma\thinspace(\text{estimate of the next state}) - (\text{estimate of the present state}) ,
```

and chooses by softmax with intensity $\beta$: $X(s, a) \propto e^{\beta\tilde Q(s, a)}$. Barfuss, Donges & Kurths (2019, paper 47) separate two time scales. The agents act $K$ times with fixed policies, average the errors, and only then update. For $K \to \infty$ averages replace samples, and the policies follow a deterministic map:

```math
\boxed{\;X'(s, a) = \frac{X(s, a)\thinspace e^{\alpha\beta\thinspace\mathrm{TD}(s, a)}}{\sum_bX(s, b)\thinspace e^{\alpha\beta\thinspace\mathrm{TD}(s, b)}}\;}
```

*Why?* The update $\tilde Q' = \tilde Q + \alpha\thinspace\mathrm{TD}$ multiplies the softmax weights by $e^{\alpha\beta\mathrm{TD}}$. Terms of $\mathrm{TD}$ that are the same for all actions cancel in the normalisation. The three standard algorithms differ in two entries:

| Algorithm | Next state is valued by | Present state is valued by |
|---|---|---|
| Q-learning | the best action, $\max_bQ(s', b)$ | $\frac{1}{\beta}\ln X(s, a)$ |
| SARSA | the action really taken, on average $V(s')$ | $\frac{1}{\beta}\ln X(s, a)$ |
| actor-critic | $V(s')$ | a separate estimate, the same for all actions: cancels |

The entry $\frac{1}{\beta}\ln X$ comes from inverting the softmax. It pulls the policy back to the uniform one, a **built-in exploration**. The actor-critic learner lacks it.

**One state.** With a single state the future is the same for all actions and drops out. With $f$ the mean payoffs of the actions, the map becomes

```math
\text{SARSA and Q-learning: }\ x_i' \propto x_i^{1 - \alpha}\thinspace e^{\alpha\beta(1 - \gamma)f_i}, \qquad \text{actor-critic: }\ x_i' \propto x_i\thinspace e^{\alpha\beta(1 - \gamma)f_i} .
```

- The actor-critic learner is **Hedge** with $\eta = \alpha\beta(1 - \gamma)$, so everything in Chapter 02 applies: outward drift in zero-sum games, chaos at high rates.
- SARSA and Q-learning are the discrete version of the Q-learning dynamics of Chapter 03. They rest at the logit equilibrium $x_i \propto e^{\beta(1 - \gamma)f_i}$.

Note the factor $1 - \gamma$: patient learners react more weakly to the reward of the moment. When results for different $\gamma$ are compared, part of the difference is only this change of the effective intensity.

## 4.3 Two-state Matching Pennies: rest, cycles and chaos

In the first example of paper 47 a keeper and a kicker play Matching Pennies and sometimes change roles. The first player alone controls the change. Uniform play earns both players $0.5$ per round. We rebuilt the environment and used the published parameters: intensity $\beta = 5$ and a start at $0.01$ and $0.3$ for player 1, $0.99$ and $0.4$ for player 2 (probabilities of the first action in the two states).

| Learner | $\gamma$ | $\alpha$ | Paper 47 | Our computation |
|---|---|---|---|---|
| Q, SARSA | 0.1 | 0.02 | rest at uniform play after about 600 steps, reward 0.5 | 590 and 591 steps, reward 0.500 |
| Q, SARSA | 0.1 | 0.8 | periodic orbit of four points | four points, mean rewards $0.42$ and $0.58$ |
| Q, SARSA | 0.9 | 0.02 and 0.8 | rest, much faster for the high rate | 508 and 516 steps, 12 steps |
| actor-critic | 0.1 | 0.02 | appears chaotic | largest exponent positive, $5\times10^{-4}$ per step |
| actor-critic | 0.1 | 0.8 | rests at rewards 1 and 0 | the same state after 63 steps, but see below |

The **Lyapunov exponent** is the mean logarithmic growth of a tiny difference between two learners. A positive value means sensitive dependence on the start. For Q-learning and SARSA it is negative in all these cases.

**A closer look at the last row.** The paper describes a trap: player 1 always chooses the first action in state 1, which leads to state 2, and there it wins every round. The authors note that the learning signal of player 2 points away from this state, and explain the standstill by a probability that has become exactly 1. We iterate the logarithms of the probabilities instead of the probabilities. Then no probability is ever 1. The same criterion, a change of less than $10^{-6}$ in a step, stops our run after 63 steps in the same state. **If we let it go on, the learners leave the corner again**, visit other corners, and the reward of player 1 averages $0.50$ over the next 19,000 steps (Figure 4b).

The example teaches three habits. Store log-probabilities. Do not take a small change per step as proof of a rest point: near a corner everything is slow. And check a suspected rest point by a small push. We return to it in Module 11, which collects our reproductions.

![Learners in environments with two states](../figures/fig04_states.png)

**Figure 4.** (a) Mean reward of player 1 in two-state Matching Pennies for slow learners. (b) The actor-critic run with $\alpha = 0.8$: a stopping rule ends it in a corner that the learners would leave again. (c) Two-state Prisoner's Dilemma: learned reward against the discount factor for an equal and a slightly unequal start. (d) Distance between learners with $K$ interactions per update and the deterministic limit.

## 4.4 Two-state Prisoner's Dilemma: taking turns

In the second example both states are dilemmas: $(R, S, T, P) = (3, 0, 10, 2)$ in state 1 and $(4, 0, 10, 1)$ in state 2. If both players choose the same action, the state changes with probability $0.1$, otherwise with probability $0.9$. Mutual cooperation earns $3.5$ on average, mutual defection $1.5$. But $T + S \gt 2R$ in both states, so **taking turns** is better: player 1 defects in state 1 and cooperates in state 2, player 2 does the opposite, and both earn $5$.

**When is taking turns an equilibrium?** Let $H$ and $L$ be the values of the state in which a player exploits and of the one in which it is exploited.

1. $H = 10(1 - \gamma) + \gamma(0.9L + 0.1H)$ and $L = 0 + \gamma(0.9H + 0.1L)$. Subtract: $H - L = \dfrac{10(1 - \gamma)}{1 + 0.8\gamma}$.
2. An exploited player who defects instead gets $P$ now and keeps the bad state with probability $0.9$. This does not pay if $0.8\thinspace\gamma(H - L) \ge (1 - \gamma)P$.
3. Insert: $8\gamma \ge P\thinspace(1 + 0.8\gamma)$, so $\gamma \ge \dfrac{P}{8 - 0.8P}$. The state with $P = 2$ is the critical one: $\gamma \ge 0.3125$.

Do learners find this equilibrium? Figure 4c shows what they reach from two starts.

- From identical policies they always stay identical, and identical players cannot take turns. They end near mutual defection for every $\gamma$.
- From $0.51$ and $0.49$ the small difference grows if $\gamma$ is large enough. SARSA learners start to take turns between $\gamma = 0.40$ and $0.45$, actor-critic learners only between $0.62$ and $0.64$, long after the equilibrium has appeared.

For $\gamma = 0.45$ the SARSA learners earn $4.77$ and $4.69$. This fits the paper, which reports rewards of almost 5 for them. The state serves as a **coordination device**: it tells the players whose turn it is. Symmetric agents need such an outside signal, or some randomness, to behave differently.

## 4.5 How good is the limit?

Paper 47 leaves the comparison with real, stochastic learners to future work. We simulated agents that act $K$ times between updates. In the regime where the limit comes to rest, the distance to it falls like $1/\sqrt K$, and it is smaller for slower learning (Figure 4d):

| $K$ | 30 | 100 | 300 | 1000 |
|---|---|---|---|---|
| distance, $\alpha = 0.2$ | 0.012 | 0.006 | 0.004 | 0.002 |

That is the law of large numbers, and it parallels Module 06, where a finite population follows the replicator equation with an error of order $1/\sqrt N$. When there are several attractors, a much smaller number of interactions can already decide which one is reached. Then the limit tells us what is possible, not what will happen. Section 5.6 shows a case in which the noise is the most interesting part.

## Key takeaways

- With long batches temporal-difference learning becomes a deterministic map of the policies: replicator-like growth by the factor $e^{\alpha\beta\mathrm{TD}}$.
- Q-learning and SARSA contain an exploration term and come to rest; actor-critic learners are Hedge in disguise and can cycle or be chaotic.
- We reproduce the published regimes. One reported rest point is left again if the run is continued with exact arithmetic.
- States can coordinate agents: taking turns beats mutual cooperation when $T + S \gt 2R$, but learners need a difference between them to discover it.
- Noisy learners deviate from the limit by about $1/\sqrt K$ as long as there is only one attractor.

**Code.** `learners.temporal`: `MarkovGame`, `td_error`, `learn`, `separation_rate`, `batch_learners`, `one_state`, `two_state_matching_pennies`, `two_state_prisoners_dilemma`. **Tests.** `tests/test_learners.py`.
