<p align="center">
  <img src="./assets/hero-banner.png" alt="Marketing Prism v3.0 — Most AI cheers on bad ideas. Ours kills them first." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.1.0-11110F" alt="Version 3.1.0"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F6B43" alt="MIT License"></a>
  <a href="#token-efficiency-built-for-weekly-use"><img src="https://img.shields.io/badge/quick_mode-~1.4K_input_tokens-C9301A" alt="Token Budget"></a>
</p>

<p align="center">
  <strong>Most AI cheers on bad ideas. Ours kills them first.</strong><br>
  <strong>4 hard gates on the surface. 100 sleepless-night checks underneath.</strong> Keep the bold edge. Fix what's broken. Walk away from what's dead — in <strong>~1.4K input tokens</strong>.
</p>

---

<p align="center">
  <img src="./assets/three-ais-proof.png" alt="Three AIs walk into a launch meeting: The Yes-Man vs The Risk Lawyer vs Marketing Prism" width="100%">
</p>

---

## 4 Reasons to Install

1. **Rebuilds or kills — never just comments.** If an idea fails a question, softer wording is **banned**. It forces a real rebuild (*Flip it · Cut the friction · Steal outside marketing*), re-checks earlier steps, or tells you to **walk away (`ABORT`)** after two strikes.
2. **Keeps bold edge while killing expensive waste.** Separates *harmless humor & standout voice* (**`PASS (Edge)`**) from *real risk* (fake scarcity, blocked sharing, unvalidated spend, portfolio hypocrisy).
3. **4 simple gates — 100 real-world checks underneath.** Run **`nightshift`** mode when you can't sleep: AI silently scans [references/100-checks-bank.md](./references/100-checks-bank.md) (margin, vouchers, MOQs, legal lag, InfoSec, bans, flippers, causality, jargon, creative edge…) and wakes you up with **only the top 3–5 lethal risks**.
4. **Honest & light enough to use every week.** Missing data stays **`MISSING`**. AI takes stay **`Simulated`**. Ends every run with a **`Next-Campaign Hook`**—at **~1.4K input tokens** in `quick` mode.

---

## How It Works

<p align="center">
  <img src="./assets/how-it-works.png" alt="Four hard questions. Two chances to rebuild. Ship it or walk away." width="100%">
</p>

<p align="center">
  <img src="./assets/workflow-architecture.png" alt="Not a checklist. A thinking loop — non-linear decision flow, 100-check bank, and token-power curve." width="100%">
</p>

*(Fast & cheap on clean ideas — zero extra hurdles at ~1.4K tokens. Deep thinking, the 100-check bank & critic prompts stay lazy-loaded inside `references/` until something breaks.)*

---

## Built for Everyday Businesses — Not Just Big-Budget Brands

Instead of cherry-picking famous case studies that look nothing like your business, `marketing-prism` adapts the **veto check** and **test clock** to *your* reality:

| Your Business | Common Mistake It Catches First | Right Test Clock |
| :--- | :--- | :--- |
| **SaaS & Apps** | Fake urgency timers, unpaid feature bloat, competing with free workarounds | 48h digital smoke test |
| **Agencies & Consultants** | Generic "10 tips" offers, weak proof, unredacted client-data friction | 48h outreach / volunteer teardown |
| **E-Commerce & Retail** | Signing MOQs early, freight/voucher margin bleed, gift-buyer vs. user mismatch | Pre-MOQ waitlist / small batch |
| **Local Services & Clinics** | Jargon-heavy pages, missing trust receipts, spammy promo blasts | Local trial batch / booking check |
| **Enterprise B2B** | Cold-spam tone, missing champion internal memo, InfoSec & partner conflicts | 30 / 90-day committee gate |
| **Regulated Finance & Health** | Unapproved claims, legal review lag, bonus flippers & zero-LTV churn | Legal pre-clear + hold cohort |
| **Creators & Courses** | Paywalling before trust, sounding like every other AI thread, blocked sharing | Un-gated sample + reply signal |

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
Download **[marketing-prism-v3.1.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v3.1.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)).

### 4. Zero-Install Copy-Paste Prompt (ChatGPT / Claude / Gemini Web)

<details>
<summary><b>Click to expand the 10-second v3.1 State Machine prompt</b></summary>

```text
Act as Marketing Prism v3.1 (≤280w). Be blunt—name what kills results first.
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
| **`full`** *(+vertical)* | Regulated / Retail / B2B | `SKILL.md` + 2 refs | **~2.7K** | ≤ 550w (2 bounces) |
| **`nightshift`** | Scan all **100 checks** silently | `SKILL.md` + `100-checks-bank.md` | **~3.3K** | Top 3–5 `#ID` kills |
| **`deep` / `forge`** | One-way door (+ optional subagents) | All refs | **~6.5K+** | Full trace |

## Zero-Token Local Helpers (`scripts/`)
```bash
python3 scripts/render_card.py --demo -o card.html   # Shareable 1-page HTML Decision Card
python3 scripts/log_decision.py --title "pricing-v2" # Save memory + Unexpected Signals
python3 scripts/token_budget.py                      # Verify mode token ceilings
python3 scripts/validate_skill.py                    # Run full repo CI check locally
```

## Contributing & License
Want to add a vertical gate, regional pack, or industry stress-test example? See [CONTRIBUTING.md](./CONTRIBUTING.md).
Licensed under [MIT](./LICENSE) © 2027 ringofai.
