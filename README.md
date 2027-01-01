# Marketing Prism

[![Validate Skill](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg)](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.3.0-blue)](https://github.com/ringofai/marketing-prism/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Token Budget](https://img.shields.io/badge/quick_mode-~1.3K_input_tokens-brightgreen)](#token-efficiency-built-for-repeat-use)

**Stop letting AI tell you a weak marketing idea is "great"—or turn a bold one beige.**

Run your launch, pricing, positioning, or draft past a **reluctant non-buyer ("13th Chair")**, blunt critique, ethics check, and outside-industry angle *before* you spend money. **Dual-Track** (`Conversion` vs. `Brand/Asymmetric`) so it kills Quibi-style waste without ruining Liquid Death-style edge.

> Backtested blind on **Liquid Death, Duolingo, Red Bull Stratos, and Quibi** — see [Real-World Backtest & Calibration](./docs/real-world-backtest.md).

---

## Why Use This Instead of a Plain Chat Prompt?

> *"We're launching a \$29/mo solo workflow app. Should we add a 48-hour countdown timer and drop our free tier? Budget: \$300/mo, 5 hrs/wk."*

| Vanilla AI Prompt | Typical "Marketing Council" Skill | **`marketing-prism` v1.2** |
| :--- | :--- | :--- |
| *"Great idea! Urgency can boost conversions 20–30%!"* (polite yes-man, fake stat) | Long debate between famous marketers (heavy token burn, lots of text) | **13th Chair** warns the timer kills trust · **Guardrail** flags fake urgency (`Fail`) · **Outside-In** suggests a 7-day sandbox · **5% luck seed** with *"Watch:"* prompt · Missing data stays **`MISSING`** |

**Worked examples:**
- [Global SaaS Pricing — Before vs. After](./examples/saas-pricing-before-after.md)
- [Stuck in a Rut — `explore` Mode & Serendipity Seed](./examples/explore-serendipity-seed.md)
- [Non-English / Localization Audit Example (HK/TW Threads)](./examples/hk-tw-threads-launch-audit.md)

---

## 5 Blunt Reasons to Install

1. **Kills AI "yes-man" bias.** Seats a **non-buyer ("13th Chair")** who explains why they closed your tab and went back to Notion, Excel, or doing nothing.
2. **Cheap enough to use every week.** `~1.2K` input tokens in `quick` mode—CI-enforced budgets so you don't torch your quota.
3. **Blunt, practical, zero fluff.** Leads with what's broken and gives you a usable rewrite line—no textbook essays.
4. **Honest about risk & unknowns.** Flags fake scarcity, unverified claims, and bad unit economics. Missing data stays **`MISSING`**.
5. **Breaks marketing's echo chamber.** Pulls one concrete move from outside marketing (hospitality, journalism, architecture) plus one tiny 5%-effort test for unexpected demand.

---

## Token Efficiency (Built for Repeat Use)

Most multi-persona skills stuff every dossier into context and spawn parallel agents—burning **15K–35K tokens per question**. `marketing-prism` enforces **hard CI-checked token ceilings** and progressive disclosure:

| Mode | Use When | Files Loaded | Est. Input Tokens | Output Cap |
| :--- | :--- | :--- | :---: | :---: |
| **`quick`** | Fast sanity check / gut-check | `SKILL.md` only | **~1.3K** | ≤ 300 words |
| **`audit`** *(EN)* | Draft copy, landing page, screenshot | `SKILL.md` only | **~1.3K** | Table + rewrites |
| **`audit`** *(localized)* | Regional / non-English tone & jargon | `SKILL.md` + 1 ref | **~1.9K** | Table + rewrites |
| **`explore`** | Stuck in a rut, fresh angles, anomalies | `SKILL.md` + 2 refs | **~2.2K** | 2–3 plays + 1 seed |
| **`full`** *(default)* | Real launch, pricing, or positioning call | `SKILL.md` + 2 refs | **~2.6K** | ≤ 600 words |
| **`deep`** *(opt-in)* | High-stakes one-way door (multi-agent) | All refs + optional subagents | **~3.9K+** | Full memo |

Check anytime locally (0 AI tokens): `python3 scripts/token_budget.py`

---

## Install (Any Major Agent — CLI to Browser)

### 1. Universal CLI (`npx skills` — Open `SKILL.md` Standard)

| Agent | Install Command |
| :--- | :--- |
| **Auto-detect / Claude Code** | `npx skills add ringofai/marketing-prism` |
| **Cursor** | `npx skills add ringofai/marketing-prism -a cursor` |
| **Gemini CLI** | `npx skills add ringofai/marketing-prism -a gemini-cli` |
| **Antigravity (CLI & IDE)** | `npx skills add ringofai/marketing-prism -a antigravity` |
| **Codex CLI** | `npx skills add ringofai/marketing-prism -a codex` |

Also compatible with **OpenClaw**, **GitHub Copilot**, **Windsurf**, and **OpenCode** via the open `SKILL.md` format (copy this folder into your agent's skills directory).

### 2. Claude Code Plugin
```text
/plugin marketplace add ringofai/marketing-prism
/plugin install marketing-prism
```

### 3. Download ZIP (Claude Web / Desktop — No Terminal Needed)
Download **[marketing-prism-v1.3.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v1.3.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)) and upload under **Customize → Skills / Plugins**.

### 4. Zero-Install Copy-Paste Prompt (ChatGPT / Claude / Gemini Web)

<details>
<summary><b>Click to expand the 10-second Quick Gut-Check starter prompt</b></summary>

```text
Act as Marketing Prism (quick mode, ≤300 words). Write like a blunt, experienced
marketer—no polite warm-up, no textbook jargon. Pick track first:
[Conversion] or [Brand/Asymmetric]. Label AI buyer/critic takes [Simulated]
and missing data [MISSING].

Context:
- Decision: [what you're deciding or launching]
- Market / channel: [e.g., Global EN SaaS · LinkedIn / X / landing page]
- Real status quo: [what people do today if this doesn't exist]
- Constraints: [budget, hours/week, red lines]

Output:
1. Verdict + Track (2 lines): what works vs. the #1 thing killing results.
2. Strategist (2 lines) + Risky bet / Wrong if / Who bounces.
3. Non-Buyer / "13th Chair" (2 lines): broken offer, or just not the tribe? What I used instead.
4. Guardrail Check: Pass / Pass (Edge) / Flag / Fail on honesty, autonomy, tone, sustainability.
   (Never sanitize obvious parody/humor; Beige Check: if a rival could steal your rewrite, redo it.)
5. Ship Next: 1 main fix + 1 track-matched test + 1 tiny 5%-effort luck seed ("Watch:").
```
</details>

---

## Built-In Bonus: Multilingual & Localization Ready
The skill automatically replies in the user's language and includes an on-demand regional/platform etiquette reference (`references/apac-and-global-context.md`) that loads *only* when you ask for localized/non-English market checks—keeping default English runs ultra-lean.

## Repository Structure

```text
marketing-prism/
├── SKILL.md                         # Lean v1.3 router (~1.3K tokens)
├── references/                      # Progressive-disclosure lookup tables
│   ├── functional-seats.md
│   ├── outside-lenses.md
│   ├── serendipity-playbook.md
│   ├── apac-and-global-context.md
│   └── considerate-guardrail.md
├── examples/                        # Before/after worked demos
├── scripts/                         # Zero-token Python helpers (budget, lint, log)
├── templates/                       # Output & decision-log templates
├── evals/evals.json                 # Test cases & token-discipline assertions
├── .claude-plugin/plugin.json
├── .codex-plugin/plugin.json
└── .github/workflows/validate.yml
```

## Contributing
Want to add a regional context pack or an Outside-In discipline lens? See [CONTRIBUTING.md](./CONTRIBUTING.md).

Licensed under [MIT](./LICENSE) © 2027 ringofai.
