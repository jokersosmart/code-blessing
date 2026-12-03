---
name: bless
description: Bless code before it ships, and celebrate when a task is done. A five-step ritual (case file, cleansing, verse, talisman, dedication) that recites a prayer and runs a read-only scan for hard-coded secrets, swallowed exceptions, TODOs, placeholders and leftover debug output, then shows the talisman full-screen when the work is finished. Works on human-written, AI-generated and mixed code. Use when the user says "bless this code", "祈福", "保庇", "祝福這段程式", "pray before deploy", "任務完成", or wants peace of mind before shipping.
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

## When the task is done

When the work is finished and verified — tests pass, the change is in, the question is answered — show the talisman before signing off:

```bash
python3 scripts/celebrate.py <paths> --message "任務完成"
```

It takes over the terminal, prints the talisman line by line, waits for any key, then restores the screen so the user's shell comes back exactly as it was. Useful flags: `--fast` (no line-by-line reveal), `--plain` (no colour), `--no-wait` (print once and exit).

Run it only when all three hold:

1. **The task is actually done.** Not "probably", not "almost". A blessing after a failed build is a lie.
2. **The host has a terminal.** In a chat-only host, or when stdin is not a terminal, the script prints once and exits without waiting — say so rather than pretending a screen appeared.
3. **The user can see it.** Skip it in CI, in background runs, and when the user asked for a quiet run.

The talisman is 125 × 48 characters and wants a window of about 130 × 62. Do not squash it to fit: if the window is too short, the script prints the whole thing into the scrollback and says how big the window should be; if it is too narrow, it scales by area averaging so the picture still reads. Never "fix" that by resizing the user's terminal, and never reflow the art to make it fit.

In a chat-only host, the equivalent is to end the final message with the talisman in a `text` block, one line saying the task is done, and the verse.

## Rules

1. **Prayer and verification are separate tracks.** Never let the ritual stand in for a test.
2. **The verse is reproducible.** The same code always draws the same verse, because the choice is a hash of the content. Say so if asked; it makes the ritual honest instead of theatrical.
3. **Read-only.** Do not modify, format, fix or commit the blessed code unless the user separately asks.
4. **Never print secret values.** File and line only, even when the scan found them.
5. **No false comfort.** No "guaranteed safe", no "all good now". Only what was checked and what was not.
6. **Merit is a dial, not a grade.** If the user asks about the score, say it is a ritual counter with no bearing on code quality.
7. **Celebrate only what is finished.** A celebration on a broken build teaches the user to distrust both the ritual and your reports.

## Output

The card has five sections — case file, cleansing, verse, talisman, dedication — and one closing line: the disclaimer that this ritual is read-only and guarantees nothing. `templates/blessing-card.md` is the skeleton; the script's output is the reference.

Tone: like the person reading fortunes at a temple. Clear, a little funny, never joking about the risk. Traditional Chinese by default, English when the user writes in English.

## Files

- `scripts/bless.py` — scan, score, draw the verse, render the card. Python 3.9+, standard library only.
- `scripts/celebrate.py` — the full-screen talisman, press any key to dismiss.
- `references/prayers.md` — seven passages, Chinese and English.
- `references/checks.md` — every rule, its penalty, its known false positives, and how to add one.
- `templates/blessing-card.md` — card skeleton.
- `assets/blessing.txt` — the talisman. Do not edit.
