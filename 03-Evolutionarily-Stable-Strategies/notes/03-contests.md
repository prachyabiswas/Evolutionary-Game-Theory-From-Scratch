# 03 · Contests: Hawk–Dove, Ownership and Attrition

**Goal.** Solve the game that started the field, show why a mixed strategy can be stable, and see how a harmless convention removes the need to fight.

## 3.1 The Hawk–Dove game

Two individuals compete for a resource worth $V$. A **Hawk** fights until it wins or is injured; an injury costs $C$. A **Dove** displays, but retreats if attacked.

| | Hawk | Dove |
|---|---|---|
| **Hawk** | $(V - C)/2$ | $V$ |
| **Dove** | $0$ | $V/2$ |

If $V \ge C$, Hawk is dominant (weakly at $V = C$). The interesting case is $V \lt C$. Then neither pure strategy is stable: among Hawks a Dove does better ($0 \gt (V-C)/2$), and among Doves a Hawk does better ($V \gt V/2$).

**Step 1: the mixed equilibrium.** Hawk and Dove earn the same when the opponent is a Hawk with probability $h$ and

```math
\frac{V - C}{2}\,h + V(1 - h) = \frac V2(1 - h) \quad\Longrightarrow\quad h^\ast = \frac VC .
```

**Step 2: stability.** Let $p$ play Hawk with probability $V/C$ and let $q$ be any strategy with Hawk probability $h$. All strategies earn the same against $p$, so the first ESS condition holds with equality and the second decides:

```math
u(p, q) - u(q, q) = \Bigl(\frac VC - h\Bigr)\Bigl[\underbrace{\tfrac{V-C}{2}h + V(1-h)}_{\text{Hawk against } q} - \underbrace{\tfrac V2(1-h)}_{\text{Dove against } q}\Bigr] = \Bigl(\frac VC - h\Bigr)\cdot\frac{V - Ch}{2} = \frac C2\Bigl(\frac VC - h\Bigr)^2 .
```

This is positive for every $h \ne V/C$. So **$p = V/C$ is an ESS**, and the unique one.

**Worked example.** $V = 2$, $C = 3$: two thirds of all actions are Hawk. The average payoff is $\tfrac V2(1 - \tfrac VC) = \tfrac13$, only a third of the $V/2 = 1$ that a population of Doves would enjoy. Evolution settles at a state that is stable, not one that is good.

**In the language of dilemma strength.** Call Dove "cooperate" and Hawk "defect". Then $R = V/2$, $S = 0$, $T = V$, $P = (V - C)/2$, so

```math
D_g' = \frac{T - R}{R - P} = \frac VC, \qquad D_r' = \frac{P - S}{R - P} = \frac VC - 1, \qquad D_g' - D_r' = 1 .
```

Every Hawk–Dove game lies on a single line in the plane of greed and fear: the dashed line of Figure 2 in Module 02, where full cooperation is only just the social optimum. The efficiency loss of Module 02 becomes $D_g'(1 + D_r')/(D_g' - D_r') = (V/C)^2$, in units of $R - P = C/2$.

## 3.2 One mixing type or two pure types?

$h^\ast = V/C$ can mean that every individual plays Hawk with probability $V/C$, or that a share $V/C$ of the population are Hawks for life. Both populations have the same payoffs. They differ in how they respond to disturbances:

- In a **polymorphic** population the shares themselves are the state. If there are too many Hawks, Hawks do worse and their share falls back.
- In a **monomorphic** population of mixers, a mutant with a different $h$ is at a disadvantage only in proportion to $\varepsilon(h - h^\ast)^2$, which is tiny. In finite populations such mutants drift (Module 06).

With only two pure strategies the static conditions are the same in both cases. With three or more, a mixture of pure types can be dynamically stable without being an ESS (Module 04).

## 3.3 Ownership settles the matter

Real contests are rarely symmetric. Often one individual was there first. Suppose everybody can see who is the owner and who the intruder, and each contestant is the owner half of the time. The strategy **Bourgeois** plays Hawk as owner and Dove as intruder. Averaging the payoffs over the two roles:

| | Hawk | Dove | Bourgeois |
|---|---|---|---|
| **Hawk** | $(V-C)/2$ | $V$ | $(3V - C)/4$ |
| **Dove** | $0$ | $V/2$ | $V/4$ |
| **Bourgeois** | $(V-C)/4$ | $3V/4$ | $V/2$ |

*Example of one entry.* Hawk against Bourgeois: half of the time Hawk is the intruder and meets an owner who fights, $(V-C)/2$; half of the time Hawk is the owner and the other retreats, $V$. The average is $(3V - C)/4$.

Among Bourgeois players, Bourgeois earns $V/2$, a Dove $V/4$ and a Hawk $(3V - C)/4$, which is below $V/2$ exactly when $V \lt C$. So for costly fights **Bourgeois is a strict equilibrium and hence an ESS**, and it is the only one of this three-strategy game (Figure 2a). The Hawk–Dove mixture, stable without the label, can now be invaded.

The label has nothing to do with the value of the resource or the strength of the contestants. Two Bourgeois players never fight, because their expectations agree: the average payoff rises to $V/2$, the maximum. The opposite convention, "intruder wins", would work equally well in this game. An arbitrary asymmetry that everybody sees can solve a conflict that symmetric players cannot.

![Ownership and the war of attrition](../figures/fig02_contests.png)

**Figure 2.** (a) Replicator dynamics with Hawk, Dove and Bourgeois for $V = 2$, $C = 3$. All interior orbits end at Bourgeois (filled). The mixture of Hawks and Doves (open circle on the lower edge) is no longer stable. (b) War of attrition with $V = 4$: expected payoff of waiting time $t$ against rivals whose waiting times are exponential with mean $V/2$, $V$ or $2V$. Only for mean $V$ is every waiting time equally good.

## 3.4 The war of attrition

Suppose both contestants just wait, at a cost of 1 per unit of time, and the one who waits longer gets $V$. Both pay for the time until the loser leaves.

**No fixed waiting time is stable.** If everybody waits exactly $T$, a mutant that waits slightly longer wins every contest.

**The equilibrium distribution.** Let waiting times be random with density $p$ and let $Q(t) = \int_t^\infty p(s)\thinspace ds$ be the probability that a rival waits longer than $t$. Waiting $t$ yields

```math
E(t) = \int_0^t (V - s)\,p(s)\,ds - t\,Q(t) .
```

In equilibrium every waiting time must give the same payoff, so $E'(t) = 0$:

```math
(V - t)\,p(t) - Q(t) + t\,p(t) = V\,p(t) - Q(t) = 0 .
```

Since $p = -Q'$, this is $Q' = -Q/V$, and

```math
Q(t) = e^{-t/V}, \qquad p(t) = \frac1V e^{-t/V} .
```

Waiting times are **exponentially distributed with mean $V$**. The expected payoff is $E(0) = 0$: on average the contestants waste as much as the prize is worth. Bishop & Cannings (1978) showed that this strategy is evolutionarily stable. An exponential distribution has no memory, so watching a rival for a while tells you nothing about how much longer it will stay. An individual that could not hide its intentions would do worse.

## 3.5 Where this appears in the literature

- **Conventions and language models (paper 48).** The Battle of the Sexes has the same structure as Hawk–Dove: two pure equilibria in which the players act differently. People solve it by taking turns. Akata et al. (2025) found that GPT-4 could predict an alternating partner correctly but did not act on it. Asking the model to predict the other player's move before choosing its own improved coordination. A convention needs more than the ability to recognise it.
- **Asymmetries as a modelling choice (paper 17).** McAvoy & Hauert (2015) distinguish asymmetries that come from the players themselves from those that come from their location. They study how each kind changes evolutionary dynamics, on networks too.
- **The same game under other names.** Hawk–Dove, Chicken and Snowdrift are one class ($D_g' \gt 0 \gt D_r'$). The Snowdrift version returns in Module 08, where a spatial population can end up with fewer cooperators than a well-mixed one (Hauert & Doebeli 2004).

## Key takeaways

- For $V \lt C$ the ESS of the Hawk–Dove game plays Hawk with probability $V/C$; the proof is the identity $u(p,q) - u(q,q) = \tfrac C2(V/C - h)^2$.
- All Hawk–Dove games satisfy $D_g' - D_r' = 1$, and evolution wastes the fraction $(V/C)^2$ of $R - P$.
- A visible but arbitrary asymmetry turns a wasteful mixture into an efficient strict equilibrium.
- In the war of attrition the stable waiting time is exponential with mean $V$, and the expected gain is zero.

**Code.** `ess.hawkdove`: `hawk_dove`, `hawk_dove_bourgeois`, `hawk_share`, `attrition_payoff`. **Tests.** `test_hawk_dove_ess`, `test_hawk_dove_identity`, `test_hawk_dove_lies_on_the_line_dg_minus_dr_equal_one`, `test_bourgeois_is_the_only_ess_when_fights_are_costly`, `test_war_of_attrition_equilibrium_makes_everyone_indifferent`.
