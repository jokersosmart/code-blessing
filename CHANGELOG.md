# Changelog

## 0.3.1

- The talisman is no longer squashed to fit a short window: scaling follows the terminal width only, so all 48 rows survive.
- When the frame is taller than the window, it prints into the scrollback and says how big the window needs to be, instead of shrinking the art.
- Narrow terminals now get an area-averaged downscale instead of dropping every other character, which used to turn the picture into noise.
- `images/celebrate.png` recaptured in a 130 × 62 terminal; `images/talisman.png` redrawn at full size.

## 0.3.0

- Added `celebrate.py`: the talisman takes over the terminal when a task is done, then any key restores the screen.
- Added `install.sh`, which copies the skill into Claude Code, Cursor, Codex, Kimi Code, Manus and `~/.agents/skills`.
- `SKILL.md` gained a "When the task is done" section and a seventh rule: celebrate only what is finished.
- Added eval cases b11 and b12: no celebration on a failed build, no blocking in headless runs.
- Added `images/celebrate.png`, captured from a real pseudo-terminal.
- The talisman art is sampled down when the terminal is smaller than 125 × 48.

## 0.2.0

- Restructured as a Claude Code plugin: `.claude-plugin/plugin.json` and `marketplace.json`.
- Skill moved to `skills/bless/`, with its own scripts, references, templates and assets.
- `SKILL.md` rewritten in English, six rules, same five-step ritual.
- Added `evals/` — ten cases and a rubric.
- Added `docs/design-notes.md` and `docs/patterns.md`.
- Added `scripts/check.py`, which validates the skill, the manifest, the talisman (48 × 125) and the evals, and smoke-tests `bless.py`.
- Added a workflow diagram.
- Fixed: an empty folder no longer earns a 100/100 blessing; the script exits 2 and says the ritual did not happen.
- Fixed: English cards no longer mix in Chinese language stats.

## 0.1.0

- First release: five-step ritual, `bless.py` scan, twelve verses, ASCII talisman, blessing card, PR comment workflow.
