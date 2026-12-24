# 06 · Open Questions and Writing a Paper

**Goal.** Find a question of your own, check whether it is already answered, and turn a finished study into a short paper with claims that the results can carry.

## 6.1 Where the field sees its gaps

Two recent overviews are good places to look for questions.

**Traulsen & Glynatsi (2023, paper 7)** analysed 7758 publications on evolutionary game theory and asked where the field should go. Points that can be turned into projects:

- *Beyond cooperation.* "Cooperation" is a keyword of about one fifth of all papers. The authors suggest complex interactions, cyclic dynamics, games with several actors and polarisation as alternatives.
- *Choice of strategies.* A model cannot explain the absence of a behaviour that it never contained. They recommend sets of strategies defined by a rule, such as all memory-one strategies, instead of a few interesting ones picked by hand. (Module 09 showed how the conclusion about punishment changes when all 24 strategies are allowed.) In finite populations even dominated strategies can change the outcome.
- *Dynamics and data.* Most comparisons with experiments use final levels. The time course is rarely compared, although several models can agree in the level and differ in the path.
- *Artificial agents that meet each other.* Old problems such as equilibrium selection return, but the dynamics that leads to an equilibrium may be a new one.
- *Reproducibility*, the subject of Chapter 02.

**Barfuss et al. (2025)** describe the common ground of evolutionary game theory, multi-agent learning and complex systems. They name five directions: the theory of learning dynamics; complex phenomena such as several stable states and hysteresis; realistic cognition; large and heterogeneous collectives; and changing environments.

Both overviews agree in one warning: a game is not always the best model, and a mathematical result is not advice for the real world.

## 6.2 Ten questions with a first experiment

Each question extends a model of this repository. The first experiment should take days, not months. **We have not checked all of them against the literature**; that is the first task for anybody who picks one.

| Question | First experiment | Start from |
|---|---|---|
| 1. Do satisfied players build clusters on networks with triangles, and does this help in the Prisoner's Dilemma? | repeat Figure 3 for aspiration on a triangular lattice | `rules`, Module 08 |
| 2. Which update rule describes people in Stag Hunts on networks? | compute the likelihood of published decisions under the three rules of Chapter 03 | `rules`, Module 05 |
| 3. How long does coexistence last on a lattice if neighbours are observed late? | add a delay to `simulate.imitation` and measure lifetimes | `delay`, `spatial` |
| 4. What happens if some players are informed quickly and others slowly? | two groups with delays 0 and $\tau$; vary the share of slow players | `delay` |
| 5. Do published results on spatial group games survive rare exploration? | repeat one phase diagram with rates from $10^{-7}$ to $10^{-2}$ | `groups`, Chapter 05 |
| 6. Where does a lattice reduce the *welfare gap* instead of raising cooperation? | map the social efficiency deficit (paper 11) over the plane of dilemmas, lattice against mixed population | `reciprocity.deficit`, `rules` |
| 7. Can learners find the norms of the leading eight without being told? | Q-learning over assessment rules in small groups | Modules 07 and 10 |
| 8. Does a delay in noticing defection destroy reciprocity between learners? | memory-one learners who see the action of two rounds ago | `learners.social` |
| 9. How many bots are needed if people recognise them with probability $q$? | extend the threshold of Module 10, Section 6.3 | `learners.hybrid` |
| 10. Does a network of learners avoid the collapse of a shared resource better than a pair? | tipping environment with more than two agents | `learners.temporal` |

## 6.3 Choosing one

A first project should pass these tests:

1. The first figure can be made within a week.
2. There is a baseline with a known answer (Chapter 01).
3. The answer is interesting whichever way it falls.
4. One quantity decides, and you can say what value would prove you wrong.
5. You know somebody who will read the draft critically.

Prefer a small question that can be answered completely to a large one that can only be touched.

## 6.4 Is it already known?

1. Start with two or three closely related papers. Follow their references backwards and the papers that cite them forwards.
2. Search with synonyms. Delay is also called time lag, latency or outdated information; loners are also called volunteers, abstainers, non-participants or exiters.
3. Make a table with one line per paper: question, model, update rule, result, *difference from our question*.
4. Stop when new searches return papers that are already in the table.

The closest papers that we found for the three studies:

| Study | Closest papers | What they do differently |
|---|---|---|
| A, update rules | Roca et al. (2009) | imitation rules only |
| | Du, Wu & Wang (2015) | aspiration, weak selection only |
| | Amaral & Javarone (2018) | mixtures of imitation and logit players, no aspiration |
| B, old news | Mohamadichamgavi & Broom (2024) | fate of a single mutant, very small populations, no oscillations |
| C, exploration | Szabó & Hauert (2002) | optional Prisoner's Dilemma on a lattice, no exploration |
| | Jeong et al. (2014) | optional games on cycles, rare mutation |
| | Shen et al. (2025) | group game, exploration as a tool against finite-size effects |

Such a table is the *beginning* of a review. "To our knowledge" is an honest phrase only after a serious search.

## 6.5 The parts of a paper

| Part | Question it answers | Guideline |
|---|---|---|
| Title | What is it about? | contains the factor and the effect, no question mark needed |
| Abstract | What was asked, done, found, and why does it matter? | 150 to 200 words, at least one number |
| Introduction | What is known, what is missing, what do we do? | the gap stands at the end of the first page |
| Model | Could the reader program it? | the model sheet in sentences, all parameters |
| Results | What did we find? | one message per figure; begin with the baseline |
| Discussion | What does it mean, and where does it end? | limits before outlook |
| Methods, data, code | Can it be repeated? | run lengths, sizes, seeds, archive with version |

Write in this order: figures, results, model, discussion, introduction, abstract, title.

**An abstract, sentence by sentence.** Study B could be summarised like this:

> *(Setting)* In many social and biological situations two behaviours coexist because the rarer one is more successful. *(Gap)* Theory for infinite populations predicts that this coexistence is stable as long as information about the population is not too old, but real groups are finite. *(What we do)* We study a Snowdrift game in which players compare payoffs that are computed from an outdated composition of the population. *(Theory)* We calculate the variance of the shares and find that it diverges at the critical delay at which an infinite population starts to oscillate. *(Main result)* The mean lifetime of coexistence grows exponentially with population size, but at the critical delay the growth rate is more than four times smaller than without delay; 40 players lose coexistence after about 100 instead of 26,000 rounds of updating. *(Meaning)* A mixture that is stable in theory can therefore be short-lived in a small group with slow news.

It contains the question, the method, two numbers and a modest conclusion. It does not contain the words "first", "novel" or "paradigm".

## 6.6 Figures

- One message per panel, written as its title or in the first sentence of the caption.
- Axes with names and units; the same colour means the same thing in all figures.
- Theory as lines, simulations as symbols, error bars with an explanation of what they show.
- Colours that remain distinguishable for colour-blind readers. All figures of this repository use the palette of Okabe and Ito from `common/egtplot`.
- Readable at the printed size: a single column is about 8.5 cm wide, and letters should be 7 points or larger there. For print, save a vector file (`fig.savefig("fig.pdf")`).
- A caption that can be understood without the text, with all parameters.
- The script and the data behind every figure are stored together.

## 6.7 How strong may a claim be?

| Evidence | Wording |
|---|---|
| a few simulations | "in our simulations we observe" |
| a scan of parameters and sizes | "for all parameters that we tested" |
| an approximation that agrees with simulations | "the approximation explains" |
| a derivation under stated conditions | "for large $N$ we find" |
| a proof | "we prove" |

Three frequent overstatements deserve attention.

- *From one rule to all rules.* Chapter 03 shows how a result for imitation fails for learning.
- *From absence to impossibility.* "Cooperators died out in our runs" is not "cooperation cannot survive". The lattice may be too small or the start unsuitable (Module 09, Section 7.5).
- *From models to people.* Paper 7 advises against comparing only the average level of cooperation in an experiment with a simulation without comparing the dynamics.

A negative or partial result is a result. Study A found no benefit of the lattice in the Prisoner's Dilemma, Study B a formula that fails near the critical point, and Study C a comparison that was misleading before it was repaired. All three facts belong in the paper.

## 6.8 From the three studies to papers

| Study | What stands | What is missing |
|---|---|---|
| A | equal conditions, two exact checks, map of the plane | networks with triangles, larger lattices, several aspiration levels, replicates for thresholds |
| B | variance formula and cycle with tests, lifetimes | unequal equilibrium shares, a theory of lifetimes near the critical delay, structured populations |
| C | fair control, scan of exploration and temptation | larger lattices, other networks, explanation of the mean payoff, dependence on the loner's income |

## 6.9 Before submission

- [ ] Every number in the text is produced by a script; figures and text agree.
- [ ] Somebody else has run the code on another computer.
- [ ] The literature table is complete; the closest papers are discussed fairly.
- [ ] Limits are stated in the discussion, not only known to the authors.
- [ ] Code and data are in a public archive with a version number and a licence.
- [ ] All authors have contributed and approved the text.
- [ ] The rules of the journal are followed, including those on preprints, data availability and the use of AI tools.
- [ ] A colleague from outside the topic understands the abstract.

## Key takeaways

- Good questions lie where a model of this course is extended by one realistic feature and a baseline is known.
- Check the literature with synonyms and keep a table of differences. Similar work is not a disaster; it is the baseline.
- Write figures first and the title last. Let the evidence choose the verbs.
- Report limits and failed predictions together with the successes.

**Code.** All studies start from `src/projects/`; figures use `common/egtplot`. **Tests.** See the previous chapters.
