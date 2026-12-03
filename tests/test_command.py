"""End-to-end tests.  Run:  pytest tests/test_command.py -v"""
from vcp.command import parse_command


def test_full_command(nlp, matcher):
    cmd = parse_command("Abre as persianas do quarto amanhã às 7h30.", nlp, matcher)
    assert cmd.to_dict() == {
        "intent": "open", "device": "persiana", "room": "quarto",
        "time": "07:30", "day": "tomorrow", "in_minutes": None,
        "value": None, "unit": None,
    }


def test_value_command(nlp, matcher):
    cmd = parse_command("Põe o ar condicionado a 21 graus.", nlp, matcher)
    assert (cmd.intent, cmd.device, cmd.value, cmd.unit) == ("set", "ar condicionado", 21, "graus")


def test_relative_time(nlp, matcher):
    cmd = parse_command("Desliga a televisão daqui a meia hora.", nlp, matcher)
    assert (cmd.intent, cmd.device, cmd.in_minutes, cmd.time) == ("turn_off", "televisão", 30, None)
