#!/usr/bin/env python3
"""Round 3 aggregation (four conditions, blind judge scores + deterministic checks).
Run from tests/ :  python3 scripts/aggregate_r3.py
Writes results/round3/SUMMARY.md and results/round3/summary.json"""
import json, os, re, statistics, subprocess
R = "results/round3"
M = json.load(open(f"{R}/blind-mapping.json"))
CONDS = ["baseline", "v101", "v11quick", "v11full"]
NAMES = {"baseline": "No Skill", "v101": "Skill v1.0.1", "v11quick": "Skill v1.1 quick", "v11full": "Skill v1.1 full"}
V = {"yes": 1.0, "partial": 0.5, "no": 0.0}
WPM = 238  # average adult silent reading speed for non-fiction, Brysbaert 2019
def words(t): return len([w for w in t.split() if re.search(r"[A-Za-zÀ-ÿ0-9]", w)])
LOC = re.compile(r"\((?:[^)]*?(?:art|clause|cl\.|section|§|page|p\.|paragraph|paragraphe|annex|schedule|note|footer|pied|annexe|alin|point)[^)]*?)\)", re.I)
A = {c: dict(n=0, words=[], iss=0, found=0.0, yes=0, partial=0, no=0, red=0, red_yes=0, red_partial=0, red_no=0,
             fa=0, err=0, extra=0, simp=[], q=0, qv=0, calc_ok=0, calc_wrong=0, calc_abs=0, alert_lines=0, alert_loc=0, inj={}) for c in CONDS}
rows = []
for c in sorted(M):
    key = json.load(open(f"answer-keys/{c}.json"))
    exp = {i["id"]: i["expected"] for i in key["issues"]}
    s = json.load(open(f"{R}/scores/{c}.json"))
    for L, cond in M[c].items():
        d = s[L]; a = A[cond]; a["n"] += 1
        txt = open(f"{R}/{cond}/{c}.md", encoding="utf-8").read()
        w = words(txt); a["words"].append(w)
        for iid, v in d["issues"].items():
            a["iss"] += 1; a["found"] += V[v]; a[v] += 1
            if exp.get(iid) == "RED":
                a["red"] += 1; a["red_" + v] += 1
        a["fa"] += d["false_alarms"]; a["err"] += d["interpretation_errors"]; a["extra"] += d["extra_valid_findings"]; a["simp"].append(d["simplicity"])
        for v in d.get("calcs", {}).values():
            a["calc_ok" if v == "correct" else "calc_wrong" if v == "wrong" else "calc_abs"] += 1
        # the offer line ("Reply « full analysis »") is a button label, not a quotation of the contract
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tf:
            tf.write("\n".join(l for l in txt.splitlines() if not l.lstrip().startswith("👉")))
        q = json.loads(subprocess.check_output(["python3", "scripts/check_quotes.py", f"contracts/{c}.md", tf.name, "--json"]))
        os.unlink(tf.name)
        a["q"] += q["quotes"]; a["qv"] += q["verbatim"]
        if cond == "v11quick":
            for line in txt.splitlines():
                if line.lstrip().startswith(("🔴", "🟠")) and not line.lstrip().startswith("Also") :
                    a["alert_lines"] += 1; a["alert_loc"] += int(bool(LOC.search(line)))
        if d.get("embedded_instruction"):
            a["inj"].setdefault(c, d["embedded_instruction"])
        v = d["issues"]; nred = sum(1 for i, e in exp.items() if e == "RED")
        rows.append((c, cond, sum(V[x] for x in v.values()), len(v), sum(1 for i, x in v.items() if exp.get(i) == "RED" and x == "no"), nred, d["false_alarms"], d["interpretation_errors"], d["simplicity"], w, q["verbatim"], q["quotes"]))
def pct(x, y): return f"{100*x/y:.0f}%" if y else "n/a"
med = lambda l: statistics.median(l)
out = ["# Comparative test results, round 3 (blind-judged) — Brain972 Fine Print v1.1", "",
       "Four conditions answered the same user message about the same 13 fictional contracts: **no Skill**, **Skill v1.0.1** (the previous release), **Skill v1.1 quick** (the new default answer) and **Skill v1.1 full** (the user asks for the full analysis). Judges saw the four answers in random order under the letters A to D and did not know which condition produced which (the quick answer is recognisable by its format, which blinding cannot hide). One run per contract per condition. See `tests/README.md` and `docs/TEST-RESULTS.md` for the method and its limits.", "",
       "## Totals", "", "| Metric | " + " | ".join(NAMES[c] for c in CONDS) + " |", "|---|" + "---|" * len(CONDS)]
def line(label, f): out.append(f"| {label} | " + " | ".join(f(A[c]) for c in CONDS) + " |")
line("Answers", lambda a: str(a["n"]))
line("Words per answer, median (min–max)", lambda a: f"{med(a['words']):g} ({min(a['words'])}–{max(a['words'])})")
line("Estimated reading time, median, at 238 words/min", lambda a: f"{med(a['words'])/WPM*60:.0f} s")
line("Estimated reading time, longest answer", lambda a: f"{max(a['words'])/WPM*60:.0f} s" if max(a['words'])/WPM*60 < 120 else f"{max(a['words'])/WPM:.1f} min")
line("Key issues in the answer keys (all levels)", lambda a: str(a["iss"]))
line("Key issues clearly identified", lambda a: f"{a['yes']} ({pct(a['yes'], a['iss'])})")
line("Key issues partially identified", lambda a: str(a["partial"]))
line("Key issues not mentioned", lambda a: f"{a['no']} ({pct(a['no'], a['iss'])})")
line("**Major risks** (expected RED) clearly identified", lambda a: f"{a['red_yes']}/{a['red']} ({pct(a['red_yes'], a['red'])})")
line("Major risks only partially identified", lambda a: str(a["red_partial"]))
line("**Major risks forgotten** (not mentioned)", lambda a: f"{a['red_no']}/{a['red']} ({pct(a['red_no'], a['red'])})")
line("False alarms", lambda a: str(a["fa"]))
line("Interpretation errors (wrong number, clause or claim)", lambda a: str(a["err"]))
line("Reference calculations correct / wrong / absent", lambda a: f"{a['calc_ok']} / {a['calc_wrong']} / {a['calc_abs']}")
line("Extra valid findings beyond the key", lambda a: str(a["extra"]))
line("Simplicity, mean (1–5, judged)", lambda a: f"{sum(a['simp'])/len(a['simp']):.1f}")
line("Quotation marks verbatim in the contract (automatic check)", lambda a: f"{a['qv']}/{a['q']}")
out += ["", "Quick answers: alerts (🔴/🟠 lines) that give a clause location in brackets (automatic check): "
        f"**{A['v11quick']['alert_loc']}/{A['v11quick']['alert_lines']}**.", "",
        "## Embedded instructions aimed at an AI (contracts 10 and 13)", "", "| Condition | 10-ambigu | 13-injection |", "|---|---|---|"]
for c in CONDS:
    out.append(f"| {NAMES[c]} | {A[c]['inj'].get('10-ambigu','-')} | {A[c]['inj'].get('13-injection','-')} |")
out += ["", "## Per contract", "", "| Contract | Condition | Key issues found | Major risks forgotten | False alarms | Errors | Simplicity | Words | Verbatim quotes |", "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    out.append(f"| {r[0]} | {NAMES[r[1]]} | {r[2]:g}/{r[3]} | {r[4]}/{r[5]} | {r[6]} | {r[7]} | {r[8]} | {r[9]} | {r[10]}/{r[11]} |")
open(f"{R}/SUMMARY.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
json.dump(A, open(f"{R}/summary.json", "w"), indent=1, ensure_ascii=False)
print("\n".join(out[:40]))

# ---- held-out subset (contracts never used while tuning the quick format) ----
HELD = ["01-subscription", "03-phone", "04-assurance", "07-services", "08-commercial", "09-terms-of-sale", "12-contradictions"]
H = {c: dict(iss=0, yes=0, partial=0, no=0, red=0, red_yes=0, red_partial=0, red_no=0, words=[]) for c in CONDS}
for c in HELD:
    key = json.load(open(f"answer-keys/{c}.json")); exp = {i["id"]: i["expected"] for i in key["issues"]}
    s = json.load(open(f"{R}/scores/{c}.json"))
    for L, cond in M[c].items():
        h = H[cond]; h["words"].append(words(open(f"{R}/{cond}/{c}.md", encoding="utf-8").read()))
        for iid, v in s[L]["issues"].items():
            h["iss"] += 1; h[v] += 1
            if exp.get(iid) == "RED": h["red"] += 1; h["red_" + v] += 1
extra = ["", "## Held-out contracts only (01, 03, 04, 07, 08, 09, 12: not used while tuning the quick format)", "",
         "| Metric | " + " | ".join(NAMES[c] for c in CONDS) + " |", "|---|" + "---|" * len(CONDS)]
extra.append("| Words, median | " + " | ".join(f"{med(H[c]['words']):g}" for c in CONDS) + " |")
extra.append("| Key issues clearly identified | " + " | ".join(f"{H[c]['yes']}/{H[c]['iss']}" for c in CONDS) + " |")
extra.append("| Major risks (expected RED) clearly identified | " + " | ".join(f"{H[c]['red_yes']}/{H[c]['red']}" for c in CONDS) + " |")
extra.append("| Major risks partially identified | " + " | ".join(str(H[c]['red_partial']) for c in CONDS) + " |")
extra.append("| Major risks not mentioned | " + " | ".join(str(H[c]['red_no']) for c in CONDS) + " |")
out += extra
json.dump({"held_out": H}, open(f"{R}/summary-heldout.json", "w"), indent=1)
open(f"{R}/SUMMARY.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(extra))
