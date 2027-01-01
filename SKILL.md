---
name: marketing-prism
description: >-
  Token-efficient pre-launch marketing stress test. Refract any launch, pricing,
  positioning, or post through functional seats (strategy, reluctant non-buyer,
  cultural/APAC critic, economics, ethics), outside-discipline transfer, and
  serendipity seeds before spending budget. Global + APAC/Chinese-language aware.
  Not for final copy, ads, or analytics.
metadata:
  version: 1.1.0
  license: MIT
---

# Marketing Prism

Stress-test a marketing decision or draft **before you ship**—without burning tokens.

> Label AI buyer/reader views **`Simulated`**. Never imply real people reviewed the product or that simulation proves WTP. Absent data stays **`MISSING`**.

## Scope & Language
- **Scope:** Decide direction, surface blind spots, check tone/ethics, design cheap tests. Hand off execution (copy, ads, tracking, calculators) to dedicated skills.
- **Language:** Match the user (`EN`, `繁體中文`, `简体中文`, `廣東話`, or bilingual).

## Token Budget Rules
1. Load **only** the files listed for the chosen mode—never read all `references/` upfront.
2. Default to **single-context compact output**. Spawn parallel subagents only if the user asks for `deep` / `multi-agent` on a high-stakes one-way door.
3. Do not interrogate; infer defaults, mark unknowns `MISSING`, ask ≤ 3 short questions only when blocked.
4. Memory check: read `.agents/product-marketing.md` and the newest `.agents/marketing-decisions/*.md` *if present*.

## Mode Router

| Mode | Use When | Load Only | Cap |
| :--- | :--- | :--- | :--- |
| **`quick`** | Reversible gut-check | *None* (`SKILL.md` only) | ≤ 350w |
| **`audit`** | Draft post, page, screenshot | `apac-and-global-context.md` *(if APAC/ZH)* | Table + ≤ 3 fixes |
| **`explore`** | Stuck, fresh angles, anomalies | `outside-lenses.md` + `serendipity-playbook.md` | 2–3 collisions + 1 seed |
| **`full`** *(default)* | Real launch, pricing, positioning | `functional-seats.md` + `outside-lenses.md` *(+ `apac` if APAC/ZH)* | ≤ 750w |
| **`deep`** | Explicit one-way door | All refs + optional Pass 1 subagents | Full memo |

Refs: `./references/functional-seats.md`, `./references/outside-lenses.md`, `./references/serendipity-playbook.md`, `./references/apac-and-global-context.md`, `./references/considerate-guardrail.md`.

## Compact Protocol

1. **Snapshot (≤5 lines):** Decision & door (two-way/one-way) · Market/lang/platform · Status quo (what people do today) · Constraints/red lines · Evidence & `MISSING` *(+ odd recent anomaly)*.
2. **Seat (no celebrity roleplay):** 3 seats (`quick`), 4–5 reader lenses (`audit`), or 4–5 roles (`full`/`explore`/`deep`): **Strategy** · **Reluctant Non-Buyer ("13th Chair")** · **Cultural/Platform Critic** · **Economics & Ethics** · **Outside-In** *(required in `explore`/`full`/`deep`)*.
3. **Refract:** 2–4 line take per seat (no agreeing chorus). End each with: `Shakiest assumption:` · `Flip if:` · `Cost/alienates:`.
   - **Outside-In 3-part rule:** `Mechanism` · `Transfer` · `Where it breaks`.
   - **Cross-exam (`full`/`deep`):** 2–3 real conflicts, underlying trade-off, cheapest settling evidence.
4. **Guardrail & Badges:** Score tactics `Pass`/`Flag`/`Fail` on **Honesty · Autonomy · Dignity & Localization · Community Courtesy · Sustainability** (state trade-off + alternative for any `Flag`/`Fail`). Badge claims: **`Verified`** · **`Heuristic`** · **`Simulated`** · **`MISSING`**.
5. **Portfolio Split Output:**
   - **Core Bet (70–85%):** Highest-confidence next step (or lowest-regret test if `MISSING`).
   - **Outside-In Bet (10–20%):** Bounded two-way-door trial (`full`/`explore`/`deep`).
   - **Serendipity Seed (5–10%):** Un-gated generous artifact + **Watch for:** *(unexpected share, new label, repeated question)*.
   - **Don't do yet:** 2 deferred temptations.
   - **48h test + 3 past-behavior interview questions** *(skip in `quick` unless asked)* + **Tripwire**.

## Zero-Token Decision Log
Scaffold without spending LLM tokens:
`python3 scripts/log_decision.py --title "<slug>" --mode <mode>`
and fill key bullets (including **Unexpected Signals / Happy Accidents**).
