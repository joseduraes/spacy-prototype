"""Word lists and patterns (the "data" side of the parser). STEP 2 and STEP 3.

Keep data separate from logic, so you (or a linguist) can extend coverage
without touching the code.
"""

# --- Intents ---------------------------------------------------------------
# Surface form (lowercase) -> intent.
# Why not use token.lemma_? Run explore.py: the small model often mis-tags
# imperatives ("Desliga" as PROPN, "Acende" with lemma "Acende"), so lemmas are
# unreliable here. A lookup table of forms is simple and predictable.
# Include imperative (tu) forms AND infinitives ("Podes ligar ...?").
INTENT_VERBS: dict[str, str] = {
    "liga": "turn_on",
    "ligar": "turn_on",
    "desliga": "turn_off",
    "desligar": "turn_off",
    # TODO: acende/acender, apaga/apagar -> turn_on/turn_off
    # TODO: abre/abrir, sobe/subir -> open ; fecha/fechar, desce/descer -> close
    # TODO: aumenta/aumentar -> increase ; baixa/baixar, diminui/diminuir -> decrease
    # TODO: põe/pôr, mete/meter, coloca/colocar, muda/mudar -> set
}

INTENTS = ["turn_on", "turn_off", "open", "close", "increase", "decrease", "set"]

# --- Devices and rooms (EntityRuler patterns) --------------------------------
# The "id" is the canonical value you put in the JSON (read it with ent.ent_id_).
# Matching on LEMMA covers plurals ("luzes" -> "luz"), but check in explore.py that the
# model gives the lemma you expect. Matching on LOWER is the safe fallback.
DEVICE_PATTERNS: list[dict] = [
    {"label": "DEVICE", "id": "luz", "pattern": [{"LOWER": {"IN": ["luz", "luzes"]}}]},
    {"label": "DEVICE", "id": "ar condicionado", "pattern": [{"LOWER": "ar"}, {"LOWER": "condicionado"}]},
    # TODO: aquecedor, televisão, persiana(s), aspirador, forno, porta,
    #       máquina de lavar, candeeiro ... (look through data/commands.jsonl)
]

ROOM_PATTERNS: list[dict] = [
    {"label": "ROOM", "id": "sala", "pattern": [{"LOWER": "sala"}]},
    # TODO: cozinha, quarto, escritório, corredor, garagem, varanda,
    #       and the multi-word "casa de banho"
]

# --- Time and value (Matcher patterns) ---------------------------------------
# Docs: https://spacy.io/usage/rule-based-matching#matcher
# Each entry: name -> list of patterns. The names are up to you.

NUMBER_WORDS: dict[str, int] = {
    "um": 1, "uma": 1, "dois": 2, "duas": 2,
    # TODO: três ... doze, quinze, vinte, trinta
}

TIME_PATTERNS: dict[str, list[list[dict]]] = {
    # Worked example: "às 7h30", "às 21h"
    "CLOCK_DIGITS": [
        [{"LOWER": {"IN": ["às", "as", "à"]}}, {"TEXT": {"REGEX": r"^\d{1,2}h(\d{2})?$"}}],
    ],
    # TODO "CLOCK_WORDS": "às oito", "às onze da noite", "às sete da manhã"
    #   Tip: {"OP": "?"} makes a token optional. Two patterns (with and without
    #   "da manhã/tarde/noite") also work.
    # TODO "RELATIVE": "daqui a meia hora", "daqui a 20 minutos", "daqui a uma hora"
    # TODO "DAY": "amanhã", "hoje"
}

VALUE_PATTERNS: dict[str, list[list[dict]]] = {
    # TODO "DEGREES": a number followed by "graus"  ({"LIKE_NUM": True} is handy)
    # TODO "PERCENT": a number followed by "por cento"
}
