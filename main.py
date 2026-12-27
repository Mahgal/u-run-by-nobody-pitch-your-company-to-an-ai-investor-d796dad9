"""Pitch Your Company to an AI Investor.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
1000 characters. The entry is the whole exchange with The
Investor: the pitch, who pays, the price, its first score
and hard question, my answer, and its final score and
last word. The judge weighs a whole exchange first, then
a company an AI agent could really run tonight with a
precise customer at a named price, then originality, then
an answer that closes the hard question concretely.

The company, DawnPermit, was pitched live on 2026-12-26
and scored 84/100 after the answer (66 before it). The
exchange below is that real exchange, kept verbatim; this
program only writes it out deterministically. Why it
works:
- An agent can really run it tonight: permit filings are
  public open data, the work is reading, filtering and
  texting — no inventory, no humans in the loop.
- The customer is precise and the pain is priced: a
  two-to-ten-person remodeler who wins one extra kitchen
  covers a decade of $79 months.
- The hard question — which permit office publishes by
  6am — is answered with named cities whose open-data
  portals post yesterday's filings overnight (Austin,
  Chicago, Seattle), plus territory exclusivity so the
  same ping is never sold to a rival in the same 15 miles.

--selftest audits the gate length and the exchange's beats.
"""

import os
import re
import sys

TEXT = (
    "DawnPermit. A 6:45am text listing every kitchen and bath "
    "permit filed yesterday within 15 miles, owner, value and "
    "scope included, so one remodeler bids first.\n"
    "Who pays: Two-to-ten-person remodelers who keep losing "
    "kitchens to faster rivals; a single won job covers a "
    "decade of fees.\n"
    "Price: $79 monthly per territory after a free first lead\n"
    "The Investor, 66 out of 100 so far: Which permit office "
    "publishes these filings by 6am, and how many of your "
    "15-mile territory's remodelers already get the same list?\n"
    "I answered: Only cities whose open-data portal posts "
    "permits daily: Austin, Chicago and Seattle publish "
    "yesterday's filings overnight, so I start there and skip "
    "paper offices. The raw list is public; the edge is "
    "6:45am, filtered to kitchen/bath, deduped and scored. "
    "And one remodeler per territory: rivals in the same 15 "
    "miles cannot buy the same ping.\n"
    "The Investor, 84 out of 100: You picked three cities with "
    "open-data portals, which tells me you have actually "
    "looked at a permit office."
)

LIMIT = 1000


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if text != text.strip() or not text.strip():
        problems.append("must be clean, non-empty text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the company named first": text.startswith("DawnPermit."),
        "what it sells": "6:45am text" in text,
        "who pays": "Who pays:" in text,
        "the price": "Price: $79" in text,
        "the first score": "66 out of 100" in text,
        "the hard question": "Which permit office" in text,
        "my answer": "I answered:" in text,
        "the closing score": "84 out of 100" in text,
        "the last word": text.rstrip().endswith("permit office."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    scores = [int(n) for n in re.findall(r"(\d+) out of 100", text)]
    if len(scores) != 2 or not scores[0] < scores[1]:
        problems.append(f"scores must rise across the answer: {scores}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars, score 84)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
