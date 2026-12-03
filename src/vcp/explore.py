"""STEP 1: See how spaCy reads a voice command.

Run it:  python -m vcp.explore

Nothing here is tested. Print things, change the commands, and look closely:
the rules you write in steps 2 and 3 depend on what you notice here.
"""
import spacy

from vcp import MODEL_NAME

COMMANDS = [
    "Acende a luz da sala às oito.",
    "Desliga o aquecedor do quarto daqui a meia hora.",
    "Põe o ar condicionado a 21 graus.",
    "Podes baixar as persianas da cozinha amanhã às 7h30?",
    "Na cozinha, acende a luz.",
    "Liga a luz da sala e o aquecedor do quarto.",
]


def main() -> None:
    nlp = spacy.load(MODEL_NAME)

    # QUESTION 1: Print nlp.pipe_names. What does each component add to the Doc?
    # ANSWER: these are the processing steps in the pipeline, executed in the following order:
    # tokenizer, morphologizer, parser, lemmatizer, attribute_ruler, ner

    for text in COMMANDS:
        doc = nlp(text)
        print("\n" + "=" * 70)
        print(text)

        # QUESTION 2: For each token print: text, lemma_, pos_, morph, dep_, head.text
        for token in doc:
            print(f"{token.text:<12} {token.lemma_:<12} {token.pos_:<6} {token.dep_:<8} {token.head.text:<12} {token.morph}")
        
        #   Questions to answer in your notes:
        #   - What POS and lemma does the model give the first word ("Acende", "Desliga")?
        # ANSWER: Verb and its infinitive form.
        #     Is it right? What does that mean for detecting the intent from lemmas?
        # ANSWER: It is correct.
        #   - In "a luz da sala", what is the head of "sala", and what is its dep_ label?
        #   - In "Na cozinha, acende a luz", is "cozinha" attached to "luz"? Why not?
        # ANSWER: The head of "sala" is "da" and its dep_ label is "pobj". "Cozinha" is not attached to "luz" because it is a prepositional phrase modifying the verb "acende".
        #   - Is "7h30" one token or several? And "casa de banho"?
        # ANSWER: 7h30 is one token, while "casa de banho" is three tokens.
        # TODO 3: Print the named entities (ent.text, ent.label_). Are they useful for
        #   this task? (They aren't, much. That's why step 2 adds our own entities.)

        # TODO 4: Walk the tree: for the ROOT token, print its children
        #   (token.children) and their dep_ labels. Then print a noun's subtree.

    # TODO 5 (recommended): look at the trees in your browser:
    #   from spacy import displacy
    #   displacy.serve([nlp(t) for t in COMMANDS], style="dep")   # then open http://localhost:5000


if __name__ == "__main__":
    main()
