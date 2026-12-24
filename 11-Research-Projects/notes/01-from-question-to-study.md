# 01 · From a Question to a Study

**Goal.** Turn an idea into a question that a calculation can answer, write the model down so completely that somebody else could program it, and decide how long, how large and how often to simulate. The three studies of this module follow these steps.

## 1.1 A question that can have a wrong answer

"I want to work on cooperation in networks" names a topic. A research question names five things: a **population**, a **factor** that is changed, a **quantity** that is measured, a **comparison**, and a **range** in which the answer should hold. Written this way it turns into a statement that can fail.

| Topic | Question | Chapter |
|---|---|---|
| Update rules | Does a square lattice change the share of cooperators, compared with random meetings, for players who imitate, who follow an aspiration level and who learn, over the whole plane of $2\times2$ dilemmas? | 03 |
| Delay | How does the age of the information change the fluctuations and the lifetime of coexistence in a population of $N$ players? | 04 |
| Optional games | Does the right to stay away still help cooperators if players sometimes try a strategy at random? | 05 |

A useful test before starting: would each possible answer be worth reporting? If only one outcome would make a paper, the question is not ready.

## 1.2 The model sheet

The same words are used for different models in different papers. Fill in the following sheet before writing code. It is a short version of the ODD protocol, the common standard for describing agent-based models (Grimm et al. 2020).

| Item | What has to be decided | Example (Chapter 04) |
|---|---|---|
| Players | number, strategies | $N$ players, cooperate or defect |
| Game | all payoffs, normalisation | $R=2$, $S=1$, $T=3$, $P=0$ |
| Meetings | who meets whom, meetings with oneself | everybody meets everybody |
| Payoff | sum or average, when it is computed | expected payoff per meeting |
| Update | who is chosen, what he sees, the formula, one at a time or all together | one random player compares himself with another one, Fermi rule with intensity $\beta$ |
| Information | whose payoffs, how old | composition of the population $\tau$ sweeps ago |
| Exploration | rate, which strategies can be drawn | with probability $\mu$ a random strategy |
| Time | the unit | one sweep is $N$ updates |
| Start | shares, positions | the mixed equilibrium, constant history |
| Output | quantities, averaging window | variance after 1000 sweeps, time until one strategy is lost |
| End | stopping rule | absorption or a fixed number of sweeps |

**The small print matters.** Each of the following choices changes results.

| Choice | Consequence |
|---|---|
| Sum or average of payoffs at the same noise $K$ | With $k$ neighbours the average at $K$ equals the sum at $kK$. On our lattice with temptation $1.03$ the share of cooperators is $0.23$ for sums and $0.45$ for averages, both at $K=0.1$. |
| Who is chosen first, the one who dies or the one who gives birth | On a regular graph cooperation can be favoured in the first case and never in the second (Module 08, Chapter 02). |
| Payoff per group or per player in an empirical table | The mixed state of a Snowdrift game moves from $0.5$ to $0.23$ (Module 10, Section 7.2). |
| Whether expected payoffs include a meeting with oneself | For 20 players of the game in Chapter 04 the mean lifetime of coexistence is 277 sweeps with such meetings and 245 without. |
| What a player without a partner receives | It decides whether the freedom not to play helps cooperation (Module 09, Section 4.4). |
| Whether "random strategy" includes the present one | With $n$ strategies the rate of real changes is $\mu(n-1)/n$, not $\mu$. |

## 1.3 Begin with a case whose answer is known

| Limiting case | Known answer | Where |
|---|---|---|
| No selection | a single mutant takes over with probability $1/N$ | Module 06 |
| Large mixed population | the mean dynamics, an ordinary differential equation | Modules 04 to 06 |
| Weak selection on a graph | an exact critical ratio of benefit to cost | Module 08 |
| Zero-sum game in continuous time | a conserved quantity | Modules 01 and 10 |
| No delay | the ordinary dynamics of the same rule | Module 04 |
| Softmax learning on a square lattice | the exact solution of a model of magnetism | Chapter 03 |

A program that reproduces a limiting case has passed a test. If it does not, either the program or our understanding of the limit is wrong, and it is better to know that before the long runs.

## 1.4 How long before we measure?

Figure 1a shows a simulation of Module 08: players on a $60\times60$ lattice with payoffs $R=1$, $T=1.02$, $S=P=0$ copy their neighbours with the Fermi rule at $K=0.1$. Averaged over 40 runs, the share of cooperators falls from $0.5$ to $0.24$ within the first 11 sweeps and climbs back to about $0.40$ during the next two hundred (first endure, then expand; Module 08, Section 4.3). The average over the first 200 sweeps is $0.36$, far below the final level.

![Statistics of simulation output](../figures/fig01_statistics.png)

**Figure 1.** (a) Share of cooperators in one run on a $60\times60$ lattice ($T=1.02$, $K=0.1$). Shaded: the warm-up found by the rule of this section. Dashed: long-run mean. (b) Autocorrelation after the warm-up, averaged over 40 runs. (c) Intervals of 95% from 20 runs. If every sweep is counted as an independent observation, only 5 of 20 intervals contain the long-run mean (coloured); with the correlation taken into account 17 of 20 do.

**A rule for the cut** (White 1997). For a series $x_1,\dots,x_n$ drop the first $d$ values, where $d$ minimises

$$
z(d) = \frac{1}{(n-d)^2}\sum_{i=d+1}^{n}\left(x_i-\bar x_{d}\right)^2 ,
$$

and $\bar x_d$ is the mean of the values that remain. This is the estimated squared standard error of that mean. If too little is dropped, the transient enlarges the sum; if too much is dropped, the factor in front grows. Our function `stats.warm_up` applies the rule to block averages. In the 40 runs the median cut is 120 sweeps, but the largest is above 500. Take the largest cut of several runs and add a margin; we drop 1000 sweeps.

No automatic rule recognises a wrong but long-lived state. The remedy is to start from different states, few cooperators and many. If the results differ after the warm-up, there are either several stable states or the runs are too short.

## 1.5 How precise is the average?

Successive sweeps resemble each other. Let the series be stationary with variance $\sigma^2$ and autocorrelation $\rho(k)$ at lag $k$. The variance of the mean of $n$ values is

$$
\mathrm{Var}(\bar x)
= \frac{1}{n^2}\sum_{i=1}^{n}\sum_{j=1}^{n}\mathrm{Cov}(x_i,x_j)
= \frac{\sigma^2}{n}\left[1+2\sum_{k=1}^{n-1}\left(1-\frac kn\right)\rho(k)\right] ,
$$

because the lag $k$ occurs $2(n-k)$ times in the double sum. If correlations die out long before $n$, the bracket tends to the **integrated autocorrelation time**

$$
\tau_{\mathrm{int}} = 1+2\sum_{k=1}^{\infty}\rho(k),
\qquad
\mathrm{Var}(\bar x)\approx\frac{\sigma^2\thinspace\tau_{\mathrm{int}}}{n} .
$$

So $n$ correlated values are worth $n/\tau_{\mathrm{int}}$ independent ones.

*A test with a known answer.* For $x_{t+1}=a\thinspace x_t+\text{noise}$ we have $\rho(k)=a^k$, and the geometric series gives $\tau_{\mathrm{int}}=(1+a)/(1-a)$, for example $19$ for $a=0.9$. Our estimator returns this value within 5%.

*In practice* the sum has to be cut, since the estimated $\rho(k)$ is pure noise at large lags. A common choice is the first lag that exceeds six times the current estimate of $\tau_{\mathrm{int}}$ (Sokal 1997).

**Worked example.** In Figure 1, $\sigma=0.0246$ and $\tau_{\mathrm{int}}=78$ sweeps. The 5001 sweeps after the warm-up are worth only 64 independent values.

| Treatment | Half-width of the 95% interval | Intervals that contain the long-run mean |
|---|---|---|
| every sweep counted as independent | $0.0007$ | 11 of 40 |
| corrected with $\tau_{\mathrm{int}}$ | $0.0060$ | 36 of 40 |

The naive error bar is nine times too short. The corrected one covers 90% instead of 95%, because the correlation time itself is uncertain in such short runs.

**The simple alternative: replicates.** Run the simulation $r$ times with different seeds and treat the $r$ averages as independent observations, with Student's distribution for the interval. No correlation time is needed, and disagreement between runs reveals several stable states. Ten of our runs give $0.397\pm0.002$.

**Planning.** Solve the formula for $n$. A half-width $h$ needs

$$
n = \tau_{\mathrm{int}}\left(\frac{1.96\thinspace\sigma}{h}\right)^2
$$

sweeps. For $h=0.001$ this is $78\cdot(48.3)^2\approx 1.8\cdot10^5$ sweeps, or 36 runs with 5000 sweeps each. Closer to a threshold both factors grow: at $T=1.028$ we find $\tau_{\mathrm{int}}\approx140$ and $\sigma\approx0.030$, so the same precision costs almost three times as much.

## 1.6 How large, and what if a strategy dies out?

- **Fluctuations shrink like** $1/\sqrt N$. From $60\times60$ to $100\times100$ sites the standard deviation at $T=1.028$ falls from $0.030$ to $0.018$, as expected from the ratio $0.6$ of the side lengths.
- **Small systems end.** Without exploration one strategy finally disappears from every finite population (Module 06, Chapter 03). The time can grow exponentially with $N$, so that the end is irrelevant, or proportionally to $N$, so that it is the main result. Do not average runs that have ended together with runs that go on; report how many have ended. Chapter 04 turns this nuisance into the research question.
- **A little exploration can replace a large lattice.** Shen et al. (2025) show for optional public goods games that lattices of $200\times200$ sites with exploration rates between about $10^{-7}$ and $10^{-5}$ give the results of lattices with $2000\times2000$ sites. Larger rates change the outcome. Their advice is to test the sensitivity to the rate, which we do in Chapter 05.
- **Repeat the decisive runs at two sizes.** If they agree, stop. If not, go on to larger sizes and look at the trend.

## 1.7 Where to look: a plane instead of a line

Many studies vary a single payoff, such as the temptation $b$. This is one line through the plane of all symmetric $2\times2$ games. Wang et al. (2015, paper 9; we could read only the abstract) and Ito & Tanimoto (2018, paper 10) argue for the two dilemma strengths $D_g'=(T-R)/(R-P)$ and $D_r'=(P-S)/(R-P)$ as standard axes (Module 07). A map over this plane, with the result of the mixed population subtracted, shows at one glance in which kind of dilemma a mechanism helps, harms or does nothing. A conclusion that was drawn from a single line can be reversed in the next quadrant. Chapter 03 uses this map.

## 1.8 Fair comparisons

Change one thing at a time. The rule is easy to state and easy to break. In Chapter 05 we ask whether the right to stay away helps cooperators, and compare a game with cooperators, defectors and loners with a game without loners. Players also explore: with probability $\mu$ they pick a strategy at random. With three strategies one third of these random players cooperate, with two strategies one half. The two games differ in two respects, the presence of loners *and* the supply of cooperators.

The remedy is a control in which the third strategy is a second name for defection. Now the supply is equal. At $\mu=0.3$ and temptation $1.3$ the lattice contains 22% cooperators with loners. The naive comparison gives 22% without loners as well, so loners seem useless. The fair control gives only 12.5%.

Typical things to keep equal: the mean number of neighbours, the number of rounds per update, the noise relative to payoff differences, and the supply of strategies by exploration.

## 1.9 Work that can be repeated

Traulsen & Glynatsi (2023, paper 7) looked at the ten most cited publications after 2017 in their data set that rest on experimental data or simulations. Only two had made their data accessible. They name the present standard: share documented data in an archive and the code in a public repository. Sandve et al. (2013) give ten simple rules for computational work. These were the most useful ones here:

- **Know how every result was made.** One script draws every figure; nothing is edited by hand.
- **Write down the seeds.** Every function that uses chance has a `seed` argument.
- **Store the data behind the figures.** Long runs are saved in `data/`; delete a file to compute it again.
- **Connect sentences with calculations.** The numbers in the notes are checked by tests.
- **Keep versions.** The history of text and code is in Git.

One rule is missing in most lists: **separate pilot runs from final runs.** Use pilot runs to find sizes, lengths and interesting ranges. Then write down the analysis and do the final runs with new seeds. An effect that was found by searching must be confirmed with data that were not used in the search.

## 1.10 Checklist

- [ ] The question names population, factor, quantity, comparison and range.
- [ ] The model sheet is complete, including sums or averages, time unit and start.
- [ ] At least one limiting case agrees with a known answer.
- [ ] The warm-up is dropped; different starting states lead to the same result.
- [ ] Error bars come from replicates or include the correlation time.
- [ ] The decisive runs were repeated with a second system size.
- [ ] The control differs from the treatment in one respect only.
- [ ] Final runs use new seeds; code, seeds and data are stored.

## Key takeaways

- A research question is a statement that can fail; a model sheet fixes what the words mean.
- Limiting cases with known answers are the cheapest tests.
- A series of $n$ values is worth $n/\tau_{\mathrm{int}}$ independent ones. Ignoring this made our error bars nine times too short.
- Fair controls differ in one respect. A tempting comparison in our third study does not.

**Code.** `stats.warm_up`, `stats.autocorrelation_time`, `stats.mean_ci`, `stats.replicate_ci`, `stats.bootstrap_ci`, `stats.exponent` in `src/projects/`. **Tests.** The correlation time of a series with known answer, the coverage of the intervals with and without the correction, the removal of a transient, and the exponent of a power law.
