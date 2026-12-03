"""STEP 3b tests (pure Python, fast).  Run:  pytest tests/test_normalize.py -v"""
import pytest

from vcp.normalize import parse_clock, parse_day, parse_relative, parse_value, to_number


@pytest.mark.parametrize("word, n", [("8", 8), ("oito", 8), ("Oito", 8), ("doze", 12), ("abc", None)])
def test_to_number(word, n):
    assert to_number(word) == n


@pytest.mark.parametrize("text, hhmm", [
    ("às 7h30", "07:30"),
    ("às 21h", "21:00"),
    ("às oito", "08:00"),
    ("às sete da manhã", "07:00"),
    ("às três da tarde", "15:00"),
    ("às onze da noite", "23:00"),
    ("às nove da noite", "21:00"),
    ("às qualquer coisa", None),
])
def test_parse_clock(text, hhmm):
    assert parse_clock(text) == hhmm


@pytest.mark.parametrize("text, minutes", [
    ("daqui a meia hora", 30),
    ("daqui a 20 minutos", 20),
    ("daqui a dez minutos", 10),
    ("daqui a uma hora", 60),
    ("daqui a duas horas", 120),
    ("daqui a pouco", None),
])
def test_parse_relative(text, minutes):
    assert parse_relative(text) == minutes


def test_parse_day():
    assert parse_day("amanhã") == "tomorrow"
    assert parse_day("Hoje") == "today"
    assert parse_day("ontem") is None


def test_parse_value():
    assert parse_value("21 graus") == (21, "graus")
    assert parse_value("50 por cento") == (50, "%")
    assert parse_value("muito") is None
