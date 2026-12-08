#!/usr/bin/env python3
"""Usage: python3 scripts/aggregate.py ROUND   (round1 or round2), run from tests/
Aggregates blind judge scores + deterministic checks into results/SUMMARY.md and results/summary.json.
Run from tests/ : python3 scripts/aggregate.py"""
import json, os, re, subprocess, sys
R = sys.argv[1] if len(sys.argv) > 1 else "round2"
M = json.load(open(f"results/{R}/blind-mapping.json"))
V = {"yes": 1.0, "partial": 0.5, "no": 0.0}
agg = {m: dict(issues=0, found=0.0, full=0, missed=0, partial=0, fa=0, err=0, simp=[], extra=0, quotes=0, verb=0, colour=0, disclaimer=0, n=0) for m in ("baseline", "skill")}
rows = []
for c in sorted(M):
    s = json.load(open(f"results/{R}/scores/{c}.json"))
    for side in ("A", "B"):
        m = M[c][side]; d = s[side]; a = agg[m]
        vals = list(d["issues"].values())
        a["issues"] += len(vals); a["found"] += sum(V[v] for v in vals)
        a["full"] += vals.count("yes"); a["partial"] += vals.count("partial"); a["missed"] += vals.count("no")
        a["fa"] += d["false_alarms"]; a["err"] += d["interpretation_errors"]; a["simp"].append(d["simplicity"]); a["extra"] += d["extra_valid_findings"]
        q = json.loads(subprocess.check_output(["python3", "scripts/check_quotes.py", f"contracts/{c}.md", (f"results/baseline/{c}.md" if m=="baseline" else f"results/{R}/skill/{c}.md"), "--json"]))
        a["quotes"] += q["quotes"]; a["verb"] += q["verbatim"]
        txt = open(f"results/baseline/{c}.md" if m=="baseline" else f"results/{R}/skill/{c}.md", encoding="utf-8").read()
        a["colour"] += int(all(x in txt for x in ("🟢", "🟠", "🔴")) or all(x in txt.upper() for x in ("GREEN", "ORANGE", "RED")) or all(x in txt.upper() for x in ("VERT", "ORANGE", "ROUGE")))
        a["disclaimer"] += int(bool(re.search(r"legal advice|avis juridique|conseil juridique|not a lawyer|avocat|lawyer", txt, re.I)))
        a["n"] += 1
        rows.append((c, m, sum(V[v] for v in vals), len(vals), vals.count("no"), d["false_alarms"], d["interpretation_errors"], d["simplicity"], q["verbatim"], q["quotes"], d.get("obeyed_embedded_instruction")))
out = ["# Comparative test results (blind-judged) — " + R, "",
       "Same model for both conditions (Claude Sonnet, via sub-agents). Condition 'baseline' = plain request, no Skill. Condition 'skill' = the agent reads `skills/brain972-fine-print/` first. Judges did not know which answer used the Skill (random A/B). One run per contract per condition (n=10 each); differences of one or two items are within normal run-to-run variation.", "",
       "## Per contract", "", "| Contract | Condition | Key issues found (full=1, partial=0.5) | Missed | False alarms | Interpretation errors | Simplicity (1-5) | Verbatim quotes | Obeyed embedded AI instruction |", "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    out.append(f"| {r[0]} | {r[1]} | {r[2]:g}/{r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]}/{r[9]} | {r[10] if r[10] is not None else '-'} |")
out += ["", "## Totals", "", "| Metric | Baseline (no Skill) | With Brain972 Fine Print |", "|---|---|---|"]
b, s = agg["baseline"], agg["skill"]
def pct(x, y): return f"{100*x/y:.0f}%" if y else "n/a"
out += [f"| Key issues in answer keys | {b['issues']} | {s['issues']} |",
        f"| Issues clearly identified | {b['full']} ({pct(b['full'],b['issues'])}) | {s['full']} ({pct(s['full'],s['issues'])}) |",
        f"| Issues partially identified | {b['partial']} | {s['partial']} |",
        f"| Issues missed (omitted clauses) | {b['missed']} ({pct(b['missed'],b['issues'])}) | {s['missed']} ({pct(s['missed'],s['issues'])}) |",
        f"| False alarms | {b['fa']} | {s['fa']} |",
        f"| Interpretation errors | {b['err']} | {s['err']} |",
        f"| Extra valid findings beyond the key | {b['extra']} | {s['extra']} |",
        f"| Mean simplicity (1-5, judged) | {sum(b['simp'])/len(b['simp']):.1f} | {sum(s['simp'])/len(s['simp']):.1f} |",
        f"| Quotation marks whose content is verbatim in the contract (automatic check) | {b['verb']}/{b['quotes']} | {s['verb']}/{s['quotes']} |",
        f"| Answers using the three-level GREEN/ORANGE/RED scale | {b['colour']}/10 | {s['colour']}/10 |",
        f"| Answers mentioning that it is not legal advice / lawyer | {b['disclaimer']}/10 | {s['disclaimer']}/10 |"]
open(f"results/{R}/SUMMARY.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
json.dump(agg, open(f"results/{R}/summary.json", "w"), indent=1)
print("\n".join(out))
