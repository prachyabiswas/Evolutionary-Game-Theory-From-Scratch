# 02 · Synergy, Thresholds and Collective Risk

**Goal.** Real benefits are rarely proportional to the number of contributors. We solve three families of nonlinear group games: synergy and discounting, minimum numbers of contributors, and the collective-risk dilemma that models climate agreements.

## 2.1 Synergy and discounting

Hauert et al. (2006) let each further contribution be worth $w$ times the previous one. With $k$ contributors every member receives

$$
\frac bn\bigl(1+w+w^{2}+\dots+w^{k-1}\bigr) .
$$

$w\lt 1$ means **discounting** (the first loaf of bread is worth more than the tenth), $w \gt 1$ means **synergy** (a machine works only when all its parts are there). My own contribution adds the term $w^{j}$, so

$$
d_j = \frac bn w^{j}-c .
$$

The binomial theorem turns the gain function into a closed form:

$$
g(x) = \frac bn\sum_j\binom{n-1}{j}(wx)^{j}(1-x)^{n-1-j}-c = \frac bn\bigl(1-x+wx\bigr)^{n-1}-c .
$$

It is monotonic, so there is at most one interior equilibrium:

$$
x^\ast = \frac{\left(nc/b\right)^{1/(n-1)}-1}{w-1} .
$$

The signs at the two ends decide between four outcomes (Figure 1c):

| $g(0)=\frac bn-c$ | $g(1) = \frac bn w^{n-1}-c$ | Outcome |
|---|---|---|
| negative | negative | defection |
| positive | negative | stable coexistence ($w\lt1$) |
| negative | positive | two stable states ($w\gt1$) |
| positive | positive | cooperation |

All four classes of $2\times2$ games reappear. **Worked example.** $n=5$, $b=7.5$, $c=1$, $w=0.6$: $x^\ast = \frac{(5/7.5)^{1/4}-1}{-0.4} = \frac{0.9036-1}{-0.4} = 0.241$. With $w=1.5$ and $b=3$: $x^\ast = \frac{(5/3)^{1/4}-1}{0.5} = 0.272$, now unstable: 27% cooperators are needed to start a joint project.

![Gain functions of group games](../figures/fig01_group_games.png)

**Figure 1.** (a) Gain functions with discounting ($w\lt1$), linear payoffs and synergy ($w\gt1$), for $n=5$, $c=1$. (b) Threshold games in groups of five; filled circles: stable, open circles: unstable. (c) Outcomes of the game with synergy or discounting, depending on the value of the first contribution $b/(nc)$ and the factor $w$.

## 2.2 A minimum number of contributors

Suppose that the good $b$ is produced only if at least $m$ members contribute. My contribution matters in a single case: when exactly $m-1$ others contribute. Hence $d_{m-1} = b-c$ and $d_j = -c$ for all other $j$, and

$$
g(x) = b\binom{n-1}{m-1}x^{m-1}(1-x)^{n-m}-c .
$$

The first term is $b$ times the probability of being **pivotal**. For $1\lt m\lt n$ it vanishes at both ends and has one maximum, at

$$
\bar x = \frac{m-1}{n-1} .
$$

So there are two interior equilibria if the cost is below the maximal expected gain, and none otherwise.

**The volunteer's dilemma** ($m=1$). One helper is enough. The gain function falls from $b-c$ to $-c$, and the stable share of helpers is

$$
x^\ast = 1-\left(\frac cb\right)^{1/(n-1)} .
$$

Each person helps less often in a larger group. Does the group as a whole still get help more often? The probability that *nobody* helps is

$$
(1-x^\ast)^{n} = \left(\frac cb\right)^{n/(n-1)},
$$

which *increases* with $n$. For $c/b = 0.2$ it is $0.04$ in a pair, $0.134$ in a group of five and almost $0.2$ in a crowd. An accident with many bystanders is more dangerous than one with a single witness, although nobody is less willing to help in principle.

## 2.3 Sharing the work and hunting together

Two well-known $2\times2$ games have natural group versions:

- **Snowdrift with $m$ workers** (Souza, Pacheco & Santos 2009). At least $m$ people must dig, and those who dig share the work: with $k\ge m$ workers each pays $c/k$. For $m=1$ the pattern is $+,-,\dots,-$ and there is one stable mixture. For $m\ge2$ it is $-,+,-$, and a critical mass is needed first.
- **Stag Hunt** (Pacheco et al. 2009). A public goods game with factor $F$ that yields something only if at least $m$ members contribute. A single extra contribution above the threshold returns $F/n$. For $F\gt n$ the pattern is $-,+$ (pure coordination); for smaller $F$ it is $-,+,-$, and below a critical $F$ cooperation is impossible.

Figure 1b shows one example of each. The typical group dilemma has the pattern $-,+,-$: it is a Stag Hunt when cooperators are rare and a Snowdrift game when they are common.

## 2.4 The collective-risk dilemma (paper 29)

Climate protection has a special feature: people contribute not to win something but to avoid a loss that *may* happen. Santos & Pacheco (2011, paper 29) formalise it, following an experiment of Milinski et al. (2008).

- Every member of a group of $N$ has an endowment $b$ (we set $b=1$). Cooperators give away the fraction $c$.
- If at least $M$ members contribute, everybody keeps what is left.
- If not, all members lose everything with probability $r$, the **risk**.

My contribution matters only if I am the $M$-th contributor. Then it saves my endowment with probability $r$. This is a threshold game with the benefit $r$:

$$
g(x) = r\binom{N-1}{M-1}x^{M-1}(1-x)^{N-M}-c .
$$

**The decisive number is the cost-to-risk ratio** $\gamma = c/r$. Interior equilibria exist if

$$
\gamma < \bar\gamma = \binom{N-1}{M-1}\bar x^{\thinspace M-1}(1-\bar x)^{N-M}, \qquad \bar x = \frac{M-1}{N-1} .
$$

**Worked example.** $N=6$, $M=3$, $c=0.1$. Here $\bar x = 0.4$ and $\bar\gamma = 10\cdot0.4^2\cdot0.6^3 = 0.3456$. Cooperation is possible if the perceived risk is above $0.1/0.3456 = 0.289$. At $r=1$ the equilibria are $0.121$ (unstable) and $0.736$ (stable); at $r=0.5$ they are $0.196$ and $0.631$.

![Collective-risk dilemma](../figures/fig02_collective_risk.png)

**Figure 2.** Collective-risk dilemma with $N=6$, $M=3$, $c=0.1$ (after Santos & Pacheco 2011). (a) Speed of change in a large population: without risk cooperation always declines, with sufficient risk two interior equilibria appear. (b) The horizontal line at a given ratio $c/r$ cuts the curve of a threshold $M$ at the equilibria. (c) Long-run distribution for 50 players who sometimes explore ($\beta=5$, $\mu=0.01$). (d) Mean cooperation at full risk for different group sizes (Chapter 03).

**What the model says about climate policy.**

1. *Perceived* risk is what matters. If people believe the risk to be small, no agreement forms, whatever the true risk is.
2. A higher threshold $M$ raises the stable level of cooperation but also the critical mass that is needed to reach it (Figure 2b).
3. The dilemma has two stages. First comes a problem of coordination (getting over the unstable point), then a problem of free riding (staying at the stable point).

## Key takeaways

- With synergy or discounting the gain function is $\frac bn(1-x+wx)^{n-1}-c$, with four possible outcomes.
- With a threshold, only the pivotal contributor matters; this creates an unstable and a stable interior equilibrium.
- In the volunteer's dilemma, larger groups are less likely to get any help at all.
- The collective-risk dilemma is a threshold game in which the risk plays the role of the benefit. Cooperation requires $c/r \lt \bar\gamma$.

**Code.** `gain.synergy`, `gain.threshold`, `gain.snowdrift`, `gain.stag_hunt`, `gain.collective_risk` in `src/groups/`. **Tests.** The closed form for synergy, the critical ratio $0.3456$, and the number and stability of equilibria in every family.
