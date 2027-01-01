<p align="center">
  <img src="./assets/hero-banner.png" alt="Marketing Prism v3.2 — Most AI cheers on bad ideas. Ours kills them first." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.2.0-11110F" alt="Version 3.2.0"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F6B43" alt="MIT License"></a>
  <a href="#token-efficiency-input--output-honesty"><img src="https://img.shields.io/badge/quick_mode-~1.2K_in_%2F_~1.6K_total_tok-C9301A" alt="Token Budget"></a>
</p>

<p align="center">
  <strong>Most AI cheers on bad ideas. Ours kills them first.</strong><br>
  <strong>4 hard checks up front. 100 sleepless-night checks &amp; 0-token P&amp;L math underneath.</strong><br>
  Keep bold edge. Mark real blockers <code>GATED</code>. Walk away from dead launches before you spend.
</p>

---

## Try It Right Now (No Terminal, No GitHub Needed)

Paste this into **ChatGPT, Claude, or Gemini** before your next launch, pricing tweak, or cold email:

```text
Be brutally honest before I spend money or send this. Don't cheerlead, don't soften weak ideas, and never invent stats (label missing numbers [MISSING] and AI reactions [Simulated]).

Check in order:
1. Demand: Why would strangers drop today's free habit/workaround right now?
2. Blockers & Math: Who kills this behind the scenes (margin/discount stacking, MOQ, Legal/InfoSec/AI-data, ad/WhatsApp/payment bans, CFO approval)? Keep real legal/InfoSec checks [GATED] — a draft 1-pager never clears them.
3. Proof: Remove every adjective—what fact remains? Does the ad noun match checkout?
4. Edge: Delete my logo—could 5 rivals post this? Keep obvious parody bold; give 1 concrete mobile visual hook.

Reply in 5 short parts (<=280 words):
Bottom Line (SHIP / MUTATED / GATED / ABORT) · 4 Checks · What Changed (max 2 rebuilds) · Action Plan (copy + visual hook + Stop/Skip 2 + Test & Kill Signal) · What to Ask Next.

My idea: [paste your launch, pricing, or draft here]
```

*(Want the full 100-check bank, 0-token P&L math calculators, and slash-command install? Keep reading.)*

---

## Real Output (Unedited `v3.2.0` Receipts — Not Just Posters)

### 1. Solo Micro-SaaS Roast (`quick` mode — ~1.2K in + ~0.4K out ≈ **~1.6K total tokens**)
> **Prompt:** *"We built a \$29/mo solo workflow app. Should we add a 48-hour countdown timer and drop our free tier to boost upgrades? Budget: \$300/mo, 5 hrs/week."*

```text
1. Bottom Line
MUTATED · Conversion · 48h clock blocked (MISSING traffic).
Don't add a timer or kill the free tier—both punish strangers before trust.
Keep one free workflow forever and charge at #2.

2. Gate Walk-Through
- G1 Demand (KILL): Killing free removes the safe exit from spreadsheets.
- G2 Pipe/Veto (GATED): Timer without expiry proof risks ad/law flags;
  $300/mo and 5h/wk starve cold ads.
- G3 Proof (KILL): No 48h proof; "free" into a ticking wall breaks honesty.
- G4 Edge (KILL): Fake scarcity = FAIL; five rivals use clocks.

3. What Changed
Timer + no free tier -> Delete timer; 1 workflow free forever, $29/mo at #2,
1-click export. -> G1 cleared; G2 timer removed; G3 honest; G4 PASS (Edge).

4. Action Plan
- Winning Move (80%): "No clock, no card. 1 workflow free forever; $29/mo at #2."
  Mobile visual hook: Phone clip—thumb drops a messy list into 1 flow, taps Export, no banner.
- Stop/Skip (2): Fake timers; cold $300/mo ads.
- Test + Kill Signal: 14 days on current signups. Kill below 2% upgrade.
```
*Full worked receipts:* **[Solo SaaS (`quick`)](./examples/saas-pricing-before-after.md)** · **[Risky Cold Brew Kept Bold (`full` — keeps *"Sleep Is For Interns"*)](./examples/risky-creative-kept-bold.md)** · **[B2B Agency CFO & InfoSec (`nightshift` — stays `GATED`)](./examples/b2b-cfo-infosec-audit.md)** · **[Multilingual Launch (`audit`)](./examples/hk-tw-threads-launch-audit.md)**

### 2. Zero-Token Math (No LLM Guessing on Margin or Sample Size)
```bash
python3 scripts/unit_math.py --demo
```
```text
UNIT MATH VERDICT: [KILL] — Stacked discount (55.0% add) goes cash-negative (-$1.86/order).

| Tier | Net Rev | CM1 | Fees+Ret | CM2 (Ord 1) | Margin | BE CPA (Ord 1) | BE CPA (LTV) | BE ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Full Price | $39.00 | $31.50 | $7.71 | $15.53 | 39.8% | $15.53 | $15.53 | 2.51x |
| Single (30% off) | $27.30 | $19.80 | $5.50 | $6.05 | 22.1% | $6.05 | $6.05 | 4.52x |
| Stacked (55.0% add) | $17.55 | $10.05 | $3.66 | -$1.86 | -10.6% | $0.00 | $0.00 | NEG (never) |

Cash locked pre-proof: $115,000.00 (MOQ $75,000.00 + Ads $40,000.00)
Units to recover ads (single / stacked): 6,612 / NEVER (loss/unit)
Units to recover MOQ + ads (single promo): 19,009
```
```bash
python3 scripts/test_size.py --demo
# -> 10,984 visits/variant ($30,755 @ $1.40 CPC, 55 days @ 400/day -> TOO SLOW for 48h test)
```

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

*(Good ideas clear fast at ~1.2K input tokens. The [100 sleepless-night checks](./references/100-checks-bank.md) stay silent underneath until something breaks—or you invoke `nightshift`.)*

---

## What Makes It Worth Installing

1. **Rebuilds, gates, or kills — never just comments.** If an idea fails, softer wording is banned. Real compliance/InfoSec/AI-data blockers stay **`GATED`** *(a draft 1-pager never fakes a `PASS`)*. Unfixable ideas hit **`ABORT`** after 2 rebuilds.
2. **Protects bold taste.** Keeps sharp humor and standout positioning (**`PASS (Edge)`**) while stripping fake scarcity, margin leaks, and generic ad copy—and requires 1 concrete mobile visual hook.
3. **100 real-world checks underneath (`nightshift`).** Scans demand (`#01–25`), margin/MOQ/bans/DPA/SLA (`#26–50`), proof/noun-match (`#51–75`), and creative edge (`#76–100`) **silently**—surfacing only the top 3–5 `#ID` kills.
4. **0-token math + runnable evals.** Ships stdlib-only `unit_math.py`, `test_size.py`, and `evals/run_evals.py` covering 7 **unfamous** everyday launches (zero memorized famous-brand shortcuts).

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

### Claude Code Plugin / Desktop ZIP
```text
/plugin marketplace add ringofai/marketing-prism
/plugin install marketing-prism@ringofai
```
No terminal? Download **[marketing-prism-v3.2.0.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v3.2.0.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)).

---

## Token Efficiency (Input + Output Honesty)

CI enforces strict per-file budgets via [scripts/token_budget.py](./scripts/token_budget.py). Below shows **input** context loaded per mode (plus typical **output** words):

| Mode | Best For | Files Loaded | Input Tokens | Output Cap |
| :--- | :--- | :--- | :---: | :--- |
| **`quick`** | Fast gut-check before hitting send | `SKILL.md` only | **~1.2K** | ≤ 280w *(~0.4K out)* |
| **`audit`** *(EN)* | Draft post, landing page, screenshot | `SKILL.md` only | **~1.2K** | Table + rewrites |
| **`audit`** *(regional)* | Non-English / local norms check | `SKILL.md` + 1 ref | **~1.9K** | Table + rewrites |
| **`explore`** | Stuck, anomalies, fresh angles | `SKILL.md` + 2 refs | **~2.1K** | 2–3 plays + seed |
| **`full`** *(default)* | Real launch, pricing, campaign | `SKILL.md` + 1 ref | **~1.8K** | ≤ 550w *(2 rebuilds)* |
| **`full`** *(+vertical)* | Regulated / Retail / B2B | `SKILL.md` + 2 refs | **~2.5K** | ≤ 550w *(2 rebuilds)* |
| **`nightshift`** | Silent scan of all **100 checks** | `SKILL.md` + `100-checks-bank.md` | **~3.1K** | Top 3–5 `#ID` kills |
| **`deep` / `forge`** | One-way door (+ optional critics) | All refs | **~6.3K+** | Full trace |

## Zero-Token Local Scripts (`scripts/` & `evals/`)
```bash
python3 scripts/unit_math.py --demo             # CM1/CM2 waterfall, discount stacks, MOQ cash lock
python3 scripts/test_size.py --demo             # A/B sample size, min ad spend & days (stops fake 48h tests)
python3 scripts/validate_skill.py               # CI check: links, 1..100 bank, English-only, budgets, scripts
python3 evals/run_evals.py --check              # Verifies 7 unfamous eval cases & zero famous-brand bias
python3 evals/run_evals.py --score-file examples/risky-creative-kept-bold.md --case bold-edge-preserved-not-beige
python3 scripts/render_card.py --demo -o card.html   # Shareable decision card
python3 scripts/log_decision.py --title "my-launch" --mode nightshift
```

---

## Built for Everyday Businesses
| Your Business | Common Mistake It Catches First | Right Test Clock |
| :--- | :--- | :--- |
| **SaaS & Indie Apps** | Fake timers, card-trap cancels, `$2K` ACV dead zone, free rivals | `test_size.py` / 14d signup cohort |
| **E-Commerce & DTC** | Cash-negative voucher stacks, MOQ lock-in, `#ad` & coupon-scraper leaks | `unit_math.py` + pre-MOQ small batch |
| **Agencies & B2B** | Unencrypted CRM sheets, AI-data DPA gaps, broken SLA clocks, missing CFO brief | Legal/InfoSec **`GATED`** + 30/90d |
| **Local Clinics & Services** | Bait pricing, WhatsApp/platform bans, hidden upsells, noun mismatches | Transparent local batch + deposit |
| **Creators & Indie Brands** | Sanding bold humor into beige slop, paywalling before proof | Un-gated sample + share signal |

---

## Contributing & License
Pull requests welcome—especially regional nuance packs, vertical checks, and **unfamous** eval cases. See [CONTRIBUTING.md](./CONTRIBUTING.md).
**MIT License** — use, fork, and ship freely.
