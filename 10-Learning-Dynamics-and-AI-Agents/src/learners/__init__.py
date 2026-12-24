"""Learning agents seen through evolutionary dynamics.

- ``mutation``   replicator-mutator equation, thresholds, delay together with mutation
- ``hedge``      learning with full information: regret, cycles and chaos in repeated play
- ``bandits``    learning from own payoffs: Cross learning, Q-learning, EXP3, leniency, gradient learners
- ``temporal``   temporal-difference learners in environments with states, deterministic limit and batches
- ``social``     learners in social dilemmas: tipping environments, inequity aversion, repeated games
- ``hybrid``     committed agents, bots and learners among imitators
- ``empirical``  payoff tables and strategies estimated from recorded play
"""

__all__ = ["mutation", "hedge", "bandits", "temporal", "social", "hybrid", "empirical"]
