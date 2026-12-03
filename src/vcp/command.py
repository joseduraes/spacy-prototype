"""Putting it together: text -> Command -> JSON.

Run the tests:  pytest tests/test_command.py -v
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

from spacy.language import Language
from spacy.matcher import Matcher

from vcp.linking import room_for_device
from vcp.normalize import parse_clock, parse_day, parse_relative, parse_value
from vcp.slots import detect_intent, find_entities, find_matches


@dataclass
class Command:
    intent: str | None = None
    device: str | None = None      # canonical id, e.g. "luz", "ar condicionado"
    room: str | None = None        # canonical id, e.g. "sala", "casa de banho"
    time: str | None = None        # "HH:MM"
    day: str | None = None         # "today" / "tomorrow"
    in_minutes: int | None = None  # relative time
    value: int | None = None
    unit: str | None = None        # "graus" / "%"

    def to_dict(self) -> dict:
        return asdict(self)


def parse_command(text: str, nlp: Language, matcher: Matcher) -> Command:
    """Parse one command.

    1. doc = nlp(text); intent = detect_intent(doc)
    2. devices = find_entities(doc, "DEVICE"), rooms = find_entities(doc, "ROOM")
       Take the FIRST device. Its canonical value is device.ent_id_ (fall back to
       device.lemma_ if the id is empty).
    3. room = room_for_device(doc, device, rooms) -> its ent_id_.
       If there is no device at all but one room, still fill the room.
    4. matches = find_matches(doc, matcher); for each group, call the right
       normalize function on span.text and fill time / day / in_minutes / value / unit.
    """
    # TODO
    raise NotImplementedError
