# 04 · Symmetric 2x2 Games: Greed, Fear and Efficiency

**Goal.** Go through the four classes of symmetric $2\times2$ games once more, now asking two questions that dynamics alone does not answer: how much welfare is lost at equilibrium, and which equilibrium is selected when there are two.

## 4.1 Equilibria by class

Measure payoffs from $P$ in units of $R - P$. Every symmetric game with $R \gt P$ then has the form

```math
R = 1, \qquad P = 0, \qquad T = 1 + D_g', \qquad S = -D_r',
```

so the plane $(D_g', D_r')$ shows all of them. The equilibria are:

| Class | Pure equilibria | Mixed equilibrium | Stable population states |
|---|---|---|---|
| Prisoner's Dilemma ($D_g' \gt 0$, $D_r' \gt 0$) | (D, D) | none | all-D |
| Chicken ($D_g' \gt 0$, $D_r' \lt 0$) | (C, D) and (D, C) | $x^\ast$ | $x^\ast$ |
| Stag Hunt ($D_g' \lt 0$, $D_r' \gt 0$) | (C, C) and (D, D) | $x^\ast$ | all-C and all-D |
| Harmony ($D_g' \lt 0$, $D_r' \lt 0$) | (C, C) | none | all-C |

with $x^\ast = D_r'/(D_r' - D_g')$. The last column comes from the replicator dynamics (Module 01, Chapter 02). In a population without roles only symmetric equilibria can be reached. The mixed equilibrium of Chicken is one of them and is stable; the mixed equilibrium of the Stag Hunt is unstable and separates two basins.

## 4.2 Welfare

If a fraction $x$ of a well-mixed population cooperates, the mean payoff is

```math
W(x) = R\,x^2 + (S + T)\,x(1-x) + P\,(1-x)^2 .
```

In the units above, with $\kappa = S + T = 1 + D_g' - D_r'$,

```math
W(x) = x^2 + \kappa\,x(1 - x) .
```

**When is full cooperation best?** Differentiate: $W'(x) = 2x + \kappa(1 - 2x)$, so $W'(1) = 2 - \kappa$.

1. If $\kappa \le 2$, that is $D_g' - D_r' \le 1$, or in the original payoffs $2R \ge S + T$, then $W$ is largest at $x = 1$.
2. If $\kappa \gt 2$, a mixture does better. Setting $W'(x) = 0$ gives

```math
x^{\circ} = \frac{\kappa}{2(\kappa - 1)} \lt 1, \qquad W(x^{\circ}) = \frac{\kappa^2}{4(\kappa - 1)} .
```

In the second case two players who take turns, one cooperating while the other defects, earn more than two who always cooperate. Tanimoto (2015) calls this ST-reciprocity, in contrast to R-reciprocity. It occurs in two subclasses of Chicken, the Leader and Hero games, where a cooperation rate is no longer a good measure of success and the mean payoff should be reported instead.

**Worked example.** $R = 1$, $S = 0.8$, $T = 1.6$, $P = 0$. Here $\kappa = 2.4 \gt 2$, so $x^\circ = 2.4/2.8 = 6/7$ and $W(x^\circ) = 5.76/5.6 = 36/35$, slightly better than full cooperation.

## 4.3 What is lost at equilibrium

Compare the best possible welfare with the welfare at the worst stable state, still in units of $R - P$. For $\kappa \le 2$:

- **Prisoner's Dilemma.** The population ends at all-D: the loss is $1$, everything that cooperation could add.
- **Stag Hunt.** The loss is $1$ if the population starts in the wrong basin and $0$ otherwise.
- **Harmony.** No loss.
- **Chicken.** At $x^\ast$ both strategies earn the same, so $W(x^\ast)$ equals the payoff of a defector, $T x^\ast$:

```math
W(x^\ast) = (1 + D_g')\,\frac{D_r'}{D_r' - D_g'}, \qquad\text{so}\qquad \text{loss} = 1 - W(x^\ast) = \frac{D_g'\,(1 + D_r')}{D_g' - D_r'} .
```

**Worked example.** $R = 1$, $S = 0.3$, $T = 1.4$, $P = 0$: $D_g' = 0.4$, $D_r' = -0.3$. The population settles at $x^\ast = 3/7$ with $W = 1.4\cdot\tfrac37 = 0.6$. The loss is $0.4\cdot0.7/0.7 = 0.4$: forty per cent of the gains from cooperation are wasted although cooperation never disappears.

![Welfare and efficiency loss](../figures/fig02_welfare.png)

**Figure 2.** (a) Mean payoff against the cooperator fraction for one example of each class. Dots mark the stable states: all-D for the Prisoner's Dilemma and the Stag Hunt, $3/7$ for Chicken, all-C for the Stag Hunt and Harmony. (b) Welfare lost at the worst stable state over the plane of greed and fear. Below the dashed line $D_g' - D_r' = 1$ a mixture beats full cooperation.

Arefin et al. (2020, paper 11) build a general measure on exactly this comparison, the **social efficiency deficit**: average payoff at the social optimum minus average payoff at the evolutionary equilibrium. Their two Chicken formulas, for a sucker's payoff equal to the greed, are the special case $D_r' = -D_g'$ of the results above. Module 07 develops the idea.

## 4.4 Choosing between two equilibria

In the Stag Hunt both (C, C) and (D, D) are strict equilibria. Two principles compete (Harsanyi & Selten 1988):

- **Payoff dominance** picks the equilibrium that is better for everyone, here (C, C).
- **Risk dominance** picks the better reply to an opponent about whom one knows nothing. Against $(\tfrac12, \tfrac12)$, C earns $(R+S)/2$ and D earns $(T+P)/2$. So C is risk-dominant when

```math
R + S > T + P \quad\Longleftrightarrow\quad D_g' + D_r' < 0 \quad\Longleftrightarrow\quad x^\ast < \tfrac12 .
```

The last equivalence follows from $x^\ast = D_r'/(D_r' - D_g')$ with $D_g' \lt 0 \lt D_r'$: $x^\ast \lt \tfrac12$ means $2D_r' \lt D_r' - D_g'$. So **the risk-dominant strategy is the one with the larger basin of attraction**.

**Worked example.** $R = 4$, $S = 0$, $T = 3$, $P = 2$. Hunting the stag is payoff-dominant ($4 \gt 2$). But $R + S = 4 \lt 5 = T + P$, and $x^\ast = 2/3$: unless more than two thirds of the population hunt the stag, everyone ends up hunting hares.

The condition $R + S \gt T + P$ will return in several places. It decides which strategy is more abundant under aspiration dynamics (paper 39, Module 05), and it is the $N \to \infty$ limit of the comparison of fixation probabilities in finite populations (Module 06).

## 4.5 Where this appears in the literature

- **Greed and fear as axes (papers 10, 42).** Ito & Tanimoto (2018) study how mechanisms for cooperation move games through the $(D_g', D_r')$ plane. Leibo et al. (2017) place the games that emerge between trained agents on the same two axes, without the scaling by $R - P$.
- **Efficiency as the target (paper 11).** Arefin et al. (2020) argue that the gap between equilibrium and optimum, rather than the strength of the dilemma alone, tells how much a society could gain by changing the game.

## Key takeaways

- In units of $R - P$, two numbers describe every symmetric $2\times2$ game, including its welfare.
- Full cooperation maximises welfare exactly when $2R \ge S + T$, that is $D_g' - D_r' \le 1$.
- The Prisoner's Dilemma loses all gains from cooperation; Chicken loses the fraction $D_g'(1 + D_r')/(D_g' - D_r')$.
- In the Stag Hunt the risk-dominant strategy, decided by the sign of $D_g' + D_r'$, has the larger basin.

**Code.** `classical.symmetric`: `welfare`, `social_optimum`, `efficiency_loss`, `risk_dominant`, `symmetric_equilibria`. **Tests.** `test_social_optimum_matches_a_grid_search`, `test_mutual_cooperation_is_optimal_iff_two_r_at_least_s_plus_t`, `test_chicken_efficiency_formula`, `test_risk_dominance_and_basin`.
