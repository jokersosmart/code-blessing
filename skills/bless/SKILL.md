---
name: bless
description: Bless code before it ships with a five-step ritual (case file, cleansing, verse, talisman, dedication) that recites a prayer and runs a read-only scan for hard-coded secrets, swallowed exceptions, TODOs, placeholders and leftover debug output. Works on human-written, AI-generated and mixed code. Use when the user says "bless this code", "祈福", "保庇", "祝福這段程式", "pray before deploy", or wants peace of mind before shipping.
license: MIT
---

# Bless

Bless code, then tell the truth about it. The output is one artifact: a blessing card that carries both a prayer and the list of things worth a second look.

Say the limitation once, plainly: a blessing is not a test, and this card guarantees nothing.

## Five steps

### 1. Case file

Name what is being blessed before blessing it:

- Scope: which files, folders, commits or PR.
- Source: human-written, AI-generated, or mixed. If the user did not say, use the scan's guess and label it as a guess.
- Occasion: shipping, a bug just fixed, a refactor, day one of a project, or no reason at all.

### 2. Cleansing

Run the scan and read the result before speaking:

```bash
python3 scripts/bless.py <paths> [--lang zh|en] [--short] [--json] [--out FILE]
```

- Default prints a full card to stdout. `--short` collapses the talisman for PR comments. `--json` is for CI. Exit code 2 means no code files were found and no ritual happened.
- Report what was found, item by item, each mapped to one concrete action.
- When nothing is found, say "no findings from the built-in rules", never "the code is fine".

### 3. Verse

Pick one passage from `references/prayers.md` and quote it whole. Match the occasion:

| Occasion | Passage |
| --- | --- |
| About to ship | 上線祈禱詞 |
| Bug just fixed, ready to merge | 修補祈禱詞 |
| Large refactor, deleting old code | 重構祈禱詞 |
| Day one, new repo | 開光祈禱詞 |
| Mostly AI-generated | AI 生成程式碼祈禱詞 |
| Human and AI mixed | 混合祈禱詞 |
| No occasion, just peace of mind | 日常祈禱詞 |

Reply in the user's language; every passage has an English version.

### 4. Talisman

Output `assets/blessing.txt` exactly as it is, inside a `text` fenced block. Do not re-wrap it, re-flow it, or swap characters: it is a 125 × 48 ASCII image and any edit breaks the picture.

When explaining it, three facts are enough: it is ASCII art, it is built from ten density characters, and the repo keeps a restored image at `images/talisman.png`.

### 5. Dedication

Turn the prayer into something trackable:

- One concrete next step per finding (who, what, by when).
- Offer to open issues, or paste the `--short` card into the PR.
- Remind the user to rerun tests and lint before shipping. The card does not replace them.

## Rules

1. **Prayer and verification are separate tracks.** Never let the ritual stand in for a test.
2. **The verse is reproducible.** The same code always draws the same verse, because the choice is a hash of the content. Say so if asked; it makes the ritual honest instead of theatrical.
3. **Read-only.** Do not modify, format, fix or commit the blessed code unless the user separately asks.
4. **Never print secret values.** File and line only, even when the scan found them.
5. **No false comfort.** No "guaranteed safe", no "all good now". Only what was checked and what was not.
6. **Merit is a dial, not a grade.** If the user asks about the score, say it is a ritual counter with no bearing on code quality.

## Output

The card has five sections — case file, cleansing, verse, talisman, dedication — and one closing line: the disclaimer that this ritual is read-only and guarantees nothing. `templates/blessing-card.md` is the skeleton; the script's output is the reference.

Tone: like the person reading fortunes at a temple. Clear, a little funny, never joking about the risk. Traditional Chinese by default, English when the user writes in English.

## Files

- `scripts/bless.py` — scan, score, draw the verse, render the card. Python 3.9+, standard library only.
- `references/prayers.md` — seven passages, Chinese and English.
- `references/checks.md` — every rule, its penalty, its known false positives, and how to add one.
- `templates/blessing-card.md` — card skeleton.
- `assets/blessing.txt` — the talisman. Do not edit.
