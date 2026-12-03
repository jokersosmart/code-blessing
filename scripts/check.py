#!/usr/bin/env python3
"""Fail the build if a skill, a manifest, the talisman or the evals are malformed."""

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
errors = []
notes = []

# ---------------------------------------------------------------- skills

skills = sorted(SKILLS_DIR.glob("*/SKILL.md"))
if not skills:
    errors.append("no skills found under skills/")

for path in skills:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append(f"{rel}: missing frontmatter")
        continue
    front = text.split("---", 2)[1]
    for key in ("name:", "description:", "license:"):
        if key not in front:
            errors.append(f"{rel}: frontmatter missing {key}")
    m = re.search(r"^name:\s*(\S+)", front, re.M)
    if m and m.group(1) != path.parent.name:
        errors.append(f"{rel}: name '{m.group(1)}' does not match folder '{path.parent.name}'")
    if re.search(r"\[TODO|TODO:\s*(?:<|\.\.\.|$)", text, re.M):
        errors.append(f"{rel}: contains TODO placeholder")

    # every bundled path the skill mentions must exist
    for ref in re.findall(r"`((?:scripts|references|templates|assets)/[^`\s]+)`", text):
        if not (path.parent / ref).exists():
            errors.append(f"{rel}: points at missing {ref}")

# ---------------------------------------------------------------- manifests

plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
for entry in plugin.get("skills", []):
    if not (ROOT / entry / "SKILL.md").exists():
        errors.append(f"plugin.json points at missing skill: {entry}")
for key in ("name", "version", "description", "author", "license"):
    if key not in plugin:
        errors.append(f"plugin.json missing {key}")

market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
if not market.get("plugins"):
    errors.append("marketplace.json has no plugins")

# ---------------------------------------------------------------- talisman

talisman = SKILLS_DIR / "bless" / "assets" / "blessing.txt"
if not talisman.exists():
    errors.append("skills/bless/assets/blessing.txt is missing")
else:
    lines = talisman.read_text(encoding="utf-8").splitlines()
    allowed = set(" .:-=+*#%@")
    if len(lines) != 48:
        errors.append(f"talisman has {len(lines)} lines, expected 48")
    widest = max(len(line) for line in lines)
    if widest != 125:
        errors.append(f"talisman is {widest} columns wide, expected 125")
    stray = sorted({c for line in lines for c in line} - allowed)
    if stray:
        errors.append(f"talisman contains unexpected characters: {stray}")

# ---------------------------------------------------------------- evals

cases_path = ROOT / "evals" / "cases.jsonl"
ids = set()
if not cases_path.exists():
    errors.append("evals/cases.jsonl is missing")
else:
    for i, line in enumerate(cases_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            case = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"cases.jsonl line {i}: {exc}")
            continue
        for key in ("id", "input", "expect", "fail"):
            if key not in case:
                errors.append(f"cases.jsonl line {i}: missing {key}")
        if case.get("id") in ids:
            errors.append(f"cases.jsonl line {i}: duplicate id {case.get('id')}")
        ids.add(case.get("id"))
    if len(ids) < 10:
        errors.append(f"only {len(ids)} eval cases, expected at least 8")

# ---------------------------------------------------------------- script

script = SKILLS_DIR / "bless" / "scripts" / "bless.py"
try:
    compile(script.read_text(encoding="utf-8"), str(script), "exec")
except SyntaxError as exc:
    errors.append(f"bless.py does not compile: {exc}")

celebrate = SKILLS_DIR / "bless" / "scripts" / "celebrate.py"
try:
    compile(celebrate.read_text(encoding="utf-8"), str(celebrate), "exec")
except SyntaxError as exc:
    errors.append(f"celebrate.py does not compile: {exc}")

demo = ROOT / "examples" / "demo_project"
if demo.exists():
    card = subprocess.run(
        [sys.executable, str(script), str(demo), "--short"],
        capture_output=True, text=True,
    )
    if card.returncode != 0:
        errors.append(f"bless.py failed on the demo project: {card.stderr.strip()}")
    else:
        for needle in ("程式碼祈福卡", "護符", "解曰"):
            if needle not in card.stdout:
                errors.append(f"bless.py output is missing '{needle}'")
    data = subprocess.run(
        [sys.executable, str(script), str(demo), "--json"],
        capture_output=True, text=True,
    )
    try:
        parsed = json.loads(data.stdout)
        notes.append(f"demo scan: merit {parsed['merit']}, grade {parsed['grade']}")
    except (json.JSONDecodeError, KeyError) as exc:
        errors.append(f"bless.py --json is not valid JSON: {exc}")

    show = subprocess.run(
        [sys.executable, str(celebrate), str(demo), "--no-wait", "--plain"],
        capture_output=True, text=True,
    )
    if show.returncode != 0:
        errors.append(f"celebrate.py failed on the demo project: {show.stderr.strip()}")
    elif "press any key" not in show.stdout:
        errors.append("celebrate.py output is missing the dismiss hint")

# ---------------------------------------------------------------- files

for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if path.suffix in {".md", ".json", ".jsonl", ".yml", ".mmd"} and not path.read_text(encoding="utf-8").strip():
        errors.append(f"{path.relative_to(ROOT)}: empty file")

# ---------------------------------------------------------------- report

if errors:
    print("\n".join(errors))
    sys.exit(1)
for note in notes:
    print(note)
print(f"ok: {len(skills)} skill(s) valid, {len(ids)} eval cases")
