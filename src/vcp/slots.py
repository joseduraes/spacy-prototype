"""STEP 2: Detect the intent and find the slots (device, room, time, value).

Run the tests for this step:  pytest tests/test_slots.py -v
"""
from __future__ import annotations

import spacy
from spacy.language import Language
from spacy.matcher import Matcher
from spacy.tokens import Doc, Span
from spacy.util import filter_spans

from vcp import MODEL_NAME
from vcp.lexicon import DEVICE_PATTERNS, INTENT_VERBS, ROOM_PATTERNS, TIME_PATTERNS, VALUE_PATTERNS


def build_nlp() -> Language:
    """Load the Portuguese model and add an EntityRuler with DEVICE and ROOM patterns.

    nlp.add_pipe("entity_ruler", before="ner") returns the ruler; call
    ruler.add_patterns(DEVICE_PATTERNS + ROOM_PATTERNS) on it.
    Adding it before "ner" means your entities win where they overlap with the model's.
    """
    nlp = spacy.load(MODEL_NAME)
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    ruler.add_patterns(DEVICE_PATTERNS + ROOM_PATTERNS)
    return nlp


def build_matcher(nlp: Language) -> Matcher:
    """Create ONE Matcher holding every pattern from TIME_PATTERNS and VALUE_PATTERNS.

    for name, patterns in {...}.items(): matcher.add(name, patterns)
    """
    # TODO
    raise NotImplementedError


def detect_intent(doc: Doc) -> str | None:
    """Return the intent of the first token whose lowercase form is in INTENT_VERBS.

    "Podes ligar o aquecedor?" -> "turn_on" (skips "podes", finds "ligar").
    Return None if no verb is found.
    """
    for token in doc:
        if token.lower_ in INTENT_VERBS:
            return INTENT_VERBS[token.lower_]


def find_entities(doc: Doc, label: str) -> list[Span]:
    """Return the entities in doc.ents with the given label ("DEVICE" or "ROOM")."""
    # TODO
    raise NotImplementedError


def find_matches(doc: Doc, matcher: Matcher) -> dict[str, list[Span]]:
    """Run the matcher and group the matched spans by pattern name.

    Overlaps: "às onze" and "às onze da noite" can both match. Use
    spacy.util.filter_spans(spans) to keep only the longest, non-overlapping spans
    BEFORE grouping them.

    The name of a match: doc.vocab.strings[match_id]
    Return e.g. {"CLOCK_WORDS": [Span("às onze da noite")], "DAY": [Span("amanhã")]}
    """
    # TODO
    raise NotImplementedError
