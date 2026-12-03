"""STEP 4: How good is the parser?

Metrics:
- intent accuracy: share of commands with the right intent
- slot accuracy:   for each slot (device, room, time, ...), the share of commands
                   where predicted == expected (None == None counts as correct)
- exact match:     share of commands where EVERY field is right (the strict one)

Run the tests for this step:  pytest tests/test_evaluate.py -v
"""
from __future__ import annotations

SLOTS = ["intent", "device", "room", "time", "day", "in_minutes", "value", "unit"]


def evaluate(expected: list[dict], predicted: list[dict]) -> dict:
    """Compare two equally long lists of command dicts.

    Return:
    {
      "n": 40,
      "exact_match": 0.85,
      "slot_accuracy": {"intent": 0.95, "device": 0.975, ...},   # one key per SLOTS item
      "errors": [  # one entry per wrong field, for error analysis
          {"index": 3, "slot": "room", "expected": "sala", "predicted": None},
      ],
    }
    If the lists are empty, return n=0, accuracies 0.0 and no errors.
    """
    # TODO
    raise NotImplementedError
