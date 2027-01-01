<p align="center">
  <img src="./assets/hero-banner.png" alt="Marketing Prism v3.2 — Most AI cheers on bad ideas. Ours kills them first." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.2.1-11110F" alt="Version 3.2.1"></a>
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

Reply in plain executive English, 5 short parts (<=280 words):
Bottom Line (SHIP / MUTATED / GATED / ABORT) · 4 Checks · What Changed (max 2 rebuilds) · Action Plan (copy + visual hook + Stop/Skip 2 + Test & Kill Signal) · What to Ask Next.

My idea: [paste your launch, pricing, or draft here]
```

*(Want the full 100-check bank and 0-token P&amp;L math calculators in **Claude Projects** or **Custom GPTs**? Download the ZIP below, extract it, and upload `SKILL.md` + `references/100-checks-bank.md` to Project Knowledge / GPT Files.)*

---

## Real Output (100% Unedited Receipts — Not Just Posters)

### 1. Solo Micro-SaaS Roast (`quick` mode — ~1,254 in + ~419 out ≈ **~1.7K total tokens**)
> **Prompt:** *"We built a \$29/mo solo workflow app. Should we add a 48-hour countdown timer and drop our free tier to boost upgrades? Budget: \$300/mo, 5 hrs/week."*

```text
1. Bottom Line
MUTATED · Conversion · 48h clock blocked (MISSING traffic).
Don’t add a timer or kill the free tier—both punish strangers before trust.
Keep one free workflow forever and charge at #2.

2. Gate Walk-Through
- G1 Demand (KILL): Killing free removes the safe exit from spreadsheets.
- G2 Pipe/Veto (GATED): Timer without expiry proof risks ad/law flags;
  $300/mo and 5h/wk starve cold ads.
- G3 Proof (KILL): No 48h proof; "free" into a ticking wall breaks honesty.
- G4 Edge (KILL): Fake scarcity = FAIL; five rivals use clocks.

3. What Changed
Timer + no free tier -> Subtract/Invert: Delete timer; 1 workflow free forever,
$29/mo at #2, 1-click export. -> Re-check: G1 cleared; G2 timer removed
(real deadlines stay GATED); G3 matched words; G4 PASS (Edge).

4. Action Plan
- Winning Move (80%): "No clock, no card. 1 workflow free forever; $29/mo at #2."
  Mobile visual hook: Phone clip—thumb drops a messy list into 1 flow, taps Export, no banner.
- Luck Seed (10%): One teardown exposing fake SaaS timers. Watch: link DMs.
- Next Hook: "If #1 earns #2, pay $29. Otherwise free."
- Stop/Skip (2): Fake timers; cold $300/mo ads.
- Test + Kill Signal: 14 days on current signups (upgrade rate MISSING, Simulated bar). Kill below 2%.

5. What to Ask Next
- Monthly visitors, free users, and upgrade rate?
- Which action proves real adoption?
- Share your export screen and #2 paywall?

Simulated = AI take, not WTP · MISSING = unprovided data · GATED = awaits real artifact.
```
*All worked receipts:* **[Solo SaaS (`quick`)](./examples/saas-pricing-before-after.md)** · **[Risky Cold Brew Kept Bold (`full` — keeps *"Sleep Is For Interns"*)](./examples/risky-creative-kept-bold.md)** · **[B2B Agency CFO & InfoSec (`nightshift` — stays `GATED`)](./examples/b2b-cfo-infosec-audit.md)** · **[Multilingual Launch (`audit`)](./examples/hk-tw-threads-launch-audit.md)**

### 2. Zero-Token Math (Reconciled to the Penny — 0 LLM Tokens)
```bash
python3 scripts/unit_math.py --demo
```
```text
UNIT MATH VERDICT: [KILL] — Stacked discount (55.0% additive) goes cash-negative (-$2.15/order).
(CM2 = CM1 - Ship+3PL - Fees - ReturnDrag · restockable=0%, rev-ship=$5.50)

| Tier | Net Rev | CM1 | Ship+3PL | Fees | Return Drag | CM2 (Ord 1) | BE CPA (Ord 1) | BE ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Full Price | $39.00 | $31.50 | $8.25 | $5.33 | $2.67 | $15.25 | $15.25 | 2.56x |
| Single (30% off) | $27.30 | $19.80 | $8.25 | $3.82 | $1.97 | $5.76 | $5.76 | 4.74x |
| Stacked (55.0% add) | $17.55 | $10.05 | $8.25 | $2.56 | $1.38 | -$2.15 | $0.00 | NEG (never) |

Cash locked pre-proof: $115,000.00 (MOQ $75,000.00 + Ads $40,000.00)
Units to recover ads (single / stacked): 6,945 / NEVER (loss/unit)
Units to recover MOQ + ads (single promo): 19,966
```
```bash
python3 scripts/unit_math.py --demo-saas
```
```text
SAAS MATH VERDICT: [CLEAR] — 29.00/mo plan (87.4% CM after COGS & Stripe)
- Monthly CM / paid customer: $25.36 (COGS $2.50 + Stripe $1.14)
- Free-tier drag: 24.0 free users / paid = $8.40 subsidy per paid signup
- Avg lifetime: 16.7 mo -> Net LTV: $414.25
- Max CAC for 6-mo payback (net of free subsidy): $143.75
```
```bash
python3 scripts/test_size.py --demo
```
```text
TEST SIZING (2.50% -> 3.12%, +25% rel lift, 2 variants, adj_alpha=0.05, 80% power)
- Landing-page views needed: 10,984 / variant (21,968 total LPV, ~618 total conversions)
- Paid clicks needed (@ 85% click->LPV): 25,845 clicks
- Min paid traffic cost @ $1.40 CPC: $36,183.00 (excludes ad-platform learning phase)
- Min duration @ 400 LPV/day: 55d statistical -> 55d practical (meets >=7d day-of-week floor)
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
4. **0-token math + hardened evals.** Ships stdlib-only `unit_math.py`, `test_size.py`, and `evals/run_evals.py` (word-boundary regexes, strict `5/5` headings, `max_words` caps on all 7 unfamous launches, and CI-scored examples).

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
No terminal? Download **[marketing-prism-v3.2.1.zip](https://github.com/ringofai/marketing-prism/archive/refs/tags/v3.2.1.zip)** (or browse [GitHub Releases](https://github.com/ringofai/marketing-prism/releases)). For **Claude Projects / Custom GPTs**, unzip and upload `SKILL.md` plus whichever `references/*.md` files you need (`100-checks-bank.md` recommended).

---

## Token Efficiency (Input + Output Honesty)

CI enforces strict per-file budgets via [scripts/token_budget.py](./scripts/token_budget.py). Below shows **input** context loaded per mode **plus typical measured output tokens**:

| Mode | Best For | Files Loaded | Input Tok | Typical Output Tok | Typical Total |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`quick`** | Fast gut-check before send | `SKILL.md` only | **~1.3K** | ~0.4K *(≤280w)* | **~1.7K** |
| **`audit`** *(EN)* | Draft post, page, screenshot | `SKILL.md` only | **~1.3K** | ~0.5–0.7K | **~1.9K** |
| **`audit`** *(regional)* | Non-English / local norms | `SKILL.md` + 1 ref | **~1.9K** | ~0.6–0.8K | **~2.6K** |
| **`explore`** | Stuck, anomalies, fresh angles | `SKILL.md` + 2 refs | **~2.1K** | ~0.7–0.9K | **~2.9K** |
| **`full`** *(default)* | Real launch, pricing, campaign | `SKILL.md` + 1 ref | **~1.9K** | ~0.8–1.0K *(≤550w)* | **~2.8K** |
| **`full`** *(+vertical)* | Regulated / Retail / B2B | `SKILL.md` + 2 refs | **~2.5K** | ~0.9–1.0K *(≤550w)* | **~3.4K** |
| **`nightshift`** | Silent scan of all **100 checks** | `SKILL.md` + `100-checks-bank.md` | **~3.2K** | ~1.2–1.6K | **~4.6K** |
| **`deep` / `forge`** | One-way door (+ optional critics) | All refs | **~6.4K+** | ~1.5–2.5K | **~8–9K+** |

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
