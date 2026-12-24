# 05 · Mutation and selection in balance

**Goal.** Keep all strategies in play by mutation, find out which one is more common in the long run, and use the limit of rare mutations to analyse games with many strategies.

## 5.1 From absorption to a stationary distribution

Let a player who updates explore with probability $u$, that is, adopt another strategy at random, and imitate with probability $1 - u$. No state is absorbing any more. The number of $A$ players has a unique **stationary distribution** $\psi$, which tells how much time the population spends in each state. For a birth–death chain it follows from the balance of flows between neighbouring states,

$$
\psi_{i+1} T_{i+1}^- = \psi_i T_i^+ .
$$

![Mutation-selection balance](../figures/fig03_mutation.png)

**Figure 3.** (a) Stationary distributions of the four game classes, on a logarithmic scale. (b) Mean share of cooperators in three Stag Hunts against the mutation rate, for $\beta = 0.2$ (solid) and $0.02$ (dashed), $N = 50$. (c) Prisoner's Dilemma: selection against mutation.

The four games have four faces: a peak at defection, a peak at cooperation, a hump in the middle (Chicken), and two peaks (Stag Hunt).

## 5.2 Which strategy is more abundant?

Call $A$ **favoured** if its mean share in the stationary distribution exceeds $\frac{1}{2}$.

**Theorem.** In a well-mixed population, for every intensity of selection and every mutation rate $u \lt \frac{1}{2}$, strategy $A$ is favoured if and only if

$$
a(N-2) + bN \gt cN + d(N-2) .
$$

*Proof.* The payoff advantage is linear, $\Delta_i = u' i + v'$, so $\Delta_i + \Delta_{N-i} = u' N + 2 v'$ is the *same number for all* $i$, and it is positive exactly under the stated condition. Assume it is positive. Compare the state $i$ with its mirror image $N - i$: with $i$ copies, $A$ has the advantage $\Delta_i$; with $i$ copies, $B$ has the advantage $-\Delta_{N-i}$, which is smaller. The probability to gain a player increases with the advantage, so

$$
T_i^+ \gt T_{N-i}^- \quad \text{for } 0 \lt i \lt N ,
$$

with equality for $i = 0$, where only mutation acts.

For $i \lt N/2$ the balance equation gives

$$
\frac{\psi_{N-i}}{\psi_i} = \prod_{j=i}^{N-i-1} \frac{T_j^+}{T_{j+1}^-} = \prod_{j=i}^{N-i-1} \frac{T_j^+}{T_{N-j}^-} \gt 1 ,
$$

where the second step only reorders the denominators. Every state with a majority of $A$ is more likely than its mirror image. $\square$

The argument uses nothing but linear payoffs and an update probability that increases with the advantage; it covers the Moran and the Fermi process. The result for weak selection and arbitrary mutation rates is due to Antal, Nowak & Traulsen (2009).

Figure 3(b) illustrates it: mutation pulls every curve towards $\frac{1}{2}$, but no curve crosses the line. The grey game has its unstable point exactly at $\frac{1}{2}$ and lies slightly *below* the line, because for finite $N$ the condition contains $N - 2$ instead of $N$.

## 5.3 One number for the population structure

Divide the condition by $N$ and write it as

$$
\sigma a + b \gt c + \sigma d, \qquad \sigma = \frac{N-2}{N} .
$$

Tarnita et al. (2009) proved that this form holds for *every* population structure and update rule that satisfies mild conditions, under weak selection. The structure enters only through the **structure coefficient** $\sigma$. In a well-mixed population $\sigma \approx 1$. If $\sigma \gt 1$, encounters between equals count more, and cooperation becomes easier. For the donation game the condition is

$$
\frac{b}{c} \gt \frac{\sigma + 1}{\sigma - 1} .
$$

Allen et al. (2012, paper 13) compute $\sigma$ for games on graphs with *any* mutation rate. They find that mutation dilutes the clusters of cooperators, so $\sigma$ decreases and the critical ratio $b/c$ increases with the mutation rate. Module 08 derives and tests this result.

## 5.4 Rare mutations: jumping between uniform populations

With more than two strategies the state space is large. A drastic simplification is possible when mutations are so rare that each mutant has disappeared or taken over before the next one arrives. Then the population is almost always uniform, and the process is a Markov chain on the $n$ uniform populations (Fudenberg & Imhof 2006): from uniform $i$ to uniform $j$ with probability proportional to

$$
\frac{1}{n-1} \thinspace \rho_{ij}, \qquad \rho_{ij} = \text{probability that one } j \text{ mutant takes over a population of } i .
$$

*When is a mutation rate small enough?* It must be small compared with the inverse of the fixation time. If no pair of strategies coexists, $u \ll 1/(N \ln N)$ suffices. If a pair forms a Chicken game, the time is exponential in $N$ and the approximation can require absurdly small rates (Wu et al. 2012). **Before using the limit, check all pairs for stable mixtures.**

The method is the standard tool of the literature on repeated games and punishment: Hilbe et al. (2018, papers 25 and 26) use it for memory-one strategies, Rand & Nowak (2011, paper 28) for punishment with loners, and all of them check it against simulations with higher mutation rates.

## 5.5 Example: cycles of cooperation and defection

Imhof, Fudenberg & Nowak (2005) let ALLC, ALLD and TFT play a Prisoner's Dilemma of $m = 10$ rounds with $(R,S,T,P) = (3,0,5,1)$; TFT pays a small cost of $0.8$ for its complexity. The total payoffs are

```math
\begin{pmatrix} 30 & 0 & 30
\\ 50 & 10 & 14
\\ 29.2 & 8.2 & 29.2 \end{pmatrix} \quad \text{(rows and columns: ALLC, ALLD, TFT).}
```

ALLD is the only strict equilibrium; ALLC invades TFT because it saves the cost. The replicator equation ended in ALLD from every one of the 200 random interior starts that we tried.

![Evolutionary cycles](../figures/fig04_cycle.png)

**Figure 4.** (a) Fixation probabilities in multiples of the neutral value $1/N$ for $N = 100$, $\beta = 0.01$; only arrows above 1 are drawn. The percentages are the shares of time. (b) Shares of time against the intensity of selection: rare-mutation limit (lines) and exact stationary distribution for $u = 10^{-4}$ (circles). (c) One simulated run.

In a finite population the picture is different. A single TFT player in a population of defectors is at a disadvantage, but a few of them suffice to turn it into an advantage, and chance provides the few: the fixation probability is $2.2/N$, above neutral. ALLC then invades TFT by its small advantage ($1.4/N$), and ALLD invades ALLC easily ($18/N$). The population cycles, and because the step out of TFT is the slowest one, it is found at **TFT 58 %** of the time, at ALLD 38 % and at ALLC 5 % (rounded).

The conclusion is worth remembering: chance can keep a population away from its only strict equilibrium, and here it does so in favour of cooperation. Figure 4(b) adds the necessary qualification. For very weak selection all shares are $\frac{1}{3}$; for strong selection, or in very large populations at fixed $\beta$, the barrier in front of ALLD becomes insurmountable and defection wins. Reciprocity rules at intermediate intensity.

## 5.6 Weak selection with many strategies

Outside the rare-mutation limit a second exact result is available for weak selection and large $N$ (Antal, Traulsen et al. 2009). Strategy $k$ is more common than the average $1/n$ if and only if

$$
L_k + N u \thinspace H_k \gt 0, \qquad
L_k = \frac{1}{n} \sum_i (a_{kk} + a_{ki} - a_{ik} - a_{ii}), \quad
H_k = \frac{1}{n^2} \sum_{i,j} (a_{kj} - a_{ij}) .
$$

$L_k$ decides at low mutation: pairwise contests between uniform populations. $H_k$ decides at high mutation: payoff in a population where all strategies are equally common. The ranking of strategies can change with the mutation rate as soon as $n \ge 3$, in contrast to the theorem of Section 5.2. The tests check the criterion with the exact stationary distribution of a three-strategy game for $u = 10^{-4}$ and $u = 0.3$.

## 5.7 A caution

Much theory uses rare mutations because they make calculations possible. Traulsen & Glynatsi (2023, paper 7) remind us that behavioural experiments show frequent exploration, so the limit may describe genetic evolution and slow norms better than learning in the laboratory. Reporting results for one large mutation rate next to the limit costs little.

## Key takeaways

- With mutation, *abundance* replaces fixation as the criterion of success. For two strategies the condition $\sigma a + b \gt c + \sigma d$ with $\sigma = (N-2)/N$ holds for all intensities and all mutation rates below one half.
- For rare mutations the dynamics is a walk between uniform populations with fixation probabilities as rates; check for coexisting pairs first.
- Finite populations can spend most of their time in states that are not equilibria, as the cycle ALLD, TFT, ALLC shows.

**Code.** `finite.mutation`, `finite.simulate`. **Tests.** `test_mutation_and_diffusion.py` (abundance theorem on random games, rare-mutation limit, exact three-strategy chain, criterion of Antal et al.).
