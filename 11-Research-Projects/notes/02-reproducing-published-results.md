# 02 · Reproducing Published Results

**Goal.** Recompute published numbers with independent code, collect them in a table that can be checked at any time, and learn from the cases that did not agree at first.

## 2.1 Why begin with other people's results?

A reproduction serves three purposes. It tests our own program. It uncovers assumptions that the text of a paper does not mention. And it provides the baseline from which a new question starts.

It is also needed. Traulsen & Glynatsi (2023, paper 7) remind us that even theory is not reproducible by nature: a proof hidden behind "some algebra shows" costs every reader days, and may be wrong. For numerical work the problem is larger, because results depend on details of the program that nobody can guess.

## 2.2 A register of claims

The module `projects.reproduce` contains a list of claims. Each entry names the source, the published value, a tolerance, and a function that computes our value with the code of this repository:

```python
@entry("paper 13", "cube with mutation",
       "critical b/c on the cube with mutation 0.1", 10.0, 1e-3, note="published theory against exact chain")
def _():
    W = nx.to_numpy_array(nx.hypercube_graph(3))

    def slope(b, c):
        return exact.stationary_share(W, exact.donation_fitness(b * W / 3, c * np.ones(8), 1e-4), 0.1) - 0.5
    return -slope(0, 1) / slope(1, 0)
```

`python -m projects.reproduce` computes all entries, prints them and writes `data/reproductions.csv`. How much difference is acceptable depends on the kind of calculation.

| Kind | Example | Typical tolerance |
|---|---|---|
| exact calculation against a formula or a printed number | roots of equations, Markov chains | 0.1% to 0.5%, limited by rounding in the paper |
| exact calculation at finite size against a limit | one-third law, large networks | 1% to 5% |
| our simulation against theirs | shares and thresholds on lattices | 0.5% to 2%; 15% where the paper gives only a range |

An honest remark: the tolerances were written down together with the register, when most of the calculations had already been done in the modules. The register is therefore a *regression test* (does the code still give these numbers?) and not a blind test of the papers.

## 2.3 The table

| Source | Result | Published | Ours | Where |
|---|---|---|---|---|
| Paper 3 | mutation rate below which cyclic competition oscillates | 1/24 = 0.04167 | 0.04167 | M04, 5.5 |
| Paper 50 | copying accuracy at which only one state is left, Stag Hunt | 0.8660 | 0.8660 | M10, 1.3 |
| Paper 50 | copying accuracy at which the half-and-half state changes stability | 0.875 | 0.875 | M10, 1.3 |
| Paper 39 | critical multiplier under aspiration, groups of 10, threshold 5 | 2.889 | 2.889 | M05, 3.4 |
| Taylor et al. (2004) | one-third law | 0.3333 | 0.3332 | M06, 2.3 |
| Paper 11 | social efficiency deficit of two Chicken games | 0.35; 0.1563 | 0.35; 0.1563 | M07, 4.3 |
| Paper 23 | error of the relation enforced by a zero-determinant strategy | 0 | below 1e-13 | M01, 9.7 |
| Paper 25 | benefit at which win-stay lose-shift is stable in a changing game | 1.6 | 1.600 | M07, 6.4 |
| Ohtsuki & Iwasa (2004) | successful combinations of norm and rule | 8 | 8 | M07, 7.3 |
| Paper 18 | critical benefit-to-cost ratio on a cube | 9 | 9.001 | M08, 2.5 |
| Paper 13 | the same with mutation 0.1 | 10 | 10.001 | M08, 3.5 |
| Paper 19 | critical benefit with game transitions, 100 neighbours | 50.5 | 50.5 | M08, 6.3 |
| Paper 20 | critical ratio on a rich club, limit of many members | 24 | 24.4 (802 nodes) | M08, 3.2 |
| Paper 21 | critical ratio on one ring; on two coupled rings | 2.667; 1.74 | 2.667; 1.745 | M08, 6.2 |
| **Paper 22** | **critical ratio on one-way networks with 6 neighbours** | **5** | **5.449** | M08, 3.4 |
| Nowak & May (1992) | cooperators in the chaotic regime | 0.318 | 0.316 | M08, 4.1 |
| Szabó & Tőke (1998) | critical temptation on the square lattice | 1.0358 | 1.034 | M08, 4.2 |
| Paper 29 | largest possible cost-to-risk ratio, groups of 6 | 0.3456 | 0.3456 | M09, 2.4 |
| Paper 28 | time share of the most frequent of 24 strategies | 0.221 | 0.220 | M09, 5.4 |
| Paper 30 | smallest effective penalty in a voluntary game | 0.2 | 0.198 | M09, 4.5 |
| Paper 5 | synergy factor at which cooperators survive on a lattice | 3.74 | 3.73 | M09, 7.2 |
| Paper 34 | best ratio of endowments of unequal partners | 2.19 | 2.188 | M09, 6.2 |
| Paper 40 | critical temperature of the Battle of the Sexes | 0.729 | 0.7288 | M10, 3.3 |
| Paper 45 | confidence of the payoff table for Go programs | 0.78 | 0.784 | M10, 7.4 |
| Paper 45 | games per entry of the poker table | 886,000 | 886,255 | M10, 7.4 |
| Paper 47 | steps until two learners come to rest | about 600 | 590 | M10, 4.3 |
| Paper 47 | points of the periodic orbit at a high learning rate | 4 | 4 | M10, 4.3 |
| Barfuss & Meylahn (2023) | learners that end in win-stay lose-shift, no sampling noise | at most 40 to 50% | 42% | M10, 5.7 |
| Barfuss & Meylahn (2023) | the same with sampling noise | above 80% | 98% | M10, 5.7 |
| Guo et al. (2023) | defecting bots per person that make everybody cooperate | 0.4 | 0.3998 | M10, 6.3 |

![Published values and our values](../figures/fig02_reproductions.png)

**Figure 2.** Deviation of our value from the published one for 31 entries of the register (the entry with the published value 0 cannot be shown). Grey bars: tolerance. For the two results of Barfuss & Meylahn, which are given as ranges, $0.45$ and $0.9$ stand for the published values.

Of the 32 entries 31 agree within their tolerance. The exception is explained next.

## 2.4 The entry that does not agree

Su, Allen & Plotkin (2022, paper 22) give the condition $b/c \gt k-1$ for cooperation on large one-way networks in which behaviour is copied along the direction of the donations. For $k=6$ this is $5$. Our exact calculation for large random networks converges to $3+\sqrt6=5.449$.

Neither number is a mistake. The paper uses pair approximation, a standard method that treats the neighbours of a pair as independent. Module 08, Section 3.4, solves the same limit exactly by following ancestral lines, and finds $1/\lambda$ with $\lambda=1-\sqrt{1-2/k}$. For large $k$ this grows like $k-\frac12$, while the approximation gives $k-1$. The difference of half a unit does not change the message of the paper, but it matters when a simulation with $k=6$ is compared with the formula.

*The lesson.* "Theory" in a paper can mean an exact result, a limit, or an approximation. Note which one it is before comparing.

## 2.5 What we learned from disagreements on the way

Several other entries agreed only at the second attempt. The reasons are more instructive than the agreement.

1. **A rest point that is not one (paper 47).** At a learning rate of $0.8$ the actor–critic learners of the paper stop in a corner, because a probability has become exactly 1 in the computer. We store logarithms of probabilities, so this cannot happen. The usual criterion, a change below $10^{-6}$ per step, still ends our run after 63 steps in the same corner. If the run is continued, the learners leave it again (Module 10, Section 4.3). The regime depends on number format and stopping rule.
2. **Average per group or per player (paper 45).** The formula for payoff tables with several players averages over groups. It is a legitimate definition, but not the fitness that evolutionary dynamics needs (Module 10, Section 7.2).
3. **A missing parameter (paper 28).** The main text does not give the strength of selection behind its figure. We scanned it and found that $w=0.7$ gives the printed frequencies within four percentage points, most of them within one. Agreement after fitting one parameter to many numbers is evidence, but weaker than agreement without fitting.
4. **A letter in a formula (paper 10).** One printed formula contains the temptation entry of a matrix where the definition requires the punishment entry. Deriving a formula is the best way to notice such things (Module 07, Section 2.2).
5. **Settings behind a percentage (Barfuss & Meylahn 2023).** Without sampling noise, 31%, 37% and 42% of our learners end in win-stay lose-shift for three choices of learning rate and exploration. Such a percentage describes a set of starting points and settings as much as it describes a game.

## 2.6 Results that are not a single number

Some claims are qualitative. These we checked by looking for the same pattern.

| Source | Claim | Our check | Where |
|---|---|---|---|
| Paper 16 | almost all random graphs amplify selection under birth–death updating and suppress it under death–birth updating | all connected graphs: with 6 nodes 100 of 112 amplify in the first case, 107 suppress in the second; with 7 nodes 792 and 849 of 853 | M08, 1.5 |
| Paper 33 | defectors who do not punish protect punishing cooperators against punishing defectors | a cluster of 900 with a protective layer conquers a lattice, a cluster of 6400 without it disappears | M09, 7.5 |
| Paper 35 | on a lattice an exit payoff up to about 0.52 lets cooperators, defectors and exiters coexist | coexistence between 0.04 and 0.48, exiters alone from 0.52 | M09, 7.4 |
| Paper 28 | antisocial punishment removes the benefit of punishment | cooperation falls from 90% to 32% when all 24 strategies are allowed | M09, 5.4 |
| Paper 44 | regularised learners in zero-sum games return again and again close to their start | conserved quantity and recurrence of the orbit | M10, 2.3 |
| Paper 36 | the environment and the strategies chase each other in ever slower cycles | heteroclinic cycle in logarithmic coordinates | M01, 5.7 |

## 2.7 What we could not check

| Papers | Reason |
|---|---|
| 2, 8, 9, 27, 43, 49 | only the abstract was accessible to us; statements from these papers are marked in the notes |
| 12, 14 | experiments with people; we compared models with their published results |
| 42, 46 | agents with deep neural networks; we reproduced the structure of the arguments with small models |
| 48 | language models; the services change, and exact repetition is impossible without the original versions |
| 1, 4, 5, 6, 7 | reviews; single results from them are contained in the tables |

The remaining papers (10, 15, 17, 24, 26, 31, 32, 37, 38, 41) enter through derivations and tests in the modules, without a separate number in the register.

## 2.8 How to reproduce a paper

1. **Choose one number or one curve**, not the whole paper. Prefer a result that you can state in one sentence.
2. **Fill in the model sheet** of Section 1.2 from the text. Mark every item that the paper does not specify. Look for it in the supplement and in published code.
3. **Compute a limiting case** first, by hand if possible.
4. **Write your tolerance down**, then run.
5. **If it does not agree**, suspect in this order: your program; a convention (sum or average, time unit, normalisation); a parameter that is not stated; the difference between approximation and exact result; and only at the end the paper.
6. **Test the suspicion.** Change the convention in question and see whether the published value appears. A single matching number can be a coincidence; check a second one.
7. **Write to the authors** if a doubt remains, with a short and friendly description of what you did. A question is better than an accusation, and in most cases there is a detail that you have missed.

## Key takeaways

- 31 of 32 published values are reproduced by independent code. The exception compares an approximation with an exact limit.
- Disagreements came from stopping rules, definitions of averages, missing parameters and a letter in a formula. None of them changes the main message of a paper.
- A register of claims with values, tolerances and functions keeps reproductions alive when the code changes.
- Say openly what was not checked, and which statements rest on an abstract.

**Code.** `reproduce.Entry`, `reproduce.table`, `reproduce.ENTRIES` in `src/projects/`; run `python -m projects.reproduce`. **Tests.** Every exact entry of the register, including the known exception.
