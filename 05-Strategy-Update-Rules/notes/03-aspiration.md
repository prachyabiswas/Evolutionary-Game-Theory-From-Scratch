# 03 · Aspiration: learning without looking at others

**Goal.** Analyse a rule in which players know nothing but their own payoff, find the condition under which it favours a strategy, and understand why it can contradict imitation in group games.

## 3.1 The rule

Each player compares her payoff with an **aspiration level** $\alpha$ and leaves her strategy with probability (Du et al. 2014, paper 39)

$$
g(\alpha - f_i) = \frac{1}{1 + e^{-\omega (\alpha - f_i)}} .
$$

Satisfied players mostly stay, disappointed players mostly go. $\omega$ is the intensity of selection. Nobody imitates, so both strategies are always present: the dynamics has no absorbing state.

For two strategies $A$ and $B$ with share $x$ of $A$, the mean dynamic is

$$
\dot x = (1-x) \thinspace g(\alpha - f_B) - x \thinspace g(\alpha - f_A) .
$$

## 3.2 Weak selection in four lines

Consider a game in groups of $d$ players. An $A$ player who meets $k$ other $A$ players earns $a_k$, a $B$ player in the same situation earns $b_k$. For small $\omega$:

1. $g(\alpha - f) \approx \frac{1}{2} + \frac{\omega}{4} (\alpha - f)$.
2. Insert: $\dot x \approx \frac{1}{2} - x + \frac{\omega}{4} \left[ (1-x)(\alpha - f_B) - x(\alpha - f_A) \right]$.
3. The rest point is close to $\frac{1}{2}$. Put $x = \frac{1}{2}$ inside the bracket: the terms with $\alpha$ cancel, and

$$
x^\ast \approx \frac{1}{2} + \frac{\omega}{8} \left[ f_A(\tfrac{1}{2}) - f_B(\tfrac{1}{2}) \right] .
$$

4. At $x = \frac{1}{2}$ the number of $A$ co-players is binomial, so $f_A(\frac{1}{2}) - f_B(\frac{1}{2}) = 2^{-(d-1)} \sum_k \binom{d-1}{k} (a_k - b_k)$.

**Result** (Du et al. 2014, proved there for finite populations). Under weak selection $A$ is more abundant than $B$ if and only if

$$
\sum_{k=0}^{d-1} \binom{d-1}{k} (a_k - b_k) \gt 0 ,
$$

*whatever the aspiration level*. The derivation above is our shortcut for large populations; the tests confirm the criterion with the exact stationary distribution for $N = 30$.

## 3.3 Why imitation can disagree

For imitation under weak selection in large populations the corresponding condition has equal weights (Gokhale & Traulsen 2014, paper 31):

$$
\sum_{k=0}^{d-1} (a_k - b_k) \gt 0 .
$$

The two sums have a common interpretation. The integral of $\binom{d-1}{k} x^k (1-x)^{d-1-k}$ over $[0,1]$ equals $1/d$ for every $k$. Therefore

$$
\int_0^1 \left[ f_A(x) - f_B(x) \right] dx = \frac{1}{d} \sum_{k=0}^{d-1} (a_k - b_k) .
$$

- **Imitation** asks whether $A$ is better *on average over all population states*, because an invading strategy must travel through all of them.
- **Aspiration** asks whether $A$ is better *at the one state* $x = \frac{1}{2}$, because random switching keeps the population there.

For pairs, $d = 2$, the payoff difference is linear in $x$ and its average equals its value in the middle. The two rules agree: $R + S \gt T + P$. For larger groups the payoff difference is curved and they can disagree.

*Example.* $d = 3$ with $a_k - b_k = 2, \thinspace -1.2, \thinspace -0.3$ for $k = 0, 1, 2$. Imitation: $2 - 1.2 - 0.3 = 0.5 \gt 0$ favours $A$. Aspiration: $2 - 2 \cdot 1.2 - 0.3 = -0.7 \lt 0$ favours $B$. Same game, same weak selection, opposite predictions.

![Aspiration dynamics](../figures/fig03_aspiration.png)

**Figure 2.** (a) Share of cooperators in a Prisoner's Dilemma with $(R,S,T,P) = (3,0,4,1)$ against the aspiration level. (b) Smallest multiplier that favours cooperation in the threshold public goods game of Du et al. for groups of ten. (c) Two reinforcement learners in the same Prisoner's Dilemma: share of pairs that end in permanent mutual cooperation or defection.

## 3.4 A worked example: the threshold public goods game

Du et al. (2014) consider groups of $d$ players in which contributions, multiplied by $r$, are shared only if at least $m$ players contribute; below the threshold everybody ends with nothing. In their payoff matrix a contributor above the threshold earns $(k+1) rc/d$ and a defector $k rc/d + c$. So

- $a_k - b_k = 0$ for $k \lt m - 1$;
- $a_{m-1} - b_{m-1} = m r c / d$: here the focal player is **pivotal**;
- $a_k - b_k = rc/d - c$ for $k \ge m$.

*Imitation.* The sum is $c (r + m - d)$, so cooperation needs $r \gt d - m$.

*Aspiration.* With $S = \sum_{k=m}^{d-1} \binom{d-1}{k}$ the condition becomes

$$
r \gt \frac{d \thinspace S}{S + m \binom{d-1}{m-1}} .
$$

*Numbers for* $d = 10$. For $m = 7$: $S = 36 + 9 + 1 = 46$ and $m \binom{9}{6} = 588$, so the threshold is $460/634 = 0.73$, against $3$ for imitation. For $m = 2$ it is $9.65$ against $8$. High thresholds favour cooperation under aspiration, low thresholds under imitation; the curves cross between $m = 3$ and $m = 4$ (Figure 2b). The reason is Section 3.3: with aspiration the population sits near $x = \frac{1}{2}$, and there groups with six other contributors, in which the seventh is pivotal, are common.

## 3.5 Beyond weak selection the level matters

Figure 2(a) shows the mean-field rest point for stronger selection.

- **Very high aspirations:** everybody is always disappointed, both strategies are abandoned equally often, $x \to \frac{1}{2}$.
- **Very low aspirations:** everybody is satisfied, switching is rare, but cooperators have the lower payoff and switch more often. Defection dominates for large $\omega$.

Du et al. report the same two limits for public goods games. Aspiration dynamics does not solve the dilemma, but it softens it: some cooperation persists in a well-mixed population with no additional mechanism, because behaviour is noisy in a payoff-dependent way.

## 3.6 Two learners who meet again and again

The picture changes when two aspiring players interact repeatedly, so that each one's disappointment is caused by the other. In the Bush–Mosteller model studied by Macy & Flache (2002) a player raises the probability of a move that paid more than $\alpha$ and lowers it otherwise. For the Prisoner's Dilemma there are three regimes (Figure 2c):

- $\alpha \lt P$: even mutual defection satisfies. Most pairs lock into defection.
- $P \lt \alpha \lt R$: only mutual cooperation satisfies both. Every other outcome disappoints somebody and keeps the search going, until the pair happens to cooperate a few times in a row and locks in. Macy & Flache call this **stochastic collusion**. With $(3, 0, 4, 1)$, $\alpha = 2$ and learning rate $0.5$ more than 90 % of the pairs reach it.
- $\alpha \gt R$: nothing satisfies, and no pattern becomes permanent.

The mechanism is the one behind Win-Stay Lose-Shift (Module 02, Chapter 06): that strategy is an aspiration rule with a level between $P$ and $R$ and deterministic switching (Posch 1999). Aspiration thus connects population dynamics, repeated games and the reinforcement-learning agents of Module 10.

## Key takeaways

- Under weak selection aspiration favours the strategy that is better at $x = \frac{1}{2}$, independently of the aspiration level; imitation favours the one that is better on average over all $x$.
- The two criteria agree for pairs and can disagree for groups of three or more.
- In repeated encounters a moderate aspiration level turns disappointment into a search for mutual cooperation.

**Code.** `updating.aspiration`. **Tests.** `test_aspiration.py` (weak-selection formula, exact finite populations, threshold game, lock-in).
