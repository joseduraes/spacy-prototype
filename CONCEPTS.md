# NLP concepts cheat sheet

| Concept | What it is | In spaCy | Example (pt) |
|---|---|---|---|
| **Pipeline** | Components that run in order and each add annotations to a `Doc` | `nlp.pipe_names` | tok2vec → morphologizer → parser → lemmatizer → ner |
| **Tokenization** | Splitting text into tokens (words and punctuation) | `for t in doc` | "7h30" is one token; "casa de banho" is three |
| **Lemma** | The dictionary form of a word | `token.lemma_` | "luzes" → "luz", "da" → "de o" (contraction) |
| **POS tag** | Part of speech (Universal Dependencies tags) | `token.pos_` | VERB, NOUN, DET, ADP, NUM, PROPN |
| **Morphology** | Grammatical features of a word | `token.morph` | "luzes" → `Gender=Fem\|Number=Plur` |
| **Dependency parse** | A tree: every token has one head and a relation label | `token.head`, `token.dep_`, `token.children` | "sala" --nmod--> "luz" |
| **Span root** | The token in a multi-word span whose head is outside it | `span.root` | root of "casa de banho" is "casa" |
| **Subtree** | A token plus everything below it in the tree | `token.subtree` | subtree of "luz" = "a luz da sala" |
| **NER** | Named entity recognition: spans like people and places | `doc.ents` | PER, LOC, ORG, MISC in the pt model |
| **EntityRuler** | Adds entities from your own patterns | `nlp.add_pipe("entity_ruler")` | DEVICE, ROOM, with canonical `id` |
| **Matcher** | Finds token sequences matching attribute patterns | `Matcher` | `[{"LOWER": "daqui"}, {"LOWER": "a"}, {}, {"LOWER": "minutos"}]` |
| **filter_spans** | Keeps the longest of overlapping matches | `spacy.util.filter_spans` | "às onze da noite" beats "às onze" |
| **Intent** | What the user wants to do: the "verb" of the command | your `detect_intent` | turn_on, close, set |
| **Slot** | A piece of information the intent needs: the "arguments" | `Command` fields | device, room, time, value |
| **Slot filling** | Extracting slot values from the utterance | `parse_command` | "da sala" → room=sala |
| **Normalization** | Mapping surface forms to canonical values | `normalize.py` | "às onze da noite" → "23:00" |
| **Gold data** | Human-made correct answers to evaluate against | `data/commands.jsonl` | `expected` |
| **Accuracy / exact match** | Share of correct slots / of fully correct commands | `evaluate.py` | |
| **Error analysis** | Studying failures to decide what to fix next | your notes | negation, indirect requests |
| **Rules vs statistical models** | Hand-written and predictable vs learned from data | Matcher vs `ner`/`textcat` | rules are great for closed vocabularies like devices |
