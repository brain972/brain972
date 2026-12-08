#!/usr/bin/env python3
"""Checks a skill folder against the Agent Skills specification rules
(https://agentskills.io/specification): frontmatter fields, name format,
description length, name == folder name, body size, relative links exist."""
import re, sys, pathlib
folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skills/brain972-fine-print")
errors = []
text = (folder / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
if not m: sys.exit("FAIL: SKILL.md has no YAML frontmatter")
fm, body = m.group(1), m.group(2)
top = {}
for line in fm.splitlines():
    mm = re.match(r"^([a-z-]+):\s*(.*)$", line)
    if mm: top[mm.group(1)] = mm.group(2).strip().strip('"')
allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
for k in top:
    if k not in allowed: errors.append(f"unexpected frontmatter field: {k}")
name, desc = top.get("name", ""), top.get("description", "")
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: errors.append(f"invalid name: {name!r}")
if name != folder.name: errors.append(f"name {name!r} != folder {folder.name!r}")
if not (1 <= len(desc) <= 1024): errors.append(f"description length {len(desc)} not in 1..1024")
lines = body.count("\n")
if lines > 500: errors.append(f"body has {lines} lines (> 500 recommended)")
for link in re.findall(r"\]\(([^)#:]+)\)", body):
    if not (folder / link).exists(): errors.append(f"broken relative link: {link}")
print(f"name={name} description_chars={len(desc)} body_lines={lines} body_words={len(body.split())}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("PASS: SKILL.md conforms to the Agent Skills specification checks")
