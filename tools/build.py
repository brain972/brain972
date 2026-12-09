#!/usr/bin/env python3
"""Build the downloadable ZIP and the copy-paste prompt from skills/brain972-fine-print.
Usage: python3 tools/build.py   (run from the repository root)"""
import os, re, zipfile, hashlib, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "brain972-fine-print"
OUT = ROOT / "downloads"
OUT.mkdir(exist_ok=True)

# 1. ZIP: folder brain972-fine-print/ at the root of the archive (format expected by skill uploaders)
zpath = OUT / "brain972-fine-print.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(SKILL.rglob("*")):
        if p.is_file():
            info = zipfile.ZipInfo(str(pathlib.Path("brain972-fine-print") / p.relative_to(SKILL)), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes())

# 2. Copy-paste prompt: SKILL.md body + references inlined, no file links
raw = (SKILL / "SKILL.md").read_text(encoding="utf-8")
VERSION = re.search(r'^\s+version:\s*"([^"]+)"', raw, re.M).group(1)
body = re.sub(r"^---\n.*?\n---\n", "", raw, flags=re.S).strip()
body = re.sub(r"\[([^\]]+)\]\(references/([^)]+)\)", r'the section "\2" below', body)
parts = [
    f"BRAIN972 FINE PRINT — copy-paste instructions (v{VERSION}, MIT licence, https://github.com/brain972/brain972-fine-print)",
    "Paste this whole text into your AI assistant, then send your contract (text, PDF or photo) in the same or the next message. You will get a short answer you can read in about 30 seconds, then you can ask for the full analysis.",
    "From now on in this conversation, follow these instructions for every contract I share.",
    "", "=" * 60, "", body,
]
for ref in ["report-template.md", "checklist.md", "official-sources.md"]:
    parts += ["", "=" * 60, f"SECTION \"{ref}\"", "=" * 60, "", (SKILL / "references" / ref).read_text(encoding="utf-8").strip()]
parts += ["", "=" * 60, "End of instructions. Reply only: \"Brain972 Fine Print is ready. Send me your contract (text, PDF or photo).\" — in my language — unless a contract is already attached, in which case give the quick answer now."]
prompt = "\n".join(parts) + "\n"
(OUT / "brain972-fine-print-prompt.txt").write_text(prompt, encoding="utf-8")

for f in sorted(OUT.iterdir()):
    print(f"{f.name}\t{f.stat().st_size} bytes\tsha256={hashlib.sha256(f.read_bytes()).hexdigest()}")
print("prompt words:", len(prompt.split()))
