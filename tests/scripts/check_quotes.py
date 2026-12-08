#!/usr/bin/env python3
"""Quote-fidelity check: extracts every quotation from an analysis and checks
it appears word for word in the source contract (whitespace, apostrophe and
quote-mark styles normalised). Quotes shorter than MIN chars are ignored.
Usage: check_quotes.py CONTRACT.md ANALYSIS.md [--json]"""
import re, sys, json
MIN = 15
def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ").replace(" ", " ")
    s = re.sub(r"\*\*|__|`", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()
contract = norm(open(sys.argv[1], encoding="utf-8").read())
analysis = open(sys.argv[2], encoding="utf-8").read()
pats = [r"“([^”]{%d,})”" % MIN, r"«\s?([^»]{%d,}?)\s?»" % MIN, r'"([^"\n]{%d,})"' % MIN]
quotes = []
for p in pats:
    quotes += re.findall(p, analysis)
ok, bad = [], []
for q in dict.fromkeys(quotes):
    segs = [s for s in re.split(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\(\s*(?:\.\.\.|…)\s*\)|\.\.\.|…)\s*", q) if len(norm(s)) >= 8]
    segs = [norm(s).strip(" .,;:") for s in segs]
    if segs and all(s in contract for s in segs): ok.append(q)
    else: bad.append(q)
res = {"quotes": len(ok) + len(bad), "verbatim": len(ok), "not_found": bad}
if "--json" in sys.argv: print(json.dumps(res, ensure_ascii=False))
else:
    print(f"quotes={res['quotes']} verbatim={res['verbatim']} not_found={len(bad)}")
    for b in bad: print("  NOT FOUND:", b[:120])
