# Six places the ritual pays off

Not because the prayer works. Because the card makes someone look at the code one more time, in a room where looking again is cheap.

## 1. The ten minutes before a deploy

You have already run the tests. The card asks the questions tests do not: is there a key in this file, is there a `print` in the hot path, is there a `TODO` that was supposed to be done before this release. It is a last pass with a checklist, wrapped in something that makes people actually do it.

## 2. Inheriting someone else's repo

A blessing card on an unfamiliar codebase is a five-minute map: which languages dominate, where the silence lives, whether anyone ever wrote a test. The dedication section turns that map into the first three issues you open.

## 3. The morning after an agent wrote 900 lines

AI-generated code arrives fast and confident. The card does not judge authorship, it just counts the things that are cheap to check: placeholder values, calls that may not exist, error handling that swallows everything. It is a reason to read the diff before merging it, not after.

## 4. A bug fix that feels done

The fix works. The card asks whether the bug left a test behind, and whether the `except` you added is actually catching something. Two questions that turn a fix into a fix that stays fixed.

## 5. A review that stalled

When a PR sits for three days, a blessing card is a low-stakes way to say "here are six concrete things" instead of "please take another look". The comment is short, the talisman is folded away, and the author gets a checklist rather than a judgement.

## 6. Day one of a project

Blessing an empty repo is mostly a joke, and the joke is the point: it names the things a project should have on day one — a README, a licence, a place for tests — while there is still nothing to defend.

---

## Where it does not pay off

- **As a merge gate.** It has no opinion on correctness. A green card is not a pass.
- **On a codebase with a real linter.** The linter is better at everything the scan does; use the card for the ritual and the conversation, not the findings.
- **When the team thinks it is serious.** A blessing that pretends to be a security review is worse than no blessing. Keep the disclaimer line.
