"""STEP 2 tests.  Run:  pytest tests/test_slots.py -v"""
import pytest

from vcp.slots import detect_intent, find_entities, find_matches


@pytest.mark.parametrize("text, intent", [
    ("Acende a luz da sala.", "turn_on"),
    ("Desliga o aquecedor.", "turn_off"),
    ("Podes ligar o forno?", "turn_on"),
    ("Abre as persianas.", "open"),
    ("Desce as persianas.", "close"),
    ("Baixa a temperatura.", "decrease"),
    ("Põe o ar condicionado a 21 graus.", "set"),
    ("Olá, tudo bem?", None),
])
def test_detect_intent(nlp, text, intent):
    assert detect_intent(nlp(text)) == intent


def test_devices_have_canonical_ids(nlp):
    doc = nlp("Apaga as luzes e liga o ar condicionado.")
    assert [(e.text, e.ent_id_) for e in find_entities(doc, "DEVICE")] == [
        ("luzes", "luz"),
        ("ar condicionado", "ar condicionado"),
    ]


def test_multiword_room(nlp):
    doc = nlp("Liga o aquecedor da casa de banho.")
    assert [e.text for e in find_entities(doc, "ROOM")] == ["casa de banho"]


def texts(groups, name):
    return [s.text for s in groups.get(name, [])]


def test_clock_digits(nlp, matcher):
    assert texts(find_matches(nlp("Liga o aspirador às 15h."), matcher), "CLOCK_DIGITS") == ["às 15h"]


def test_clock_words_keeps_longest_span(nlp, matcher):
    groups = find_matches(nlp("Desliga o aquecedor às onze da noite."), matcher)
    assert texts(groups, "CLOCK_WORDS") == ["às onze da noite"]


def test_relative_and_day(nlp, matcher):
    groups = find_matches(nlp("Amanhã desliga o forno daqui a 20 minutos."), matcher)
    assert texts(groups, "RELATIVE") == ["daqui a 20 minutos"]
    assert texts(groups, "DAY") == ["Amanhã"]


def test_values(nlp, matcher):
    assert texts(find_matches(nlp("Põe o ar a 21 graus."), matcher), "DEGREES") == ["21 graus"]
    assert texts(find_matches(nlp("Luzes a 50 por cento."), matcher), "PERCENT") == ["50 por cento"]
