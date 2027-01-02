<p align="center">
  <img src="./assets/hero-banner.png" alt="Marketing Prism v3.2 — Most AI cheers on bad ideas. Ours kills them first." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.2.3-11110F" alt="Version 3.2.3"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F6B43" alt="MIT License"></a>
  <a href="#token-efficiency-input--output-honesty"><img src="https://img.shields.io/badge/quick_mode-~1.1K_in_%2F_~1.5K_total_tok-C9301A" alt="Token Budget"></a>
</p>

<p align="center">
  <strong>Most AI cheers on bad marketing ideas. Ours kills them first.</strong><br>
  Stress-test launches, pricing, and pitches with 100 silent checks and 0-token math in ~1.1K tokens.
</p>

```bash
npx skills add ringofai/marketing-prism
```

<p align="center">
  <a href="#install-any-major-agent">All install options (Cursor · Gemini CLI · Antigravity · Codex · ZIP) →</a>
</p>

<p align="center">
  <img src="./assets/demo-terminal.gif" alt="Before/After terminal demo: normal AI chat vs Marketing Prism v3.2.3 catching stacked-discount losses with 0-token unit math." width="100%">
</p>

Ask a normal AI chat *"is this launch good?"* and it polishes the copy on a broken idea. **Marketing Prism** is an open-source AI agent skill that thinks in layers—fast when an idea is strong, ruthless the moment something breaks:

1. **Simple on the surface, deep underneath.** It runs every idea through **4 plain questions in exact order** (*Will they care? Who says no? Do they buy it? Will it stick?*). Underneath sit **100 real-world checks**—covering margin bleed, discount stacking, MOQ lock-ins, legal & InfoSec vetoes, platform bans, fake scarcity, and creative fatigue—loaded silently so good ideas sail through in **~1.1K input tokens** without clutter.
2. **Fixes the structure instead of softening the words.** When a step fails, it rebuilds the offer, pricing, or channel—then **re-checks earlier steps** so fixing trust never kills demand or turns sharp copy boring. Real legal, privacy, or ad-law blockers stay honestly marked **`GATED`** until real proof exists. Two failed rebuilds? It tells you to **walk away (`ABORT`)** and save your budget.
3. **Runs real P&L math at zero token cost.** Built-in local calculators compute contribution margin (`CM1 → CM2`), stacked-discount losses, subscription payback, MOQ cash lock, and realistic A/B test duration—so you never gamble on guessed `% lift` claims or underpowered 48-hour tests.
4. **Protects what makes your brand unforgettable.** Obvious humor and bold angles stay intact, generic "logo-swap" copy gets thrown out, and every conversion rewrite ships with a concrete mobile visual hook. Missing data stays **`MISSING`**. AI reactions stay **`Simulated`**.

---

## Get Started (Install the Skill)

<p align="center">
  <img src="./assets/try-it-now.png" alt="Install once. Run before every launch. Real agent skill, not a copy-paste prompt." width="100%">
</p>

<p align="center">
  <code>npx skills add ringofai/marketing-prism</code> &nbsp;·&nbsp; <a href="#install-any-major-agent">All install options (Cursor · Gemini CLI · Antigravity · Codex · ZIP)</a>
</p>

---

## Real Output

<p align="center">
  <img src="./assets/real-output-receipts.png" alt="What it actually catches — solo SaaS roast and zero-token DTC, SaaS, and A/B test-size math." width="100%">
</p>

<p align="center">
  <strong>Full unedited transcripts:</strong>
  <a href="./examples/saas-pricing-before-after.md">Solo SaaS (<code>quick</code>)</a> ·
  <a href="./examples/risky-creative-kept-bold.md">Risky Cold Brew Kept Bold (<code>full</code>)</a> ·
  <a href="./examples/b2b-cfo-infosec-audit.md">B2B CFO &amp; InfoSec (<code>nightshift</code>)</a> ·
  <a href="./examples/hk-tw-threads-launch-audit.md">Multilingual Launch (<code>audit</code>)</a>
</p>

---

<p align="center">
  <img src="./assets/three-ais-proof.png" alt="Three AIs walk into a launch meeting: The Yes-Man vs The Risk Lawyer vs Marketing Prism" width="100%">
</p>

---

## How It Works (Zero Extra Hurdles on Good Ideas)

<p align="center">
  <img src="./assets/how-it-works.png" alt="Four hard questions. Two chances to rebuild. Ship it or walk away." width="100%">
</p>

<p align="center">
  <img src="./assets/workflow-architecture.png" alt="Thinking loop, 100-check bank, and token-power curve." width="100%">
</p>

*(Good ideas clear fast at ~1.1K input tokens. The [100 sleepless-night checks](./references/100-checks-bank.md) stay silent underneath until something breaks—or you invoke `nightshift`.)*

---

## What It Checks Underneath (100 Real-World Blind Spots)

| Gate | Checks | Examples It Catches Silently |
| :--- | :---: | :--- |
| **G1 · Will they care?** | `#01–25` | `$0` free rivals, fake urgency, buyer vs. user mismatch, cannibalization, DIY illusion |
| **G2 · Who says no?** | `#26–50` | Stacked-discount bleed, MOQ traps, `#ad` & coupon leaks, AI/DPA & Legal vetoes, platform/payment bans, SLA clock bugs |
| **G3 · Do they buy it?** | `#51–75` | Adjective fluff, fake causality, missing licenses, dark-pattern cancels, ad-to-checkout noun mismatches |
| **G4 · Will it stick?** | `#76–100` | Logo-swap headlines, missing mobile visual hooks, creative fatigue, beige rewrites, weak next-campaign hooks |

---

## Install (Any Major Agent)

### CLI (`npx skills` — Claude Code, Cursor, Gemini CLI, Antigravity, Codex)
```bash
# Default
npx skills add ringofai/marketing-prism

# Target a specific agent
npx skills add ringofai/marketing-prism -a cursor
npx skills add ringofai/marketing-prism -a gemini-cli
npx skills add ringofai/marketing-prism -a antigravity
npx skills add ringofai/marketing-prism -a codex
```
Also compatible with **OpenClaw**, **GitHub Copilot**, **Windsurf**, and **OpenCode**.

### Claude Code Plugin / Desktop ZIP / Projects & Custom GPTs
```text
/plugin marketplace add ringofai/marketing-prism
/plugin install marketing-prism@ringofai
```
No terminal? Download **[marketing-prism-v3.2.3.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v3.2.3.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)). For **Claude Projects / Custom GPTs**, unzip and upload `SKILL.md` plus whichever `references/*.md` files you need (`100-checks-bank.md` recommended).

---

## Token Efficiency (Input + Output Honesty)

CI enforces strict per-file budgets via [scripts/token_budget.py](./scripts/token_budget.py). Below shows **input** context loaded per mode **plus typical measured output tokens**:

| Mode | Best For | Files Loaded | Input Tok | Typical Output Tok | Typical Total |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`quick`** | Fast gut-check before send | `SKILL.md` only | **~1.1K** | ~0.4K *(≤250w)* | **~1.5K** |
| **`audit`** *(EN)* | Draft post, page, screenshot | `SKILL.md` only | **~1.1K** | ~0.5–0.7K | **~1.7K** |
| **`audit`** *(regional)* | Non-English / local norms | `SKILL.md` + 1 ref | **~1.8K** | ~0.6–0.8K | **~2.5K** |
| **`explore`** | Stuck, anomalies, fresh angles | `SKILL.md` + 2 refs | **~1.9K** | ~0.7–0.9K | **~2.7K** |
| **`full`** *(default)* | Real launch, pricing, campaign | `SKILL.md` + 1 ref | **~1.6K** | ~0.8–1.0K *(≤550w)* | **~2.5K** |
| **`full`** *(+1 vertical)* | Regulated / Retail / B2B | `SKILL.md` + 2 refs | **~1.8K** | ~0.9–1.0K *(≤550w)* | **~2.7K** |
| **`nightshift`** | Silent scan of all **100 checks** | `SKILL.md` + `100-checks-bank.md` | **~2.7K** | ~1.2–1.6K | **~4.1K** |
| **`deep` / `forge`** | One-way door (+ optional critics) | All refs | **~5.7K+** | ~1.5–2.5K | **~7–8K+** |

## Zero-Token Local Scripts (`scripts/` & `evals/`)
```bash
python3 scripts/unit_math.py --demo             # DTC CM1/CM2 waterfall, discount stacks, MOQ cash lock
python3 scripts/unit_math.py --demo-saas        # SaaS churn, Stripe, free-tier subsidy & 6-mo CAC cap
python3 scripts/test_size.py --demo             # A/B LPV/clicks, spend & >=7d day-of-week check
python3 scripts/validate_skill.py               # CI: links, 1..100 bank, English-only, budgets, scored examples
python3 evals/run_evals.py --check              # Verifies 7 unfamous eval cases & mandatory max_words
python3 scripts/render_card.py --demo -o card.html   # Shareable decision card
python3 scripts/log_decision.py --title "my-launch" --mode nightshift
```

---

## Built for Everyday Businesses
| Your Business | Common Mistake It Catches First | Right Test Clock |
| :--- | :--- | :--- |
| **SaaS & Indie Apps** | Fake timers, card-trap cancels, `$2K` ACV dead zone, free-tier drag | `unit_math.py --demo-saas` + `>=7d` cohort |
| **E-Commerce & DTC** | Cash-negative voucher stacks, non-restockable returns, MOQ lock-in | `unit_math.py --demo` + pre-MOQ small batch |
| **Agencies & B2B** | Unencrypted CRM sheets, AI-data DPA gaps, broken SLA clocks, missing CFO brief | Legal/InfoSec **`GATED`** + 30/90d |
| **Local Clinics & Services** | Bait pricing, WhatsApp/platform bans, hidden upsells, noun mismatches | Transparent local batch + deposit |
| **Creators & Indie Brands** | Sanding bold humor into beige slop, paywalling before proof | Un-gated sample + share signal |

---

## Contributing & License
Pull requests welcome—especially regional nuance packs, vertical checks, and **unfamous** eval cases. See [CONTRIBUTING.md](./CONTRIBUTING.md).
**MIT License** — use, fork, and ship freely.

---

If Marketing Prism saves you from one bad launch or wasted budget, please consider giving the repo a **⭐ Star** so more founders and marketers can find it.
