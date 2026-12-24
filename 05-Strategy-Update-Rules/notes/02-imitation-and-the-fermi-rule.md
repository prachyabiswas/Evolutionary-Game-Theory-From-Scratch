# 02 · Imitation and the Fermi rule

**Goal.** Derive the population dynamics of the most used imitation rule in the field, find out what its noise parameter changes, and what it does not change.

## 2.1 The rule

A focal player $i$ compares herself with a random model player $j$ and copies with probability

$$
p(f_j - f_i) = \frac{1}{1 + e^{-(f_j - f_i)/K}} = \frac{1}{1 + e^{-\beta (f_j - f_i)}}, \qquad \beta = \frac{1}{K} .
$$

$K$ is called noise or temperature, $\beta$ the intensity of selection. The formula has the form of the Fermi distribution of physics; it was used for choices by Blume (1993) and became standard for games on lattices after Szabó & Tőke (1998). Traulsen, Nowak & Pacheco (2006) and Traulsen, Pacheco & Nowak (2007) studied it in finite populations.

- $K \to 0$: the better strategy is always copied.
- $K \to \infty$: copying is a coin flip and payoffs do not matter.
- In between, worse strategies are sometimes copied. With a payoff disadvantage of $0.2$ and $K = 0.1$ this happens with probability $1/(1 + e^{2}) = 0.12$.

![Imitation rules, Fermi dynamics and outcomes under four rules](../figures/fig01_rules.png)

**Figure 1.** (a) Copying probabilities. (b) Decline of cooperation in two Prisoner's Dilemmas under weak and strong selection; under strong selection the strength of the dilemma makes no difference. (c) Final share of cooperators for one game of each class under different rules, starting from 60 % cooperators.

## 2.2 The mean dynamic

The flow from $j$ to $i$ is $x_i x_j p(f_i - f_j)$, the reverse flow $x_i x_j p(f_j - f_i)$. Use the identity

$$
\frac{1}{1 + e^{-z}} - \frac{1}{1 + e^{z}} = \tanh \frac{z}{2}
$$

to obtain

$$
\dot x_i = x_i \sum_j x_j \tanh \left( \frac{\beta (f_i - f_j)}{2} \right) .
$$

For two strategies with payoff advantage $h(x) = f_C - f_D$ this is $\dot x = x(1-x) \tanh(\beta h(x)/2)$.

*Weak selection.* $\tanh z \approx z$ gives $\dot x_i = \frac{\beta}{2} x_i (f_i - \bar f)$: the replicator equation at speed $\beta/2$. This is the limit in which the two rules are interchangeable.

*Strong selection.* $\tanh z \to \pm 1$ gives $\dot x = \pm x(1-x)$ for two strategies. The *size* of the payoff difference disappears from the equation, only its sign is left.

## 2.3 What noise changes: the clock

With two strategies, $\tanh$ has the sign of its argument. Rest points, their stability and the basins of attraction are the same as for the replicator equation, for every $\beta$. What changes is time.

*Worked example.* How long does cooperation take to fall from 99 % to 50 % in a donation-type dilemma with $D_g = D_r = D$?

- Here $h = -D$ is constant, so $\dot x = -x(1-x) \tanh(\beta D/2)$ and the time is $\ln 99 / \tanh(\beta D/2) = 4.60/\tanh(\beta D/2)$.
- Strong selection: $4.60$, for every $D$.
- $\beta = 0.5$, $D = 1$: $4.60/0.245 = 18.8$. $\beta = 0.5$, $D = 0.2$: $4.60/0.050 = 92$.

Under weak selection a dilemma five times weaker is resolved almost five times more slowly. Under strong selection the strength of the dilemma leaves no trace at all.

This has a consequence for the interpretation of simulations: in a **well-mixed** population the parameter $K$ cannot decide whether cooperation survives. In finite populations (Module 06) and on networks (Module 08) it can, because there the *probabilities* of rare events count and not only the average drift.

## 2.4 What noise does not change: cycles

Does the shape of the imitation function matter in Rock–Paper–Scissors? For equal stakes, $a = b$, it does not, for a simple reason.

**Observation.** For zero-sum Rock–Paper–Scissors and *every* imitation dynamic of the form $\dot x_i = x_i \sum_j x_j \varphi(f_i - f_j)$ with an odd function $\varphi$, all interior orbits around the centre are closed.

*Proof.* Let $P$ exchange two strategies, say Paper and Scissors. Exchanging two strategies reverses the direction of the game, $PAP = -A$. Hence $f(Px) = -P f(x)$, and because $\varphi$ is odd the vector field satisfies $F(Px) = -P F(x)$. If $x(t)$ is an orbit, so is its mirror image run backwards, $P x(-t)$. An orbit that circles the centre crosses the mirror line $x_2 = x_3$; there it coincides with its mirror image, so both are the same curve, which therefore closes. $\square$

We found this argument while checking the simulations; it is the standard reasoning for reversible systems. For unequal stakes our numerical runs with $\beta$ between $0.5$ and $50$ gave the same verdict as the replicator equation: inward spirals for $a \gt b$ and heteroclinic cycles for $a \lt b$.

## 2.5 Other imitation rules

- **Copy if better.** $\varphi$ is the sign function, the limit $\beta \to \infty$. The vector field jumps where payoffs tie.
- **Imitate the best neighbour.** Used by Nowak & May (1992) on lattices. In a well-mixed population the whole population would adopt the best strategy in one step, so the rule only makes sense with local information (Module 08).
- **Proportional imitation on networks.** The payoff difference must be normalised by its largest possible value, which depends on the numbers of neighbours. Heterogeneous networks then favour hubs for reasons that lie partly in the rule itself.

## 2.6 Where this appears in the literature

Most of the spatial results in papers 1, 4, 5, 15, 33 and 35 use the Fermi rule with a fixed small $K$: for example $K = 0.5$ in simulations shown by Perc et al. (2017, paper 5) and $K = 0.1$ in Shen et al. (2021, paper 35). The mathematical literature on finite populations and graphs (papers 13, 18, 19, 21 and 22) mostly works in the limit of weak selection, $\beta \to 0$. The two literatures look at opposite ends of the same function. When results seem to disagree, the intensity of selection is the first thing to check.

## Key takeaways

- The Fermi rule gives $\dot x_i = x_i \sum_j x_j \tanh(\beta(f_i - f_j)/2)$: the replicator equation for weak selection, a dynamics that ignores payoff sizes for strong selection.
- In well-mixed populations noise sets the speed, not the outcome, of two-strategy games.
- Closed orbits of zero-sum Rock–Paper–Scissors survive every odd imitation function, by a mirror symmetry in time.

**Code.** `updating.protocols.fermi`, `updating.fermi`. **Tests.** `test_protocols.py` (weak and strong selection limits, tanh formula).
