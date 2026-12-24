# 03 · Universal scaling of the dilemma strength

**Goal.** Understand why greed and fear must be divided by $R - P$, prove it for all mechanisms at once, and use the scaled numbers to translate between the parametrisations found in the literature.

## 3.1 A puzzle

Without any mechanism two numbers describe a game completely: $D_g = T - R$ and $D_r = P - S$ (Module 04). Take two Prisoner's Dilemmas with equal $D_g = 0.3$ and $D_r = 0.3$,

- game 1: $(R, S, T, P) = (1, -0.3, 1.3, 0)$,
- game 2: $(R, S, T, P) = (3, -0.3, 3.3, 0)$.

In a well-mixed population they behave identically. Now let the players meet repeatedly. Reciprocity is stable against defection if

$$
\frac{R}{1 - w} \gt T + \frac{wP}{1-w} \quad \Longleftrightarrow \quad w \gt \frac{T - R}{T - P} = \frac{D_g}{D_g + (R - P)} .
$$

Game 1 needs $w \gt 0.23$ and game 2 only $w \gt 0.09$. **Equal $D_g$ and $D_r$ no longer mean equal difficulty.** Cooperation in game 2 creates a larger surplus, and mechanisms work with that surplus.

![Which number measures the strength of a dilemma, and the social efficiency deficit](../figures/fig02_scaling_and_deficit.png)

**Figure 2.** (a) Critical continuation probability against the gain from cooperation. For a fixed difference $T - R$ (solid) it varies; for a fixed ratio $(T-R)/(R-P)$ (dashed) it is constant. (b, c) The social efficiency deficit, Chapter 04.

## 3.2 The solution

Divide by the gain from cooperation:

$$
D_g' = \frac{T - R}{R - P}, \qquad D_r' = \frac{P - S}{R - P} .
$$

The threshold becomes $w \gt \frac{D_g'}{1 + D_g'}$, a function of one scaled number. This is the proposal of Wang et al. (2015, paper 9). According to its abstract, which is all that we could consult, the paper proves for the five mechanisms in an infinite well-mixed population that the conditions for an ESS and the interior equilibria depend only on the two scaled parameters, shows a similar result for fixation probabilities in finite populations, and finds by simulation that the scaling works on spatial networks too, with the exception of highly heterogeneous ones.

## 3.3 Why it works: a short proof

The result does not depend on the details of the five mechanisms. We give an argument that covers all of them, and any other of the same kind.

**Claim.** Let a mechanism replace the payoff matrix $A$ by a matrix $L(A)$, where $L$ is linear and turns constant matrices into constant matrices. Then the evolutionary outcome under the mechanism depends on the game only through $D_g'$ and $D_r'$.

*Proof.* Every game can be written as

$$
A = P \cdot \mathbf{1} + (R - P) \cdot A_0, \qquad A_0 = \text{the game with } (R, S, T, P) = (1, \thinspace -D_r', \thinspace 1 + D_g', \thinspace 0),
$$

where $\mathbf 1$ is the matrix of ones. By linearity $L(A) = P \cdot L(\mathbf 1) + (R-P) L(A_0)$. The first term is a constant matrix, which changes nothing in the replicator equation. The factor $R - P \gt 0$ only changes the speed. What is left is $L(A_0)$, which depends on $D_g'$ and $D_r'$ alone. $\square$

All rows of the matrix table in Chapter 02 are linear in $(R, S, T, P)$ and give a constant matrix when all payoffs are equal, so the claim applies. (For direct reciprocity a constant payoff per round gives the constant total $1/(1-w)$ in each entry.) Inequity aversion is covered as well. Jusup et al. (2022, paper 6) express the same idea in words: the affine transformation preserves the assortment that the mechanisms create.

## 3.4 Finite populations and noise

In a finite population the *speed* matters too, because selection competes with chance. In the Fermi rule payoffs appear as $\beta (\pi_A - \pi_B)$, and by the decomposition above this is $\beta (R - P)$ times a difference of the normalised game $A_0$. So the outcome depends on three numbers:

$$
D_g', \qquad D_r', \qquad \beta' = \beta (R - P) = \frac{R-P}{K} .
$$

**Consequence for simulations.** Two studies of "the same" dilemma strength with noise $K = 0.1$ are comparable only if they use the same $R - P$. With $R = 1$, $P = 0$ this is automatic; in the donation game with $b = 5$, $c = 1$ it is not, since $R - P = 4$.

## 3.5 A dictionary of parametrisations

| Game in the literature | Payoffs $(R, S, T, P)$ | $D_g'$ | $D_r'$ |
|---|---|---|---|
| donation game | $(b - c, -c, b, 0)$ | $\frac{c}{b-c}$ | $\frac{c}{b-c}$ |
| "weak" Prisoner's Dilemma of Nowak & May (1992) | $(1, 0, b, 0)$ | $b - 1$ | $0$ |
| Snowdrift with cost-to-benefit ratio $r = \frac{c}{2b - c}$ | $(b - \frac{c}{2}, b - c, b, 0)$ | $r$ | $r - 1$ |
| Hawk–Dove (cooperate = Dove) | $(\frac{V}{2}, 0, V, \frac{V-C}{2})$ | $\frac{V}{C}$ | $\frac{V}{C} - 1$ |
| Arefin et al. (2020, paper 11), Chicken | $(R, \Delta, R + \Delta, 0)$ | $\frac{\Delta}{R}$ | $-\frac{\Delta}{R}$ |
| public goods game in pairs, factor $r$, cost 1 | $(r - 1, \frac{r}{2} - 1, \frac{r}{2}, 0)$ | $\frac{2 - r}{2(r-1)}$ | $\frac{2-r}{2(r-1)}$ |

*Check of the Hawk–Dove line.* $R - P = \frac{V}{2} - \frac{V - C}{2} = \frac{C}{2}$, $T - R = \frac{V}{2}$ and $P - S = \frac{V-C}{2}$.

The table explains some apparent contradictions. The "weak" Prisoner's Dilemma has no fear at all and lies exactly on the border to Chicken, so results on cooperation in this game say little about dilemmas with $D_r' \gt 0$. The Snowdrift and the Hawk–Dove parametrisations describe the *same* line $D_r' = D_g' - 1$ of the plane, only with different names for the parameter.

## 3.6 Limits of the scaling

- **Heterogeneous networks.** If players have different numbers of partners and accumulate their payoffs, adding a constant to all payoffs favours players with many partners. The first step of the proof fails, and so does the scaling. Averaged payoffs restore it (Module 08).
- **Groups of more than two players** need more than two numbers (Module 09).
- **Aspiration rules** compare payoffs with an absolute level $\alpha$. The level must be transformed together with the payoffs, $\alpha' = \frac{\alpha - P}{R-P}$.

## Key takeaways

- $D_g$ and $D_r$ must be divided by $R - P$ as soon as any mechanism is present.
- The reason is linearity: every mechanism that acts linearly on payoffs and respects constants sees only $D_g'$ and $D_r'$, plus $\beta(R-P)$ when chance matters.
- The scaling translates between the parametrisations of the literature and shows which part of the plane a study has covered.

**Code.** `reciprocity.scaling`. **Tests.** `test_scaling_and_deficit.py` (equal raw strengths with different thresholds, equal scaled strengths with equal thresholds).
