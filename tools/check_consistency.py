#!/usr/bin/env python3
"""Checks that every distributed copy of Brain972 Fine Print carries the same instructions and version.
Usage: python3 tools/check_consistency.py   (from the repository root). Exit code 1 if anything differs."""
import hashlib, io, json, pathlib, re, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "brain972-fine-print"
bad = []
def ok(msg): print("OK  ", msg)
def ko(msg): print("FAIL", msg); bad.append(msg)
raw = (SKILL / "SKILL.md").read_text(encoding="utf-8")
ver = re.search(r'^\s+version:\s*"([^"]+)"', raw, re.M).group(1)
print("Skill folder version:", ver)
# 1. ZIP == folder, byte for byte
z = zipfile.ZipFile(ROOT / "downloads" / "brain972-fine-print.zip")
names = sorted(n for n in z.namelist() if not n.endswith("/"))
want = sorted("brain972-fine-print/" + str(p.relative_to(SKILL)).replace("\\", "/") for p in SKILL.rglob("*") if p.is_file())
(ok if names == want else ko)(f"ZIP lists exactly the files of the skill folder ({len(want)} files)")
diff = [n for n in names if n in want and z.read(n) != (SKILL / n.split("/", 1)[1]).read_bytes()]
(ok if not diff else ko)("every file in the ZIP is byte-identical to the folder" + (f" (differs: {diff})" if diff else ""))
# 2. copy-paste text contains the same body and references (same transformation as tools/build.py)
prompt = (ROOT / "downloads" / "brain972-fine-print-prompt.txt").read_text(encoding="utf-8")
body = re.sub(r"^---\n.*?\n---\n", "", raw, flags=re.S).strip()
body = re.sub(r"\[([^\]]+)\]\(references/([^)]+)\)", r'the section "\2" below', body)
(ok if body in prompt else ko)("copy-paste text contains the SKILL.md body unchanged")
for ref in ("report-template.md", "checklist.md", "official-sources.md"):
    txt = (SKILL / "references" / ref).read_text(encoding="utf-8").strip()
    (ok if txt in prompt else ko)(f"copy-paste text contains references/{ref} unchanged")
(ok if f"(v{ver}," in prompt.splitlines()[0] else ko)("copy-paste header shows the same version")
# 3. version shown in the docs, no stale current-version claim
for f in ("README.md", "docs/fr/README.fr.md", "CHANGELOG.md"):
    t = (ROOT / f).read_text(encoding="utf-8")
    (ok if ver in t else ko)(f"{f} mentions version {ver}")
# 4. every copy of the instructions says the same promise and the same quick-answer limits
for label, text in (("SKILL.md", raw), ("copy-paste text", prompt)):
    for needle in ("Understand your contract in 30 seconds. Before you sign.", "about 150 words", "Never a guarantee of safety."):
        (ok if needle in text else ko)(f"{label} contains: {needle}")
# 5. website demo quick answers are the real run outputs
for js, var, f in (("assets/demo-data.js", "BRAIN972_DEMO", "tests/results/round3/demo/01-turn1.md"), ("assets/demo-data-fr.js", "BRAIN972_DEMO_FR", "tests/results/round3/demo/06-turn1.md")):
    data = json.loads(re.sub(r"^window\.%s=" % var, "", (ROOT / js).read_text(encoding="utf-8").strip().rstrip(";")))
    (ok if data["quick"] == (ROOT / f).read_text(encoding="utf-8").strip("\n") else ko)(f"{js}: quick answer identical to {f}")
# 6. the skill folder hash quoted in docs/TEST-RESULTS.md (same as: find skills -type f | sort | xargs sha256sum | sha256sum)
paths = sorted("skills/" + str(p.relative_to(ROOT / "skills")).replace("\\", "/") for p in (ROOT / "skills").rglob("*") if p.is_file())
lines = [f"{hashlib.sha256((ROOT / q).read_bytes()).hexdigest()}  {q}" for q in paths]
folder_hash = hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest()
print("Skill folder listing hash:", folder_hash)
tr = (ROOT / "docs" / "TEST-RESULTS.md").read_text(encoding="utf-8")
(ok if folder_hash in tr else ko)("docs/TEST-RESULTS.md quotes the hash of the skill folder that was tested")
print("RESULT:", "ALL CONSISTENT" if not bad else f"{len(bad)} PROBLEM(S)")
sys.exit(1 if bad else 0)
