<p align="center">
  <img src="./assets/hero-banner.svg" alt="Marketing Prism v3.0 — Stop polishing dead ideas." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.0.0-blue" alt="Version 3.0.0"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
  <a href="#token-efficiency-built-for-weekly-use"><img src="https://img.shields.io/badge/quick_mode-~1.4K_input_tokens-brightgreen" alt="Token Budget"></a>
</p>

<p align="center">
  <strong>Stop asking AI to polish weak marketing ideas.</strong><br>
  Run any launch, pricing, positioning, or post through a hard-gated state machine that <strong>mutates weak pitches, catches real-world vetoes, protects bold edge — or tells you to <code>ABORT</code></strong> — in <strong>~1.4K input tokens</strong>.
</p>

---

<p align="center">
  <img src="./assets/before-after.svg" alt="Vanilla AI vs Flat Checklist vs Marketing Prism v3.0" width="100%">
</p>

---

## 4 Reasons to Install (Unique Among Marketing Skills)

1. **A real Idea Forge — mutates or kills, not a flat checklist.** Fails an idea at a gate? Cosmetic word-tweaks are **banned**. It forces a structural mutation (*Invert / Subtract / Transplant*), runs a **Regression Lock**, or outputs **`ABORT`** after 2 bounces.
2. **Backtested on 7 global brands — keeps edge, kills \$1.75B waste.** Preserves parody & polarizing swings (*Liquid Death, Red Bull Stratos*) via **`PASS (Edge)`** while killing blocked sharing, fake scarcity, and unvalidated spend (*Quibi*).
3. **Catches invisible vetoes *before* you write copy.** Checks buyer vs. end-user, InfoSec/procurement, compliance lag, distributor margin, platform ban rules, rebate flippers, and **portfolio hypocrisy**—with **cycle-matched test clocks** (48h digital · pre-MOQ retail · 30/90d B2B/regulated · stage-gate stunts).
4. **Zero-BS honesty + CI-enforced low tokens.** Missing data stays **`MISSING`**. AI takes stay **`Simulated`**. Every run ends with a **`Next-Campaign Hook`** so Campaign 1 compounds into Campaign 2—at **~1.4K input tokens** in `quick` mode.

---

## How the Machine Works

<p align="center">
  <img src="./assets/state-machine.svg" alt="Marketing Prism v3.0 State Machine: G1 Switching Force -> G2 Chain Veto -> G3 Believability -> G4 Beige & Edge with 2-Bounce Mutation Loop and Regression Lock" width="100%">
</p>

*(Prosecutor & Mutator briefs live inside `references/functional-seats.md`, so they sharpen execution without bloating your README or context window.)*

---

## Real-World Backtest Scorecard (7 Brands)

Full notes & verified published sources → **[docs/real-world-backtest.md](./docs/real-world-backtest.md)**

| Brand Case | Real Outcome (`Verified`) | What `marketing-prism` v3.0 Catches / Preserves |
| :--- | :--- | :--- |
| **Liquid Death** | \$333M rev (2024) · \$1.4B val | **`PASS (Edge)`** on parody & skull tallboy · catches MOQ/freight/security veto |
| **Red Bull Stratos** | 8M+ concurrent YouTube · 52M+ views | **`PASS (Edge)`** on 39 km jump · demands 60s delay + safety veto + stage-gate |
| **Quibi** *(flop)* | \$1.75B raised → shut down in 6 mo | **Double `KILL`** (`G1` free rivals + `G2` blocked sharing & no TV) |
| **Patagonia** *(2011→2026)* | Myth busted (`+30%` unproved) · 2016 = \$10M/day · Worn Wear ~\$13M FY26 | **`G3` Causality Check** + hypocrisy mutation (words → receipts) |
| **Spotify Wrapped** | 200M users & 500M+ shares (2025) → 635M (2026) | **Compounding mutation loop** (`G1` playlist → `G2` in-app → `G4` *Party*) |
| **Dove Real Beauty** | ~\$2.5B → >\$4B (decade 1) · *Sketches* 114M+ views <1 mo | **Portfolio-Hypocrisy Check** (`G2`) + era-by-era mutation |
| **Duolingo** | TikTok ~35K → 16M–18.7M · May 2025 AI backlash | Separates meme flywheel from real trust breaches |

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

Also compatible with **OpenClaw**, **GitHub Copilot**, **Windsurf**, and **OpenCode** via the open `SKILL.md` format.

### 2. Claude Code Plugin
```text
/plugin marketplace add ringofai/marketing-prism
/plugin install marketing-prism
```

### 3. Download ZIP (Claude Web / Desktop — No Terminal Needed)
Download **[marketing-prism-v3.0.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v3.0.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)).

### 4. Zero-Install Copy-Paste Prompt (ChatGPT / Claude / Gemini Web)

<details>
<summary><b>Click to expand the 10-second v3.0 State Machine prompt</b></summary>

```text
Act as Marketing Prism v3.0 (≤280w). Be blunt—name what kills results first.
No textbook prose. Label AI takes [Simulated] and missing data [MISSING].

Idea / launch: [...]
Track: [Conversion] / [Brand-Asymmetric] / [Hybrid]
Real status quo: [what people do today for $0]
Constraints: [budget, clock, legal/margin limits]

Run gates in exact order (PASS / RISK / KILL):
G1 Switching Force -> G2 Chain Veto (legal/margin/InfoSec/bans/sharing/hypocrisy)
-> G3 Believability (receipts, causality) -> G4 Beige & Edge (Pass (Edge) for parody).

On KILL: NO word-softening. Mutate structurally (Invert / Subtract / Transplant),
run Regression Lock on affected gates, or output ABORT after 2 bounces.

Output: Verdict (SHIP/MUTATED/ABORT) · Winning Move · 5% Luck Seed ("Watch:") ·
Next-Campaign Hook · Stop/Skip (2) · Cycle-Matched Test + Kill Signal.
```
</details>

---

## Token Efficiency (Built for Weekly Use)

| Mode | Use When | Files Loaded | Est. Input Tokens | Output Cap |
| :--- | :--- | :--- | :---: | :---: |
| **`quick`** | Fast gut-check (1 bounce) | `SKILL.md` only | **~1.4K** | ≤ 280w |
| **`audit`** *(EN)* | Draft post, page, screenshot | `SKILL.md` only | **~1.4K** | Table + rewrites |
| **`audit`** *(localized)* | Regional / non-English check | `SKILL.md` + 1 ref | **~2.1K** | Table + rewrites |
| **`explore`** | Stuck, anomalies, fresh angles | `SKILL.md` + 2 refs | **~2.3K** | 2–3 plays + seed |
| **`full`** *(default)* | Real launch, pricing, campaign | `SKILL.md` + 1 ref | **~2.0K** | ≤ 550w (2 bounces) |
| **`full`** *(+vertical)* | Regulated / Retail / B2B | `SKILL.md` + 2 refs | **~2.6K** | ≤ 550w (2 bounces) |
| **`deep` / `forge`** | One-way door (+ optional subagents) | All refs | **~4.6K+** | Full trace |

## Zero-Token Local Helpers (`scripts/`)
```bash
python3 scripts/render_card.py --demo -o card.html   # Shareable 1-page HTML Decision Card
python3 scripts/log_decision.py --title "pricing-v2" # Save memory + Unexpected Signals
python3 scripts/token_budget.py                      # Verify mode token ceilings
python3 scripts/validate_skill.py                    # Run full repo CI check locally
```

## Contributing & License
Want to add a vertical gate, regional pack, or real-world backtest? See [CONTRIBUTING.md](./CONTRIBUTING.md).
Licensed under [MIT](./LICENSE) © 2027 ringofai.
