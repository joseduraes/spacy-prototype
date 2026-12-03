"""STEP 4 tests.  Run:  pytest tests/test_evaluate.py -v"""
import pytest

from vcp.evaluate import SLOTS, evaluate


def cmd(**kw):
    return {s: kw.get(s) for s in SLOTS}


def test_evaluate():
    expected = [cmd(intent="turn_on", device="luz", room="sala"), cmd(intent="turn_off", device="forno")]
    predicted = [cmd(intent="turn_on", device="luz", room=None), cmd(intent="turn_off", device="forno")]
    r = evaluate(expected, predicted)
    assert r["n"] == 2
    assert r["exact_match"] == pytest.approx(0.5)
    assert r["slot_accuracy"]["intent"] == pytest.approx(1.0)
    assert r["slot_accuracy"]["room"] == pytest.approx(0.5)
    assert set(r["slot_accuracy"]) == set(SLOTS)
    assert r["errors"] == [{"index": 0, "slot": "room", "expected": "sala", "predicted": None}]


def test_evaluate_empty():
    r = evaluate([], [])
    assert r["n"] == 0 and r["exact_match"] == 0.0 and r["errors"] == []
