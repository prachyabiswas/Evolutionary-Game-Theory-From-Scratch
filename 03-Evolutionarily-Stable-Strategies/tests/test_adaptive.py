"""Tests for adaptive dynamics of continuous strategies."""

import numpy as np
import pytest

from ess.adaptive import ContinuousSnowdrift, classify_singular, simulate_traits, singular_strategies

STABLE = ContinuousSnowdrift(b1=7, b2=-1.5, c1=4.6, c2=-1.0)
BRANCHING = ContinuousSnowdrift(b1=6, b2=-1.4, c1=4.56, c2=-1.6)


def test_singular_strategy_formula_and_type():
    assert STABLE.singular() == pytest.approx(0.6)
    assert BRANCHING.singular() == pytest.approx(0.6)
    assert STABLE.classify() == "continuously stable strategy"
    assert BRANCHING.classify() == "evolutionary branching point"


@pytest.mark.parametrize("game", [STABLE, BRANCHING])
def test_numerical_search_agrees_with_the_formula(game):
    found = singular_strategies(game.invasion_fitness, np.linspace(0.05, 0.95, 19))
    assert len(found) == 1
    x, kind = found[0]
    assert x == pytest.approx(game.singular(), abs=1e-6)
    assert kind == game.classify()


def test_gradient_is_the_slope_of_invasion_fitness():
    h = 1e-6
    for x in (0.1, 0.4, 0.9):
        slope = (STABLE.invasion_fitness(x + h, x) - STABLE.invasion_fitness(x - h, x)) / (2 * h)
        assert slope == pytest.approx(float(STABLE.gradient(x)), abs=1e-5)


def test_four_types():
    assert classify_singular(-1, -1) == "continuously stable strategy"
    assert classify_singular(1, -1) == "evolutionary branching point"
    assert classify_singular(-1, 1) == "Garden of Eden"
    assert classify_singular(1, 1) == "repeller"


def test_mutants_on_both_sides_invade_a_branching_point():
    x = BRANCHING.singular()
    for dy in (-0.1, -0.02, 0.02, 0.1):
        assert BRANCHING.invasion_fitness(x + dy, x) > 0
        assert STABLE.invasion_fitness(x + dy, x) < 0


def test_simulation_converges_to_the_stable_strategy():
    _, traits = simulate_traits(STABLE, x0=0.3, population=1000, generations=15000, rng=1)
    assert traits[-1].mean() == pytest.approx(0.6, abs=0.05)
    assert traits[-1].std() < 0.05
