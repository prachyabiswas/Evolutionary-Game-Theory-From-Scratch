# 07 · Cyclic Dominance in Space

**Goal.** Three strategies that beat each other in a cycle cannot live together for long in a small well-mixed population, but they can on a lattice. We derive the balance of the rate equations, measure extinction times, meet the "law of the weakest", and see how a few shortcuts turn local patterns into global oscillations.

## 7.1 The invasion model

Szolnoki et al. (2014, paper 3) review cyclic dominance in biology and in social dilemmas: side-blotched lizards, strains of bacteria that produce or resist a poison, or cooperators, defectors and loners (Module 09). The simplest model contains only invasions. Species $i$ replaces its prey $i+1$ (modulo 3) at the rate $z_i$ when the two meet:

- species 0 replaces species 1 at rate $z_0$,
- species 1 replaces species 2 at rate $z_1$,
- species 2 replaces species 0 at rate $z_2$.

**Rate equations.** In a large well-mixed population the shares $x_i$ obey

$$
\dot x_i = x_i\thinspace(z_i x_{i+1} - z_{i-1}x_{i-1}) .
$$

**Balance.** All three terms in brackets vanish when $z_i x_{i+1} = z_{i-1}x_{i-1}$ for every $i$. The solution is

$$
x_0^\ast : x_1^\ast : x_2^\ast = z_1 : z_2 : z_0 .
$$

The density of a species is given by the rate *of its prey*, not by its own rate.

**No attraction.** The quantity

$$
H = x_0^{\thinspace z_1}\thinspace x_1^{\thinspace z_2}\thinspace x_2^{\thinspace z_0}
$$

is constant along every solution. To see this, divide the equation for $x_i$ by $x_i$ and add the three equations with the weights $z_1$, $z_2$, $z_0$: all terms cancel in pairs. The orbits are closed curves around the balance point, as in the zero-sum case of Module 04. Nothing pulls the population back after a random fluctuation.

## 7.2 Finite populations: extinction and the law of the weakest

In a finite population random fluctuations move the state from one closed orbit to the next, until it hits the boundary. Then one species is lost, and of the other two the former prey of the lost species wins. A single species remains. The mean time to the first extinction grows in proportion to $N$ (paper 3). Our simulations with equal rates:

| $N$ | 50 | 100 | 200 | 400 |
|---|---|---|---|---|
| Mean time to the first extinction (sweeps) | 25 | 58 | 112 | 219 |
| divided by $N$ | 0.51 | 0.58 | 0.56 | 0.55 |

**Who survives?** One would bet on the strongest species. The simulation says the opposite. For $z = (1, 0.5, 0.75)$ and 300 individuals, 400 runs end with

| Survivor | species 0 ($z=1$) | species 1 ($z=0.5$) | species 2 ($z=0.75$) |
|---|---|---|---|
| Share of runs | 2% | 86% | 12% |

The **weakest** species wins most of the time. This "law of the weakest" (Frean & Abraham 2001; Berr et al. 2009; paper 3) has a simple reason. At the balance point species 0, the *predator* of the weak species 1, has the smallest density, $z_1/(z_0+z_1+z_2) = 0.22$. It is therefore the most likely one to disappear first. When it is gone, species 1 has no enemy left and removes species 2.

A practical consequence: making a competitor weaker can help it, because it first reduces the enemy of that competitor.

## 7.3 On a lattice all three persist

On a lattice a species that dies out in one place survives in another and returns from there. Neighbouring regions run through the cycle at different times, and the fluctuations average out. Figure 6b (Chapter 06) shows a snapshot: moving fronts and patches, but no global rhythm.

The densities are close to the balance of the rate equations. For $z = (1, 0.5, 0.75)$ on $100\times100$ sites we measured $(0.215, 0.319, 0.466)$; the rate equations give $(0.222, 0.333, 0.444)$. The extinction time grows so fast with the size of the lattice that we have never seen an extinction on lattices of this size.

Paper 3 concludes that for biodiversity it is not only the limited number of partners that matters but the *explicit position in space*. This is a difference to cooperation, where a limited number of partners was enough to create clusters.

## 7.4 Shortcuts synchronise the cycle

What happens if some links lead to distant places? We rewire a share of the links of the lattice at random and keep the number of neighbours (Figure 6c).

| Share of rewired links | 0 | 0.04 | 0.07 | 0.1 | 0.15 | 0.2 | 0.3 | 0.5 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| standard deviation, 25,600 sites | 0.021 | 0.023 | 0.052 | 0.138 | 0.213 | 0.263 | 0.311 | 0.248 | extinct |
| standard deviation, 3,600 sites | 0.046 | 0.068 | 0.103 | 0.138 | 0.230 | extinct | extinct | extinct | extinct |

Up to a few percent of shortcuts the densities are nearly constant, and the remaining fluctuations shrink with the size of the lattice. Between 5% and 10% the picture changes: the whole population begins to oscillate with an amplitude that does *not* shrink with size. With more shortcuts the swings become so large that a species dies out, first in the smaller system. ("Extinct" means that a species was lost during the first 1000 sweeps, before the measurement started.)

Paper 3 describes the general pattern: with increasing long-range randomness the population passes from a stationary state to global oscillations and then to extinction. When a link can be cut by the losing player, the same sequence of phases is found in a network that evolves together with the strategies.

## 7.5 Mobility (paper 3)

If individuals move, the effect is similar. Reichenbach, Mobilia & Frey (2007) studied species that compete, reproduce into empty sites and exchange places with neighbours. For small mobility the lattice fills with rotating spirals, and all three species live together. The spirals become larger as mobility increases. At a critical mobility, about $4.5\times10^{-4}$ for equal rates in units of the system area per generation, the spirals outgrow the system, and diversity is lost. Paper 3 shows how the size of the spirals follows from a partial differential equation of Ginzburg-Landau type, and how a higher rate of competition breaks the spirals into smaller pieces, which favours diversity.

## 7.6 Cyclic dominance in social dilemmas

Cycles are not limited to animals. They appear in social dilemmas as soon as there is a third option:

- cooperators, defectors and **loners** in optional games (Module 09);
- cooperators, defectors and **punishers**;
- ALLD, Tit-for-Tat and ALLC in repeated games (Module 06, Chapter 05).

The results of this chapter apply there directly: in a small mixed group one strategy will win, often the one that looks weakest, while in space all three can coexist in moving patterns.

## Key takeaways

- In the invasion model the density of each species is proportional to the invasion rate of its prey, and orbits are closed.
- Small well-mixed populations lose two species after a time of order $N$; the weakest species is the most likely survivor.
- Lattices preserve all three species; long-range links and mobility synchronise the population and finally destroy diversity.

**Code.** `simulate.cyclic_invasion` in `src/spatial/` works on any graph, including the complete graph for well-mixed populations. **Tests.** The weakest species survives most often, and the densities on a lattice agree with the rate equations.
