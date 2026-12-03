# vcp: a voice command parser for European Portuguese

A learning prototype that takes about 4 to 5 hours. It turns a spoken-style command into structured JSON:

```
$ uv run python -m vcp "Abre as persianas do quarto amanhã às 7h30"
{
  "intent": "open", "device": "persiana", "room": "quarto",
  "time": "07:30", "day": "tomorrow", "in_minutes": null,
  "value": null, "unit": null
}
```

This is the classic **intent + slot filling** task behind every voice assistant. You build
it with spaCy's Portuguese model, rule-based matching and the dependency tree, then measure
how well it works on 40 labelled commands.

The code is a **skeleton**: signatures, docstrings, hints and `TODO`s. The 45 tests already
exist and fail until you implement each step. Make them pass one file at a time.

---

## Setup (about 10 min)

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It picks a Python
version, creates `.venv` and installs everything from `pyproject.toml`, including the
Portuguese model `pt_core_news_sm` and the `vcp` package itself (so `import vcp` works).

```bash
cd vcp-parser
uv sync

git init && git add . && git commit -m "Project skeleton"
```

Run everything through `uv run` (no need to activate the venv). To add a package, use
`uv add <name>` instead of `pip install`.

## Layout

```
data/commands.jsonl     40 commands with the expected JSON (the "gold" answers)
src/vcp/explore.py      STEP 1: look at tokens, POS, lemmas and the dependency tree
src/vcp/lexicon.py      STEP 2/3: verb list, device/room/time/value patterns (data)
src/vcp/slots.py        STEP 2: EntityRuler, Matcher, intent detection
src/vcp/linking.py      STEP 3: link a room to its device through the tree
src/vcp/normalize.py    STEP 3: "às onze da noite" -> "23:00", "meia hora" -> 30 ...
src/vcp/command.py      glue: text -> Command
src/vcp/evaluate.py     STEP 4: accuracy per slot, exact match, error list
src/vcp/__main__.py     STEP 4: CLI (uv run python -m vcp ...)
tests/                  one test file per module
CONCEPTS.md             glossary of the NLP concepts used
```

---

## The plan

### Step 1: how spaCy reads a command (about 45 min)
**File:** `explore.py` · **Run:** `uv run python -m vcp.explore`

Print tokens, lemmas, POS, morphology, dependency labels and heads, then view the trees with
displaCy. Answer the questions in the TODOs and write the answers down.

*Learn:* pipelines, tokenization, lemmas, POS tags, dependency parsing (heads, children,
`nmod`, `obj`, `obl`).

*Key observation:* the small model handles **imperatives** badly ("Desliga" tagged as a
proper noun, "Acende" not lemmatized). Commands are almost all imperatives, which is why
step 2 detects intents from a list of word forms rather than from lemmas.

`git commit -m "Step 1: explore"`

### Step 2: intent and slots (about 1.5 hours)
**Files:** `lexicon.py`, `slots.py` · **Test:** `uv run pytest tests/test_slots.py -v`

1. Fill in `INTENT_VERBS` and write `detect_intent`.
2. Add DEVICE and ROOM patterns, with canonical `id`s, to the EntityRuler.
3. Write Matcher patterns for clock times, relative times, days and values. Use
   `filter_spans` to resolve overlaps.

*Learn:* intent classification, slot filling, EntityRuler vs Matcher, token attributes
(`LOWER`, `LEMMA`, `LIKE_NUM`, `REGEX`, `OP`), and mixing rules with a statistical pipeline.

Try it on a branch: `git switch -c step2-slots`, then merge it into main when the tests pass.

### Step 3: link and normalize (about 1 hour)
**Files:** `linking.py`, `normalize.py`, `command.py`
**Test:** `uv run pytest tests/test_linking.py tests/test_normalize.py tests/test_command.py -v`

- `room_for_device`: "Liga a luz da **sala** e o aquecedor do **quarto**". Word order can't
  pair them, but the tree can (`sala` → head `luz`, `quarto` → head `aquecedor`).
- `normalize.py`: plain Python and regex to turn text into values ("às onze da noite" →
  "23:00", "daqui a uma hora" → 60, "50 por cento" → (50, "%")).
- `parse_command`: combine everything.

*Learn:* using the dependency tree (`.head`, `.children`, `.subtree`, `span.root`) and
normalizing what the user said into structured values.

`git commit -m "Step 3: linking and normalization"`

### Step 4: evaluate, CLI and error analysis (about 1 hour)
**Files:** `evaluate.py`, `__main__.py` · **Test:** `uv run pytest -v` (everything)
**Run:** `uv run python -m vcp --eval data/commands.jsonl`

Report intent accuracy, per-slot accuracy and exact match, and list every error.

Your score will **not** be 100%, and that's deliberate. The last few commands in the dataset
are hard for rules: indirect requests ("Está muito escuro na sala"), negation ("Não liguem
a televisão"), and two actions in one sentence. Look at each error and decide whether to
fix the rules, change the data, or record it as a known limitation. That's **error
analysis**.

`git commit -m "Step 4: evaluation and CLI"`

---

## Stretch goals
- **Negation:** detect "não" attached to the verb (`dep_ == "advmod"`) and flip turn_on to turn_off.
- **Multiple actions:** "Liga a luz da sala e desliga a da cozinha". Split on verbs joined by `conj`
  and return a list of commands. ("a da cozinha" has no device word: how would you fill it?)
- **Indirect requests:** map states to actions ("escuro" → turn_on luz, "frio" → turn_on aquecedor).
- **Train a text classifier** for intent (`uv run spacy init config --pipeline textcat`, then `uv run spacy train`)
  with ~100 commands you write, and compare it with your rule-based intents.
- **SQL:** write the predictions to SQLite and query the error rate per intent.

## Useful docs
- spaCy 101: https://spacy.io/usage/spacy-101
- Linguistic features (dependency parse, navigating the tree): https://spacy.io/usage/linguistic-features
- Rule-based matching (Matcher, EntityRuler, interactive demo): https://spacy.io/usage/rule-based-matching
- Portuguese models: https://spacy.io/models/pt
