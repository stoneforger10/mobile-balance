import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/brief.txt").read_bytes()
PATH = "stoneforger10/mobile-balance/" + "a" * 40 + "/fixtures/brief.txt"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
MODEL = {"loads": [[-3, 4], [1, 2]], "pockets": [[3, 2], [5, 2], [7, 1]]}


@pytest.fixture
def balance(direct_deploy):
    contract = direct_deploy(str(ROOT / "contracts/MobileBalance.py"))
    return contract, sys.modules[type(contract._instance).__module__]


def mock(vm, model=MODEL, *, tampered=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tampered else b"")},
    })
    vm.mock_llm(".*MOBILE BALANCE BRIEF.*", json.dumps({"model": model}))


def test_returns_minimum_cost_and_number_of_ties(balance, direct_vm):
    contract, _ = balance
    mock(direct_vm)
    result = contract.balance(PATH, DIGEST)
    assert direct_vm.run_validator()
    assert result["source"].encode() == SOURCE
    assert result["model"] == MODEL
    assert result["status"] == "BALANCED"
    assert result["initial_moment"] == -10
    assert result["counterweights"] == result["optimal_placements"] == 2
    assert result["placement"] == [0, 2, 0]


def test_validator_rejects_changed_capacity_and_source(balance, direct_vm):
    contract, _ = balance
    mock(direct_vm)
    contract.balance(PATH, DIGEST)
    mock(direct_vm, {"loads": MODEL["loads"][::-1], "pockets": MODEL["pockets"][::-1]})
    assert direct_vm.run_validator()
    mock(direct_vm, {**MODEL, "pockets": [[3, 2], [5, 1], [7, 1]]})
    assert not direct_vm.run_validator()
    mock(direct_vm, tampered=True)
    assert not direct_vm.run_validator()


def test_unresolved_brief_withholds_plan(balance, direct_vm):
    contract, _ = balance
    mock(direct_vm, None)
    result = contract.balance(PATH, DIGEST)
    assert result["status"] == "UNRESOLVED"
    assert "placement" not in result
    assert direct_vm.run_validator()


def test_search_matches_enumeration_for_signed_positions(balance):
    _, module = balance
    arms = [-4, -1, 2, 5]
    for capacities in product(range(1, 3), repeat=len(arms)):
        pockets = list(zip(arms, capacities))
        placements = list(product(*(range(cap + 1) for cap in capacities)))
        for initial in range(-12, 13):
            loads = [[1 if initial > 0 else -1, abs(initial)]] if initial else [[-1, 1], [1, 1]]
            residuals = [abs(initial + sum(arm * count for arm, count in zip(arms, place)))
                         for place in placements]
            balanced = [place for place, residual in zip(placements, residuals) if residual == 0]
            result = module.solve(loads, pockets)
            if balanced:
                cost = min(map(sum, balanced))
                optima = [place for place in balanced if sum(place) == cost]
                assert result == {"status": "BALANCED", "initial_moment": initial,
                                  "counterweights": cost, "optimal_placements": len(optima),
                                  "placement": list(min(optima))}
            else:
                assert result == {"status": "UNBALANCEABLE", "initial_moment": initial,
                                  "minimum_residual": min(residuals)}
