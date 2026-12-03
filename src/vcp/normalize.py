"""STEP 3b: Turn what the user said into clean values.

"às oito"           -> "08:00"
"às onze da noite"  -> "23:00"
"às 7h30"           -> "07:30"
"daqui a meia hora" -> 30   (minutes)
"amanhã"            -> "tomorrow"
"21 graus"          -> (21, "graus")

Pure Python: no spaCy needed here, so these tests run fast.
Run the tests for this step:  pytest tests/test_normalize.py -v
"""
from __future__ import annotations

import re

from vcp.lexicon import NUMBER_WORDS


def to_number(word: str) -> int | None:
    """"8" -> 8, "oito" -> 8, "Oito" -> 8, "meia" -> None (handled elsewhere), "abc" -> None."""
    # TODO: str.isdigit() and NUMBER_WORDS
    raise NotImplementedError


def parse_clock(text: str) -> str | None:
    """Normalise a clock expression to "HH:MM" (24-hour clock).

    - "às 7h30" -> "07:30", "às 21h" -> "21:00"  (regex: (\\d{1,2})h(\\d{2})?)
    - "às oito" -> "08:00"
    - "às onze da noite" -> "23:00", "às três da tarde" -> "15:00"
      (add 12 for "tarde"/"noite" when the hour is < 12)
    - "às sete da manhã" -> "07:00"
    Return None if it can't be parsed.
    """
    # TODO
    raise NotImplementedError


def parse_relative(text: str) -> int | None:
    """Minutes from now: "daqui a meia hora" -> 30, "daqui a 20 minutos" -> 20,
    "daqui a uma hora" -> 60, "daqui a dez minutos" -> 10. None if unknown."""
    # TODO
    raise NotImplementedError


def parse_day(text: str) -> str | None:
    """"amanhã" -> "tomorrow", "hoje" -> "today", anything else -> None."""
    # TODO
    raise NotImplementedError


def parse_value(text: str) -> tuple[int, str] | None:
    """"21 graus" -> (21, "graus"), "50 por cento" -> (50, "%"). None if unknown."""
    # TODO
    raise NotImplementedError
