# Design notes

What each choice buys, and what it costs.

## One skill, not seven

`coach` is a workflow, so it needs seven skills and a router. A blessing is one action with one output, so it stays one skill. Adding `bless-plan` or `bless-retro` would be inventing steps the ritual does not have.

**Cost:** there is nothing to compose. If the ritual grows a second mode (say, a weekly team blessing), that is when a second skill earns its place.

## Five sections, always in the same order

The card is a fixed shape because people read it in a hurry. Case file first so the reader knows what was blessed, cleansing second so the facts arrive before the poetry, verse third as the pause, talisman fourth as the image they remember, dedication last as the only part that changes behaviour.

**Cost:** small repos get a card that feels long for twelve lines of code. `--short` exists for that, but the short card still keeps all five headings.

## A read-only scanner instead of a linter

A linter needs a toolchain, a config file and write access to the environment. A blessing should run anywhere a Python interpreter exists, including on someone else's repo in five seconds. So the scanner is 500 lines of standard library, no network, no execution of the scanned code.

**Cost:** it misses most real bugs. That is stated in the card, in the README, and in the first rule of the skill. It is a finder of smells, not a gate.

## Merit score, capped and floored

Each finding has a weight and a cap, so one hundred TODOs cannot push the score below zero and one hard-coded key can still ruin an otherwise clean file. The caps keep the score readable; the weights encode "a leaked key matters more than a long line".

**Cost:** the number looks more authoritative than it is. The skill tells the model to call it a ritual counter whenever anyone asks.

## A verse chosen by hash

Random verses would make the ritual theatre: bless twice, get two different fortunes, believe neither. Hashing the content means the same code always gets the same verse, and a one-character change visibly changes the fortune. It is the cheapest way to make a playful thing feel honest.

**Cost:** with twelve verses and four grades, repetition is common. That is fine; temples reuse the same slips too.

## The talisman is a file, not a string in the prompt

Keeping the ASCII art in `assets/blessing.txt` means the model outputs bytes instead of reconstructing an image from memory, which it would get wrong. The cost is one more file to ship, and a rule that says never to edit it.

## Chinese prayers, English instructions

The instructions are English so the skill can be forked and read by anyone, the same way `coach` is. The prayers stay in Traditional Chinese with English versions beside them, because a blessing written in translation loses the thing that makes it worth saying.

**Cost:** two languages to keep in sync. The `check.py` script only verifies structure, not translation quality.

## The talisman takes the screen

`celebrate.py` switches to the alternate screen buffer, so the splash never scrolls into the user's history and the shell comes back untouched. Raw mode reads one byte and restores the terminal settings in a `finally`, because a crash in raw mode leaves a terminal that no longer echoes.

**Cost:** alternate-screen tricks fail on dumb terminals and in some remote shells. The script falls back to a plain print when stdin is not a tty, which also keeps CI from hanging.

## Celebrate, but only after the build passes

A ritual that fires on failure teaches the user that both the ritual and the report are noise. The skill's seventh rule makes the condition explicit, and eval case b11 tests it.

**Cost:** the agent has to judge "done", and agents like to declare victory early. The rule says the task must be verified, not merely attempted.

## What was deliberately left out

- **Auto-fix.** A ritual that edits code is a refactor wearing a costume.
- **Network calls.** No telemetry, no model calls, no registry lookups.
- **A grade for the repo.** Badges that say "A+" invite people to game the score instead of reading the card.
