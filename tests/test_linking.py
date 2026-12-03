"""STEP 3a tests.  Run:  pytest tests/test_linking.py -v"""
from vcp.linking import room_for_device
from vcp.slots import find_entities


def link_all(nlp, text):
    doc = nlp(text)
    rooms = find_entities(doc, "ROOM")
    return {
        d.text: (r.text if (r := room_for_device(doc, d, rooms)) else None)
        for d in find_entities(doc, "DEVICE")
    }


def test_room_attached_in_tree(nlp):
    assert link_all(nlp, "Acende a luz da sala.") == {"luz": "sala"}


def test_two_devices_two_rooms(nlp):
    assert link_all(nlp, "Liga a luz da sala e o aquecedor do quarto.") == {
        "luz": "sala",
        "aquecedor": "quarto",
    }


def test_multiword_room_in_tree(nlp):
    assert link_all(nlp, "Podes ligar o aquecedor da casa de banho?") == {"aquecedor": "casa de banho"}


def test_fallback_single_room(nlp):
    assert link_all(nlp, "Na cozinha, acende a luz.") == {"luz": "cozinha"}


def test_no_room(nlp):
    assert link_all(nlp, "Desliga todas as luzes.") == {"luzes": None}
