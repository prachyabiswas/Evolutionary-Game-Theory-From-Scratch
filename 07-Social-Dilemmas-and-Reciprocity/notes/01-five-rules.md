# 01 · Five rules for the evolution of cooperation

**Goal.** See why selection opposes cooperation in a well-mixed population, find the one condition that every solution must satisfy, and derive the five classical mechanisms from it.

## 1.1 The problem

In the **donation game** a cooperator pays a cost $c$ so that the co-player receives a benefit $b \gt c$. A defector does nothing. Two cooperators earn $b - c$ each, two defectors earn 0, and yet

- in a well-mixed infinite population $\dot x = -c \thinspace x(1-x)$: cooperation vanishes, whatever the benefit (Module 04);
- in a small population it is even worse, because the benefit goes to a competitor (Module 06).

Something must be added to the model. Nowak (2006) collected the additions that work in five **mechanisms**: direct reciprocity, indirect reciprocity, kin selection, group selection and network reciprocity.

## 1.2 One condition behind all of them

Let $a_C$ be the average probability that a *cooperator* receives help in an interaction, and $a_D$ the same for a *defector*. Their expected payoffs are $b a_C - c$ and $b a_D$, so cooperators do better if and only if

$$
b \thinspace (a_C - a_D) \gt c .
$$

The difference $a = a_C - a_D$ is the **assortment** of help. In a well-mixed population everybody receives help equally often, $a = 0$, and the inequality fails. *Every mechanism for cooperation is a way to make help reach cooperators more often than defectors.* Jusup et al. (2022, paper 6) identify this positive assortment as the crucial feature that the five mechanisms have in common.

| Mechanism | What creates the assortment | $a$ | Condition |
|---|---|---|---|
| Direct reciprocity | we meet again with probability $w$ | $w$ | $b/c \gt 1/w$ |
| Indirect reciprocity | I know your reputation with probability $q$ | $q$ | $b/c \gt 1/q$ |
| Kin selection | we are related, coefficient $r$ | $r$ | $b/c \gt 1/r$ |
| Group selection | groups of size $n$ compete, $m$ groups | $m/(n+m)$ | $b/c \gt 1 + n/m$ |
| Network reciprocity | I have only $k$ neighbours | effectively $1/k$ | $b/c \gt k$ |

The following sections derive the entries one by one.

## 1.3 Direct reciprocity: I help you, you help me

Two players meet repeatedly; after each round another one follows with probability $w$ (Trivers 1971; Axelrod & Hamilton 1981). Reciprocators help a new partner and then repeat the partner's last move.

*Can a defector invade reciprocators?* Per round, a reciprocator among reciprocators is always helped, $a_C = 1$. A defector is helped once, in the first of on average $1/(1-w)$ rounds, so $a_D = 1 - w$. Hence $a = w$ and reciprocity is stable if $bw \gt c$.

Chapters 05 and 06 study what happens when strategies are more refined, players make mistakes and the game itself changes.

## 1.4 Indirect reciprocity: I help you, somebody helps me

Players meet only once, but they talk (Nowak & Sigmund 1998, 2005). Discriminators help everybody except those known to be defectors. If a co-player's reputation is known with probability $q$, a defector is still helped with probability $1 - q$, so $a = 1 - (1 - q) = q$.

The simple formula hides the difficult part: how are reputations assigned, and who protects them against errors and abuse? Chapter 07 is devoted to this question.

## 1.5 Kin selection: I help my genes

A gene for helping is shared by a relative with probability $r$ above chance: $\frac{1}{2}$ for full siblings, $\frac{1}{8}$ for cousins. Then help reaches carriers of the gene more often by $a = r$, which gives Hamilton's (1964) rule $rb \gt c$.

## 1.6 Group selection: we are better than they are

Consider $m$ groups with at most $n$ members (Traulsen & Nowak 2006). Members interact within their group. Occasionally a full group splits and replaces another group. If splitting is rare, a mutation is first decided *within* its group and then *between* groups, and both contests are Moran processes of Module 06.

*Within the group.* The disadvantage of a cooperator is $\kappa = c + b/(n-1)$. For weak selection

$$
\rho_{within} \approx \frac{1}{n} \left[ 1 - \frac{\beta}{2} (n-1) \kappa \right] = \frac{1}{n} \left[ 1 - \frac{\beta}{2} \left( (n-1) c + b \right) \right] .
$$

*Between groups.* A cooperative group earns $b - c$ per head and a selfish one 0, so

$$
\rho_{between} \approx \frac{1}{m} \left[ 1 + \frac{\beta}{2} (m-1)(b - c) \right] .
$$

*Together.* The product exceeds the neutral value $1/(nm)$ if $(m-1)(b-c) \gt (n-1)c + b$. Collecting terms gives $b(m-2) \gt c(m + n - 2)$, that is

$$
\frac{b}{c} \gt 1 + \frac{n}{m-2} ,
$$

which becomes $1 + n/m$ for many groups. Small groups and many of them favour cooperation. The test `test_group_selection_condition_from_two_moran_processes` confirms the exact expression.

## 1.7 Network reciprocity: my neighbours are like me

If offspring or imitators settle next to their models, cooperators end up in clusters and help each other. For regular networks with $k$ neighbours, death–birth updating and weak selection the condition is $b/c \gt k$ (Ohtsuki et al. 2006). Its derivation needs the methods of Module 08.

## 1.8 Worked example

Let $b/c = 3$. Cooperation can evolve if

- the average relationship lasts more than 1.5 rounds, $w \gt 1/3$;
- reputations are known in more than a third of all encounters;
- helpers and recipients are at least half siblings plus a little, $r \gt 1/3$;
- groups are less than twice as numerous in members as there are groups, $n \lt 2m$;
- players have one or two neighbours. An ordinary square lattice with $k = 4$ is not sufficient.

## 1.9 Do the mechanisms work for people?

Rand & Nowak (2013, paper 2) review laboratory experiments and field studies for each of the five mechanisms. We could consult only the abstract. It adds one more observation: people also cooperate in anonymous one-shot encounters, where no mechanism is apparent, and the authors argue that this reflects cooperative habits learned in repeated and public interactions, carried over to situations in which they do not pay.

## Key takeaways

- Cooperation evolves if $b(a_C - a_D) \gt c$: help must reach helpers more often than others.
- The five mechanisms are five sources of this assortment, with $a = w, q, r, m/(n+m)$ and $1/k$.
- The group-selection rule is the product of two fixation probabilities.

**Code.** `reciprocity.scaling`. **Tests.** `test_scaling_and_deficit.py` (critical ratios, group selection).
