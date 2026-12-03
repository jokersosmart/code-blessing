# code-blessing

[![check](https://github.com/jokersosmart/code-blessing/actions/workflows/check.yml/badge.svg)](https://github.com/jokersosmart/code-blessing/actions/workflows/check.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![python 3.9+](https://img.shields.io/badge/python-3.9%2B-informational.svg)](#requirements)

Bless code before it ships, and celebrate when the task is done.

Five steps — case file, cleansing, verse, talisman, dedication — in one skill. Human-written, AI-generated and mixed code all get the same treatment, in Claude Code, Cursor, Codex, Kimi Code, Manus or anything else that reads `SKILL.md`.

![The blessing workflow](images/workflow.png)

It does two things that normally do not sit together: it recites a prayer, and it runs a real scan.

What comes back is a fortune slip that also lists the swallowed exceptions and the keys nobody can account for, each with one action. A real one: [`examples/blessing-card.md`](examples/blessing-card.md).

## The flow

| Step | What it does | Leaves behind |
| --- | --- | --- |
| 1 | **Case file** — scope, source, occasion | What is being blessed, and why |
| 2 | **Cleansing** — `bless.py`, read-only scan | Findings, each mapped to one action |
| 3 | **Verse** — one of seven passages | A fortune slip, reproducible from the code |
| 4 | **Talisman** — 125 × 48 ASCII art | The image people remember |
| 5 | **Dedication** — prayer into work | Concrete next steps, issues, a PR comment |

The verse is a hash of the content, so the same code always draws the same slip and a one-character change visibly changes the fortune. Random verses would make the whole thing theatre.

## When a task is done

The talisman is also a completion ritual. When the work is finished, `celebrate.py` takes over the terminal, prints the talisman line by line, and waits for any key. Then it restores the screen, so the shell comes back exactly as it was.

<img src="images/celebrate.png" alt="The talisman on task completion" width="760">

```bash
python3 skills/bless/scripts/celebrate.py . --message "任務完成"
```

| Flag | What it does |
| --- | --- |
| `--message "…"` | One line above the slip, e.g. 任務完成 |
| `--fast` | Skip the line-by-line reveal |
| `--plain` | No colour (also honours `NO_COLOR`) |
| `--no-wait` | Print once and exit, never block |
| `--art FILE` | Use a different talisman |
| `--version` | Print the version |

The talisman is 125 × 48 characters. Give the window about 130 × 62 and the whole thing fits at full size; if the window is shorter, `celebrate.py` prints it in the scrollback instead of squashing 48 rows into half, and says so in one line. If it is narrower than 125 columns the art is scaled down by area averaging, not by dropping every other character, so the picture still reads. If stdin is not a terminal it prints once and exits, and it never celebrates a failed build or blocks a pipeline.

## Install

### Requirements

Python 3.9 or newer, nothing else — both scripts use the standard library only.

### macOS and Linux

One script, every tool it can find:

```bash
git clone https://github.com/jokersosmart/code-blessing.git
cd code-blessing
./install.sh            # installs into every agent found on this machine
./install.sh --dry-run  # show the paths first
```

Or pick one target: `./install.sh --claude`, `--cursor`, `--codex`, `--kimi`, `--manus`, `--agents`. The script copies rather than symlinks, so the repo can be moved afterwards.

| Tool | Where it looks | Install |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/`, plus plugin marketplaces | `./install.sh --claude` or `/plugin marketplace add jokersosmart/code-blessing` |
| Cursor | `~/.cursor/skills/`, `~/.agents/skills/`, and it also reads `~/.claude/skills/` and `~/.codex/skills/` | `./install.sh --cursor` |
| Codex | `~/.codex/skills/` | `./install.sh --codex` |
| Kimi Code | `~/.kimi-code/skills/`, `~/.agents/skills/` | `./install.sh --kimi` |
| Manus | `~/.manus/user-skills/` | `./install.sh --manus` |
| Anything else with Agent Skills | any skills directory | copy `skills/bless` there |

### Windows

`install.sh` is a bash script, so PowerShell users copy the folder instead. Python is usually reached through the launcher as `py -3`:

```powershell
git clone https://github.com/jokersosmart/code-blessing.git
cd code-blessing
copy-item -recurse skills\bless "$HOME\.claude\skills\bless"   # or .cursor\skills, .codex\skills, .agents\skills
py -3 skills\bless\scripts\celebrate.py . --message "任務完成"
```

Windows Terminal or PowerShell 7 draws the screen correctly; older consoles fall back to plain text on their own.

The skill folder is self-contained — `SKILL.md`, `scripts/`, `references/`, `templates/`, `assets/` — so a plain `cp -r skills/bless <anywhere>` is a valid install too. Restart the agent or start a new session to pick it up.

No agent? The scanner runs on its own, standard library only:

```bash
python3 skills/bless/scripts/bless.py . --short
python3 skills/bless/scripts/bless.py src/ app.py --out blessing.md
python3 skills/bless/scripts/bless.py . --json
```

## Start here

In Claude Code with the plugin installed, `/bless` is the shortcut. Everywhere else, say it in a sentence:

```text
/bless the code in src/ before I deploy
```

Before a merge:

```text
/bless this PR and post the card as a comment
```

The morning after an agent wrote 900 lines:

```text
/bless what the agent wrote yesterday, it's mostly AI-generated
```

When the work is finished:

```text
任務完成，請出護符
```

## The seven rules inside

1. Prayer and verification are separate tracks
2. The verse is reproducible, never random
3. Read-only: no edits, no fixes, no commits
4. Never print secret values, file and line only
5. No false comfort: "no findings from the rules", never "the code is fine"
6. Merit is a dial, not a grade
7. Celebrate only what is finished

Every card closes with the same line: this ritual is read-only and guarantees nothing about correctness, security or availability.

## Why it is shaped this way

- **One skill, not seven.** A blessing is one action with one output. `coach` needs seven skills because it is a workflow; this is not.
- **A scanner, not a linter.** A linter needs a toolchain and a config. This runs anywhere a Python interpreter exists, in five seconds, on someone else's repo.
- **State lives in files.** The talisman is `assets/blessing.txt`, not a string the model tries to remember.
- **Done is checkable.** `scripts/check.py` validates the skill, the manifest, the talisman dimensions and the evals, on every push.

More in [`docs/design-notes.md`](docs/design-notes.md), including what each choice costs.

## Repo tour

| Path | What it is |
| --- | --- |
| `skills/bless/SKILL.md` | The skill: five steps, seven rules, the completion ritual |
| `skills/bless/scripts/bless.py` | Scan, score, draw the verse, render the card |
| `skills/bless/scripts/celebrate.py` | Full-screen talisman, press any key to dismiss |
| `skills/bless/references/prayers.md` | Seven passages, Chinese and English |
| `skills/bless/references/checks.md` | Every rule, its penalty, its false positives |
| `skills/bless/assets/blessing.txt` | The talisman. Do not edit |
| `images/talisman.png` | The talisman at full size, 125 × 48 characters |
| `images/celebrate.png` | The completion screen in a 130 × 62 terminal, all 48 rows |
| `install.sh` | Copies the skill into Claude Code, Cursor, Codex, Kimi, Manus |
| `.claude-plugin/` | Plugin and marketplace manifests |
| `docs/patterns.md` | Six places the ritual pays off, and three where it does not |
| `docs/design-notes.md` | What each choice buys and costs |
| `examples/demo_project/` | Deliberately imperfect code to bless |
| `examples/blessing-card.md` | Real output for that project |
| `evals/` | Twelve cases and a rubric |
| `scripts/check.py` | Validates the skill, manifest, talisman and evals |
| `CHANGELOG.md` | What changed and when |

## What it looks at

| Finding | Rule |
| --- | --- |
| Suspected hard-coded secrets | Assigned long strings, AWS keys, private key headers, `sk-` / `ghp_` shapes |
| Swallowed exceptions | `except:` or `except Exception:` with nothing after it |
| TODOs | `TODO`, `FIXME`, `HACK`, `XXX`, `TEMP` |
| Placeholders | `your_api_key`, `example.com`, `changeme` |
| Leftover debug output | `print`, `console.log`, `debugger`, `pdb.set_trace` |
| Commented-out code | Three or more code-shaped comment lines in a row |
| Long lines | Over 160 characters |
| No tests | No `test_*.py`, `*_test.py`, `*.test.js`, `*.spec.ts` or `tests/` |
| Source guess | `generated by`, `copilot`, `claude`, `gpt-4` markers |

Weights, caps and known false positives are in [`checks.md`](skills/bless/references/checks.md).

## What it never does

- **Never writes.** No formatting, no auto-fix, no commits.
- **Never executes the code it scans,** and never calls the network.
- **Never guarantees anything.** No type checks, no tests, no security review.
- **Never prints a secret.** File and line only, and it still says to rotate the key.

## Evals

Twelve cases in [`evals/cases.jsonl`](evals/cases.jsonl), scored with [`evals/rubric.md`](evals/rubric.md). They test the rules that are easy to break: false comfort, random verses, unasked edits, leaked secrets, a perfect score for an empty folder, a celebration on a failed build.

## Make it yours

Add a finding: a regex at the top of `bless.py`, a counter in `analyse()`, a weight in `score()`, a label and an advice line, then a row in `checks.md`. Add a passage: one more entry in `prayers.md`, same shape — four lines, admit the uncertainty, end on an action. `python3 scripts/check.py` will tell you if you missed something.

## Writing style

Answer first, no warm-up sentences, lists grouped, no repeated summary at the end — the same style as [coach](https://github.com/jokersosmart/coach).

## 中文

**code-blessing 是給程式碼的一場祈福儀式**：立案、淨化、誦詞、護符、回向五步，一張可貼進 PR 的祝福卡。它同時做兩件平常不會放在一起的事——真的誦一段祈禱詞，也真的掃一遍程式碼（硬編碼密鑰、靜默吞錯、TODO、佔位符、除錯輸出）。人寫的、AI 寫的、兩者混寫的，一視同仁。

任務完成時，它還會把護符請上畫面：

```bash
python3 skills/bless/scripts/celebrate.py . --message "任務完成"
```

護符會一行一行浮現，按任意鍵就關掉，畫面還原成你原本的終端機。CI 或聊天型的代理不會卡住——沒有終端機時它只印一次就結束。

安裝：`./install.sh` 會自動裝進這台機器上找得到的 Claude Code、Cursor、Codex、Kimi Code、Manus；也可以單獨指定 `--claude`、`--cursor`、`--codex`、`--kimi`、`--manus`。技能本身就是一個資料夾，複製到任何讀 `SKILL.md` 的工具都能用。

Windows 的話 `install.sh` 不能用，改用 PowerShell 把 `skills\bless` 整個資料夾複製到對應的技能目錄，再用 `py -3` 執行，指令在安裝章節。

籤詩用內容雜湊決定，同一份程式碼永遠抽到同一支籤。祈福不取代測試，卡片最後一行永遠寫著「不構成任何保證」。

## Contributing

Issues and pull requests are both welcome, in English or Chinese. A pull request is ready when `python3 scripts/check.py` passes locally; CI runs the same script on every push.

One thing is not editable: the talisman in `assets/blessing.txt` is an image, and any reflow breaks it. Everything else — rules, weights, passages — is explained under [Make it yours](#make-it-yours).

If you disagree with a rule, open an issue and say which finding is a false positive. The false positives are documented on purpose, and the list is not closed.

## License

MIT. Design conventions shared with [coach](https://github.com/jokersosmart/coach).
