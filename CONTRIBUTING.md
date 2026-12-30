# Contributing to TENOVA Midjourney V9 Director

Thanks for helping improve the skill. This project is a **rules-and-knowledge** skill for Midjourney V9 visual direction: every change is expected to keep a clear line between **official Midjourney facts**, **community practice**, and **project rules**.

- [TENOVA 十全邀品策](https://tenova.vorvi.cn) × [OmniAiLab](https://www.omniailab.cn)
- Maintainer: Mochiball ([GitHub](https://github.com/tomatoparkdao))
- License: [MIT](LICENSE)

---

## 1. Ground rules

| Rule | What it means in practice |
|---|---|
| **Official facts first** | Any statement about a Midjourney model, parameter, range, default or UI label must be traceable to a dated official source in `references/official-sources.md`. If you cannot verify it, mark it as unverified instead of asserting it. |
| **No legacy parameters revived** | `--cref`, `--cw`, `--oref`, `--ow`, `--quality`, `--turbo`, `::` weights and Retexture do not work on V8.x/V9. Do not add them as V9 features; add migration notes instead. |
| **Identity first, aesthetics free** | The core principle is *Identity Consistency × Aesthetic Freedom*. Identity traits are hard constraints; lighting, colour, composition, lens, styling and mood are **not** constrained by default (Mode A). Do not introduce new "always add X" defaults. |
| **Honest verification status** | Every claim is tagged `S` (static/offline check), `B` (browser-operation verified) or `G` (real generation verified). Never upgrade a status without evidence. |
| **No invented results** | No fabricated test pass rates, star counts, benchmark numbers, UI coordinates or "100% consistency" promises. |
| **Lean entry point** | `SKILL.md` stays under the 20,000-character body budget. Detail belongs in `references/`, `workflows/`, `templates/` or `docs/`, loaded on demand. |
| **No new dependencies** | Scripts use the Python 3.10+ standard library only. No network calls, no paid APIs, no MCP servers, no third-party packages. |
| **No private material** | Never commit API keys, cookies, session data, personal character cards, reference photos of real people without written permission, chat logs, or absolute local paths. |

---

## 2. Where things go

| You want to add… | Put it in… | Notes |
|---|---|---|
| A V9 fact, range or UI label | `references/v9-parameters.md` / `web-interface.md` + `references/official-sources.md` | Add the source URL and the verification date |
| A character-consistency playbook entry | `references/character-playbook.md` | Follow the 13-field structure of `P01`–`P16`; the validator enforces it |
| A new workflow | `workflows/<name>.md` | Add a routing row in `SKILL.md` §3 and a line in §8 file index |
| A reusable prompt or form | `templates/` | Keep prompts in English code blocks; keep Markdown tables GitHub-aligned |
| A rule the validator should enforce | `scripts/validate_skill.py` | Add a dedicated section (`8x`) and cover it with an offline case |
| A regression case | `tests/*-cases.json` | Supported kinds: `prompt` (runs `validate_parameters.py`) and `doc` (keyword coverage) |
| A longer explanation | `docs/` | Reference it from `SKILL.md` §8 |

---

## 3. Local checks (required before a PR)

```bash
python scripts/validate_skill.py          # must print PASS with 0 errors
python tests/run_offline_tests.py         # all suites must PASS
python scripts/validate_parameters.py "editorial portrait, soft window light --ar 4:5"
```

What each check covers:

| Command | Covers |
|---|---|
| `scripts/validate_skill.py` | Required files, frontmatter (`name`/`description` limits), UTF-8, relative references, orphan files, Python syntax, JSON parsing, 13-field playbook coverage, Operator/character/aesthetic/open-source rules, privacy patterns |
| `tests/run_offline_tests.py` | Prompt/parameter rules (legacy-parameter rejection, over-constraint warnings) and document keyword coverage |
| `scripts/validate_parameters.py` | A single prompt: syntax, parameter support, value ranges, conflicts, `W_OVERSPEC` / `W_NO_MANY` warnings |

> These are **offline rule checks (S)**. They do not call Midjourney and do not prove visual quality. If your change touches generation strategy, say in the PR which real checks (`B`/`G`) were run and which were not.

---

## 4. Style guide

- **Language**: the skill body and references are written in Simplified Chinese with English prompt templates. `README.md` is English; `README.zh-CN.md` is Simplified Chinese. Keep both READMEs factually identical.
- **Tables**: GitHub-flavoured Markdown, consistent separator rows, numeric columns right-aligned (`---:`), no over-wide tables that wrap badly.
- **Code blocks**: keep prompt lines under ~100 characters; one parameter set per line; no trailing punctuation after parameters.
- **Branding**: every Markdown file ends with the brand footer line already present in the repo; do not remove it, do not add marketing copy inside the skill rules.
- **No emoji decoration** in rule documents.

---

## 5. Pull request checklist

1. `validate_skill.py` → PASS (0 error / 0 warning).
2. `run_offline_tests.py` → all cases PASS.
3. New facts cite an official URL + verification date.
4. No legacy parameter presented as a V9 feature.
5. No private data, credentials or absolute local paths.
6. `CHANGELOG.md` has an entry under a new or existing version heading.
7. READMEs updated if user-facing behaviour, install steps or file counts changed.

---

## 6. Reporting issues

Open an issue at <https://github.com/tomatoparkdao/tenova-midjourney-v9-director/issues> with:

- what you were trying to create (mode A / B / C, character task or not);
- the exact prompt and parameters (remove personal data);
- what the web UI showed (version, model label, error text);
- which document you followed.

For security or privacy problems (for example a leaked credential or personal image), do not open a public issue — contact **yapbinglam@gmail.com** directly.

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
