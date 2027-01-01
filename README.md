# Marketing Prism

[![Validate Skill](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg)](https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-2.0.0-blue)](https://github.com/ringofai/marketing-prism/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Token Budget](https://img.shields.io/badge/quick_mode-~1.4K_input_tokens-brightgreen)](#token-efficiency-built-for-repeat-use)

**Find the #1 reason strangers will ignore, distrust, or veto your marketing idea—*before* you build, write, or spend.**

AI made generating copy and ads almost free. That made **killing weak ideas early** the most valuable marketing skill left. `marketing-prism` v2.0 runs a blunt, first-principles stress test across **4 Kill-Shot Gates** without sanding off bold creative edge or burning your token quota.

> Backtested blind on **Liquid Death, Duolingo, Red Bull Stratos, and Quibi** — see [Real-World Backtest & Calibration](./docs/real-world-backtest.md).

---

## The 4 First-Principles Kill-Shot Gates

Every idea—SaaS, D2C, retail, B2B enterprise, regulated finance, or solo creator—dies in one of only four places:

| Gate | Brutal Question | What It Catches |
| :--- | :--- | :--- |
| **1. Switching Force** | *Why stop doing what they already do today?* | Weak pain, unpaid demand, Quibi-style *"free rivals already win"* |
| **2. Believability** | *Why trust your claim when feeds are full of liars?* | Fake urgency, hype stats, missing proof/licensing |
| **3. Chain Veto** | *Who else in the chain can say "no"?* | End-user vs. gift-buyer, InfoSec/procurement, legal, distributor margin, platform ban rules, rebate flippers, blocked clip sharing |
| **4. Beige Check** | *Could a rival slap their logo on your rewrite?* | Polite, forgettable copy — protects parody/edge (`Pass (Edge)`) |

**3 Tracks (so it stops ruining bold brands):** `Conversion` · `Brand / Asymmetric` · **`Hybrid`** (editorial hook + paid incentive scored separately).
**Cycle-matched testing:** Digital (48h) · Retail/MOQ (pre-MOQ waitlist) · Regulated/B2B (legal pre-clear + 30/90-day gate) · Stunts (stage-gate + safety veto).

---

## 5 Blunt Reasons to Install

1. **Kills AI "yes-man" bias.** Leads with the #1 fatal flaw first—no warm-up, no textbook lectures.
2. **Protects bold ideas from turning beige.** Separates *harmful lies* (`Fail`) from *harmless parody & polarizing edge* (`Pass (Edge)`).
3. **Cheap enough to use every week.** `~1.3K` input tokens in `quick` mode—CI-enforced budgets, zero bloat.
4. **Catches real-world vetoes, not just copy tweaks.** On-demand `vertical-gates.md` covers Regulated Finance/Health, Retail/Live Commerce, and Enterprise B2B.
5. **Works everywhere you already work.** One open `SKILL.md` for Claude Code, Cursor, Gemini CLI, Antigravity, Codex, OpenClaw, Copilot, Windsurf, OpenCode—plus a ZIP and browser copy-paste prompt.

---

## Token Efficiency (Built for Repeat Use)

| Mode | Use When | Files Loaded | Est. Input Tokens | Output Cap |
| :--- | :--- | :--- | :---: | :---: |
| **`quick`** | Fast sanity check / gut-check | `SKILL.md` only | **~1.4K** | ≤ 280 words |
| **`audit`** *(EN)* | Draft copy, landing page, screenshot | `SKILL.md` only | **~1.4K** | Table + rewrites |
| **`audit`** *(localized)* | Regional / non-English tone & jargon | `SKILL.md` + 1 ref | **~2.1K** | Table + rewrites |
| **`explore`** | Stuck in a rut, anomalies, fresh angles | `SKILL.md` + 2 refs | **~2.2K** | 2–3 plays + 1 seed |
| **`full`** *(global)* | Launch, pricing, positioning | `SKILL.md` + 1 ref | **~2.1K** | ≤ 550 words |
| **`full`** *(+vertical)* | Regulated / Retail / Enterprise B2B | `SKILL.md` + 2 refs | **~2.8K** | ≤ 550 words |
| **`deep`** *(opt-in)* | High-stakes one-way door (multi-agent) | All refs + optional subagents | **~4.7K+** | Full memo |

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
Download **[marketing-prism-v2.0.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v2.0.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)) and upload under **Customize → Skills / Plugins**.

### 4. Zero-Install Copy-Paste Prompt (ChatGPT / Claude / Gemini Web)

<details>
<summary><b>Click to expand the 10-second v2.0 Quick Kill-Shot prompt</b></summary>

```text
Act as Marketing Prism v2.0 (quick mode, ≤280 words). Be blunt—name what's broken
first, no textbook jargon. Pick Track: [Conversion] / [Brand-Asymmetric] / [Hybrid].
Label AI buyer takes [Simulated] and missing data [MISSING].

Context:
- Idea / launch / draft: [...]
- Market / channel: [...]
- Real status quo: [what people do today without this]
- Constraints: [budget, time, legal/margin limits]

Run 4 Kill-Shot Gates (PASS / RISK / KILL):
1. Switching Force — why stop doing what they already do?
2. Believability — why trust your claim (receipts, not hype)?
3. Chain Veto — who else says no (user vs buyer, boss/InfoSec, legal, distributor, platform ban, flippers, blocked sharing)?
4. Beige Check — could a rival steal your rewrite? (Pass (Edge) for obvious parody; Fail for fake scarcity/lies.)

Ship Next: #1 Kill-Shot + usable replacement line + Track/Cycle-matched test + 5%-effort luck seed ("Watch:").
```
</details>

---

## Worked Examples & On-Demand Packs
- [Global SaaS Pricing — Before vs. After](./examples/saas-pricing-before-after.md)
- [Stuck in a Rut — `explore` Mode & Serendipity Seed](./examples/explore-serendipity-seed.md)
- [Non-English / Localization Audit Example](./examples/hk-tw-threads-launch-audit.md)
- On-demand packs: `references/vertical-gates.md` (Regulated, Retail/Live Commerce, Enterprise B2B) and `references/apac-and-global-context.md` (loaded *only* when relevant so English default runs stay lean).

## Contributing
Want to contribute a new regional pack, vertical gate, or real-world backtest case? See [CONTRIBUTING.md](./CONTRIBUTING.md).

Licensed under [MIT](./LICENSE) © 2027 ringofai.
