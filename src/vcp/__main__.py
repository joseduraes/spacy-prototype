"""Command-line interface.

  python -m vcp "Acende a luz da sala às oito"     -> prints the JSON
  python -m vcp --eval data/commands.jsonl         -> prints the scores and every error
"""
from __future__ import annotations

import argparse
import json


def main() -> None:
    ap = argparse.ArgumentParser(prog="vcp", description=__doc__)
    ap.add_argument("text", nargs="?", help="a command to parse")
    ap.add_argument("--eval", metavar="JSONL", help="evaluate on a labelled file")
    args = ap.parse_args()

    # TODO: build nlp and the matcher once (import from vcp.slots).
    # TODO: if args.text: parse it and print json.dumps(cmd.to_dict(), ensure_ascii=False, indent=2)
    # TODO: if args.eval: read the JSONL file (encoding="utf-8"), parse every "text",
    #       call evaluate() with the "expected" dicts, and print:
    #         - exact match and each slot's accuracy as percentages
    #         - each error as: id | text | slot | expected | predicted
    #       Tip: parse with nlp.pipe() over all texts for speed (you'll need a variant
    #       of parse_command that takes a Doc, which is a nice small refactor).
    # TODO: if neither was given, call ap.print_help()
    raise NotImplementedError("Fill in the TODOs in vcp/__main__.py")


if __name__ == "__main__":
    main()
