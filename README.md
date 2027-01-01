<p align="center">
  <img src="./assets/hero-banner.png" alt="Marketing Prism v3.2 — Most AI cheers on bad ideas. Ours kills them first." width="100%">
</p>

<p align="center">
  <a href="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml"><img src="https://github.com/ringofai/marketing-prism/actions/workflows/validate.yml/badge.svg" alt="Validate Skill"></a>
  <a href="https://github.com/ringofai/marketing-prism/releases"><img src="https://img.shields.io/badge/version-3.2.1-11110F" alt="Version 3.2.1"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F6B43" alt="MIT License"></a>
  <a href="#token-efficiency-input--output-honesty"><img src="https://img.shields.io/badge/quick_mode-~1.3K_in_%2F_~1.7K_total_tok-C9301A" alt="Token Budget"></a>
</p>

<p align="center">
  <strong>Most AI cheers on bad ideas. Ours kills them first.</strong><br>
  <strong>4 hard checks up front. 100 sleepless-night checks &amp; 0-token P&amp;L math underneath.</strong><br>
  Keep bold edge. Mark real blockers <code>GATED</code>. Walk away from dead launches before you spend.
</p>

---

## Try It Right Now

<p align="center">
  <img src="./assets/try-it-now.png" alt="Paste once. Get the blunt truth. 3 simple steps inside ChatGPT, Claude, or Gemini." width="100%">
</p>

<details>
<summary><b>Click to copy the plain-English prompt (no terminal, no GitHub needed)</b></summary>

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
</details>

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
