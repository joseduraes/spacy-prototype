"""STEP 3a: Use the dependency tree to link a room to its device.

In "Liga a luz da sala e o aquecedor do quarto" there are two devices and two
rooms. Word order alone can't tell you which room goes with which device, but the
tree can: "sala" is an nmod of "luz", "quarto" is an nmod of "aquecedor".

Run the tests for this step:  pytest tests/test_linking.py -v
"""
from __future__ import annotations

from spacy.tokens import Doc, Span


def room_for_device(doc: Doc, device: Span, rooms: list[Span]) -> Span | None:
    """Return the room that belongs to `device`, or None.

    1. Tree first: a room belongs to the device if the room's root token
       (room.root) has its head (.head) inside the device span. Remember a span
       can have several tokens ("ar condicionado"): check `room.root.head in device`
       or compare token indices (.i).
    2. Fallback: if no room is attached through the tree but there is exactly one
       room in the command ("Na cozinha, acende a luz"), return that room.
    3. Otherwise return None.
    """
    # TODO
    raise NotImplementedError
