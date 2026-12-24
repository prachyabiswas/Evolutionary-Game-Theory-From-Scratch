# 07 · Bounded Rationality and the Road to Evolution

**Goal.** See where predictions based on full rationality fail, meet two models that relax it, and connect the concepts of this module to the dynamics of the next ones.

## 7.1 Three symptoms

1. **Too many steps.** In the guessing game of Section 2.5 the equilibrium needs infinitely many rounds of elimination. People carry out one or two.
2. **Insensitivity where theory says none, sensitivity where it says none.** In a mixed equilibrium a player's odds depend only on the *opponent's* payoffs (Section 3.2). Raise one of your own payoffs, and theory says that you should not change your behaviour at all. Real players do.
3. **Coordination without convention.** In the Battle of the Sexes three equilibria exist, and nothing in the definition of equilibrium tells the players which one to play. Akata et al. (2025, paper 48) found that the largest language model they tested did not adapt to a partner who alternated between the two options, although alternating is fair and easy to follow.

## 7.2 Logit equilibrium

Suppose players choose better strategies more often, but not always. With payoffs $f_i$ and a rationality parameter $\lambda \ge 0$, let

```math
x_i = \frac{e^{\lambda f_i}}{\sum_k e^{\lambda f_k}} .
```

For $\lambda = 0$ choice is uniform; for $\lambda \to \infty$ it is a best reply. A **logit equilibrium** (McKelvey & Palfrey 1995, who call the general concept *quantal response equilibrium*) is a pair with

```math
x = \mathrm{softmax}_\lambda(A\,y), \qquad y = \mathrm{softmax}_\lambda(B^\top x) :
```

everybody replies noisily, and everybody's beliefs about the others' noisy play are correct. The derivation of softmax as the best reply with an entropy bonus is in Module 01 (Section 10.1). As $\lambda$ grows from $0$, the logit equilibria trace a path from uniform play to a Nash equilibrium.

**Worked example: the own-payoff effect.** Take Matching Pennies, but let the row player win $9$ instead of $1$ in the first cell:

```math
A = \begin{pmatrix} 9 & 0 \\ 0 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.
```

1. *Nash.* The column player is indifferent when the row player mixes $(1/2, 1/2)$: the $9$ has no effect on the row player's own behaviour. The row player is indifferent when the column player uses the first column with probability $1/10$.
2. *Logit.* At $\lambda = 0.5$ the row player chooses the high-payoff row with probability $0.83$, at $\lambda = 1$ with probability $0.89$. Only for very large $\lambda$ does this return to $1/2$: it is still $0.70$ at $\lambda = 5$ and $0.54$ at $\lambda = 30$ (Figure 4a).

The direction agrees with intuition and with experiments: people are drawn to the row with the large payoff.

![Logit equilibria and level-k reasoning](../figures/fig04_bounded_rationality.png)

**Figure 4.** (a) Logit equilibria of the asymmetric Matching Pennies game, from uniform play at $\lambda = 0$ to the Nash equilibrium (star). (b) The guessing game: the largest guess that survives $k$ rounds of elimination, and the guess of a player of level $k$ who starts from $50$.

## 7.3 Preferences beyond one's own payoff

A second correction keeps rational choice but changes what people care about. With the inequity-averse utility of Fehr & Schmidt (1999), guilt lowers the temptation $T$ and envy lowers the sucker's payoff $S$. Module 01 (Section 10.8) shows that enough guilt turns a Prisoner's Dilemma into a Stag Hunt. Hughes et al. (2018, paper 46) give this utility to reinforcement-learning agents and obtain more cooperation in dilemmas that unfold over time. The lesson for modelling is to state clearly whether an observed cooperation rate is explained by noise in choice, by social preferences, or by a mechanism such as repetition; the three make different predictions when payoffs change.

## 7.4 From reasoning to selection

Evolutionary game theory goes one step further and drops reasoning altogether. Strategies are carried by individuals, and those that do well become more common, by reproduction, imitation or learning. The concepts of this module do not disappear. Each has a counterpart in the dynamics:

| Classical concept | Dynamic counterpart | Where |
|---|---|---|
| Nash equilibrium | rest point of the replicator equation (the converse fails) | Module 04 |
| strict equilibrium | asymptotically stable state | Modules 03, 04 |
| strictly dominated strategy | goes extinct under many, not all, dynamics | Modules 04, 05 |
| choice between several equilibria | basin of attraction | Module 04 |
| risk dominance | long-run winner in small populations with noise | Module 06 |
| logit equilibrium | rest point of logit dynamics and of Boltzmann Q-learning | Modules 05, 10 |
| equilibrium of a repeated game | strategies that resist invasion | Module 07 |

The table also shows what is gained. Static theory lists the equilibria. Dynamics say whether they are reached, from where, how fast, and what happens if none of them attracts.

## 7.5 Where this appears in the literature

- **Learning rules have logit equilibria as rest points (papers 40, 41).** The survey of Bloembergen et al. (2015) shows that Q-learning with softmax exploration follows a replicator equation plus an exploration term. Its rest points are exactly the logit equilibria above, with $\lambda$ the inverse temperature. Mertikopoulos & Sandholm (2016) treat the whole family of regularised choice maps.
- **What theory should do next (paper 7).** Traulsen & Glynatsi (2023) discuss how evolutionary game theory can move closer to real behaviour. Module 11 uses their questions as a guide for projects.

## Key takeaways

- Full rationality fails in systematic ways: limited steps of reasoning, sensitivity to one's own payoffs, and coordination problems.
- Logit equilibrium keeps correct beliefs but makes choice noisy; it runs from uniform play to Nash as $\lambda$ grows.
- Each classical concept has a dynamic counterpart, and the dynamics answer questions that equilibrium analysis leaves open.

**Code.** `classical.bounded`: `logit_response`, `logit_path`, `level_k_guess`. **Tests.** `test_logit_path_runs_from_uniform_play_to_nash`, `test_logit_equilibrium_of_the_prisoners_dilemma_keeps_some_cooperation`, `test_level_k_and_elimination_converge_to_zero`.
