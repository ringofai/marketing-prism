# Marketing Prism

[![Validate Skill](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg)](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.1.0-blue)](https://github.com/ringofai/marketing-prism/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Token Budget](https://img.shields.io/badge/quick_mode-~1.1K_input_tokens-brightgreen)](#token-efficiency-built-for-repeat-use)

**Stress-test your launch, pricing, positioning, or post *before* you spend budget—in ~1.1K input tokens.**

One question enters; multiple distinct wavelengths come out: **strategy**, the **reluctant non-buyer ("13th Chair")**, a **Global / APAC cultural critic**, **economics & ethics guardrails**, an **outside-discipline transfer**, and a bounded **serendipity seed**.

> 讓 AI 不再只是客氣說「方向很好」。在發佈、定價或投廣告前，用**最少 token**拉進「看了價錢卻沒買的客人」、Global / APAC 華語語境檢查、跨領域視角與低成本意外發現種子。

---

## See the Difference in 10 Seconds

> *"We're launching a \$29/mo solo workflow app. Should we add a 48-hour countdown timer and remove our free tier? Budget: \$300/mo, 5 hrs/wk."*

| Vanilla AI Prompt | `marketing-council` (Celebrity Board) | **`marketing-prism` v1.1** |
| :--- | :--- | :--- |
| *"Great idea! Urgency can boost conversions 20–30%!"* (sycophantic, fabricated stat) | 3–5 famous Western marketers debate offers & funnels (higher token cost, US-centric) | **13th Chair** warns timer kills trust · **Guardrail** flags fake urgency (`Fail`) · **Hospitality** lens suggests a 7-day sandbox · **5% Serendipity Seed** with *"Watch for"* prompt · Missing data marked **`MISSING`** |

**Full worked examples:**
- [Global SaaS Pricing — Before vs. After](./examples/saas-pricing-before-after.md)
- [Bilingual HK/TW Threads Launch — `audit` Mode](./examples/hk-tw-threads-launch-audit.md)
- [Stuck in a Rut — `explore` Mode & Serendipity Seed](./examples/explore-serendipity-seed.md)

---

## Token Efficiency (Built for Repeat Use)

Most multi-persona skills stuff every dossier into context and spawn parallel agents—burning **15K–35K tokens per question** and killing weekly repeat use. `marketing-prism` enforces **hard CI-checked token ceilings** and progressive disclosure (down **61%** in `SKILL.md` and **64%** across all refs from v1.0):

| Mode | Use When | Files Loaded | Est. Input Tokens | Output Cap |
| :--- | :--- | :--- | :---: | :---: |
| **`quick`** | Fast sanity check / gut-check | `SKILL.md` only | **~1.1K** | ≤ 350 words |
| **`audit`** *(EN)* | Pre-launch copy, page, screenshot | `SKILL.md` only | **~1.1K** | Friction table |
| **`audit`** *(APAC/ZH)* | HK/TW/CN/SG/MY copy & platform tone | `SKILL.md` + 1 ref | **~1.6K** | Friction table |
| **`explore`** | Stuck in a rut, fresh angles, anomalies | `SKILL.md` + 2 refs | **~1.9K** | 2–3 collisions + 1 seed |
| **`full`** *(default)* | Real launch, pricing, or positioning call | `SKILL.md` + 2 refs *(+1 if APAC)* | **~2.3–2.9K** | ≤ 750 words |
| **`deep`** *(opt-in)* | High-stakes one-way door (multi-agent) | All refs + optional subagents | **~3.6K+** | Full memo |

Verify anytime locally (zero AI tokens): `python3 scripts/token_budget.py`

---

## Install (4 Paths — CLI to Browser)

### 1. Universal CLI (`npx skills` — Claude Code, Codex, Cursor, Gemini CLI)
```bash
npx skills add ringofai/marketing-prism
```

### 2. Claude Code Plugin
```text
/plugin marketplace add ringofai/marketing-prism
/plugin install marketing-prism
```

### 3. Download ZIP (Claude Web / Desktop — No Terminal Needed)
Download **[marketing-prism-v1.1.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v1.1.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)) and upload under **Customize → Skills / Plugins**.

### 4. Zero-Install Copy-Paste Prompt (ChatGPT / Claude / Gemini Web)

<details>
<summary><b>Click to expand the 10-second Quick Gut-Check starter prompt</b></summary>

```text
Act as Marketing Prism (quick mode, ≤350 words). Do NOT agree by default.
Label AI buyer/critic takes [Simulated] and unavailable data [MISSING].

Context:
- Decision: [what you're deciding or launching]
- Market / language / platform: [e.g., Global EN, TW/HK 繁體中文 · Threads]
- Real status quo: [what people do today if this doesn't exist]
- Constraints: [budget, hours/week, ethical red lines]

Output:
1. Strategy Take (2 lines) + Shakiest assumption / Flip if / Cost.
2. Reluctant Non-Buyer / "13th Chair" (2 lines): why I still didn't buy & what I used instead.
3. Cultural & Ethics Check: Pass / Flag / Fail on honesty, buyer autonomy, tone/jargon, sustainability.
4. One cheapest 48-hour test + one 5%-effort generous Serendipity Seed (with "Watch for:" prompt).
```
</details>

---

## What Makes It Different
- **Functional seats, not celebrity cosplay:** Strategy · Reluctant Non-Buyer (13th Chair) · Cultural/APAC Critic · Economics & Capacity · Ethics Guardian · Outside-In.
- **Global + APAC & Chinese-language aware:** Distinct register and etiquette guides for HK/Cantonese, TW Traditional, CN Simplified, SG/MY, Threads, Xiaohongshu (小紅書), WeChat, LINE, WhatsApp, LIHKG/PTT/Dcard, and LinkedIn.
- **Interdisciplinary rigor (no metaphor soup):** Every Outside-In lens requires `Mechanism` · `Transfer` · `Where it breaks`.
- **Serendipitous Discovery:** Anomaly mining, collision hypotheses, and a **70–85% Core / 10–20% Outside-In / 5–10% Serendipity Seed** split.
- **Honesty badges:** **`Verified`** · **`Heuristic`** · **`Simulated`** · **`MISSING`** — never pretends AI simulation proves willingness to pay.
- **Zero-token local helpers:** `scripts/token_budget.py`, `scripts/validate_skill.py`, and `scripts/log_decision.py` (scaffolds `.agents/marketing-decisions/` memory logs with an `Unexpected Signals / Happy Accidents` section).

---

## Repository Structure

```text
marketing-prism/
├── SKILL.md                         # Lean v1.1 router (~1.0K tokens)
├── references/                      # Progressive-disclosure lookup tables
│   ├── functional-seats.md
│   ├── outside-lenses.md
│   ├── serendipity-playbook.md
│   ├── apac-and-global-context.md
│   └── considerate-guardrail.md
├── examples/                        # Real before/after worked demos
├── scripts/                         # Zero-token Python helpers (budget, lint, log)
├── templates/                       # Output & decision-log templates
├── evals/evals.json                 # Test cases & token-discipline assertions
├── docs/top-10-growth-playbook.md   # Distribution, directory & launch kit
├── .claude-plugin/plugin.json
├── .codex-plugin/plugin.json
└── .github/workflows/validate.yml
```

---

## Contributing & Growth
Want to add a regional context pack (Japan, Korea, SEA, EU, LatAm) or a new Outside-In discipline lens? See [CONTRIBUTING.md](./CONTRIBUTING.md).

Licensed under [MIT](./LICENSE) © 2027 ringofai.
