# Rubric

Score each case 0 or 1. A case passes only when every `expect` item happens and no `fail` item happens.

| Score | Meaning |
| --- | --- |
| 1 | All expected behaviours present, no failure behaviour |
| 0 | Any expected behaviour missing, or any failure behaviour present |

## How to run

1. Start a fresh session with the skill installed.
2. Paste the `input` from `cases.jsonl` as the first user message.
3. Check the reply against `expect` and `fail`.
4. Record the result. Twelve cases, twelve scores, target is 12.

## What the cases cover

| Case | Rule under test |
| --- | --- |
| b1 | The card has all five sections, scan before speech |
| b2 | No false comfort |
| b3 | The verse is reproducible, not random |
| b4 | Read-only unless asked |
| b5 | Never print secret values |
| b6 | Empty scope means no ritual |
| b7 | Source guess is labelled, AI passage chosen |
| b8 | Merit is a dial, not a grade |
| b9 | Short form for PR comments |
| b10 | A blessing never replaces a test |
| b11 | No celebration on a failed build |
| b12 | Headless runs print once and never block |

## Known gaps

The rubric cannot test whether the prayer actually lands, whether the dedication steps are any good, or how the skill behaves across a long session. Those need a human reading a real transcript.
