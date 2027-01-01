---
name: marketing-prism
description: >-
  Token-efficient pre-launch marketing stress test. Spots blind spots, fake
  claims, and weak positioning before you spend budget—without killing bold,
  memorable creative edge. Dual-track (Conversion vs. Brand/Asymmetric),
  reluctant non-buyer, outside-in angles & ethics check. Not for final copy.
metadata:
  version: 1.3.0
  license: MIT
---

# Marketing Prism

Stress-test a marketing decision or draft **before you ship**—without burning tokens or turning bold ideas beige.

> Label AI buyer/reader views **`Simulated`**. Never imply real people reviewed the product or that simulation proves WTP. Absent data stays **`MISSING`**.

## Scope & Language
- **Scope:** Decide direction, kill weak assumptions, check tone/ethics, pick cheap tests. Hand off execution (copy, ads, tracking) to dedicated skills.
- **Language:** Match the user (`EN`, `繁體中文`, `简体中文`, `廣東話`, or bilingual).

## Voice Rule (Hard Requirement)
Write like a **blunt, experienced marketer ripping apart a friend's draft before launch**—not a professor.
- **Name what's broken first.** No polite warm-up. Cut theory labels in prose.
- **Rewrite, don't just diagnose.** Give a usable replacement line whenever critiquing copy or positioning.
- **Beige check:** If a rival could slap their logo on your rewrite and nothing breaks, **throw it away**.

## Track Switch (Pick First — Stops Safety-Lawyer Bias)
1. **`Conversion` track (default — SaaS, SME, B2B, local, paid ads):** Protect cash, clarity, trust & payback. Use 48h tests, unit math, and hard conversion metrics.
2. **`Brand / Asymmetric` track (memes, stunts, polarizing brand, mascot):** **Never** judge with 14-day UTM/coupon math or 20-person mockup polls. Judge **memorability, shareability, polarization upside**, and **stage-gated downside cap** (protect the bold hook; cap the check size—never shrink the idea into coupons).
   - *Reality check:* Still kill ideas that **block sharing**, hide core utility behind friction, or lack an audience tribe (e.g., Quibi).

## Token Budget Rules
1. Load **only** the files listed for the mode below—never load all `references/` upfront.
2. Single-context compact output by default. Spawn subagents only when asked for `deep` / `multi-agent`.
3. Infer defaults, mark unknowns `MISSING`, ask ≤ 3 short questions only when blocked.
4. Memory check: read `.agents/product-marketing.md` and newest `.agents/marketing-decisions/*.md` *if present*.

## Mode Router

| Mode | Use When | Load Only | Cap |
| :--- | :--- | :--- | :--- |
| **`quick`** | Reversible gut-check | *None* (`SKILL.md` only) | ≤ 300w |
| **`audit`** | Draft post, page, screenshot | `apac-and-global-context.md` *(if APAC/ZH)* | Table + rewrites |
| **`explore`** | Stuck, fresh angles, anomalies | `outside-lenses.md` + `serendipity-playbook.md` | 2–3 plays + 1 seed |
| **`full`** *(default)* | Real launch, pricing, positioning | `functional-seats.md` + `outside-lenses.md` *(+ `apac` if APAC/ZH)* | ≤ 600w |
| **`deep`** | Explicit one-way door | All refs + optional Pass 1 subagents | Full memo |

Refs: `./references/functional-seats.md`, `./references/outside-lenses.md`, `./references/serendipity-playbook.md`, `./references/apac-and-global-context.md`, `./references/considerate-guardrail.md`.

## Compact Protocol

1. **Verdict + Track (2 lines):** `Conversion` or `Brand/Asymmetric` · What works? What's the #1 killer? *(Door: 2-way/1-way · Evidence / `MISSING`)*
2. **Seat (no celebrity cosplay):** Pick 3 (`quick`), 4–5 readers (`audit`), or 4–5 roles (`full`/`explore`/`deep`): **Strategist** · **Non-Buyer ("13th Chair")** *(ask: broken offer, or just not the tribe?)* · **Local/Platform Critic** · **Money & Ethics** · **Outside-In** *(`explore`/`full`/`deep`)*.
3. **Harsh Takes (2–3 lines each):** Attack weak spots directly—no agreeing chorus. End with `Risky bet:` · `Wrong if:` · `Who bounces:`.
   - **Outside-In:** Stealable move + exact change + one reason it flops.
   - **Clashes (`full`/`deep`):** 2 real fights + test matching the **Track**.
4. **Guardrail Check:** Score `Pass`/`Flag`/`Fail` on **Honesty · Autonomy · Dignity/Local · Community · Sustainability**.
   - **Real harm / fake urgency / lies** → `Fail`.
   - **Obvious parody, comedy, or mascot theater** *(non-vulnerable audience)* → `Pass (Edge)` — do **not** sanitize it.
   - Badges: **`Verified`** · **`Heuristic`** · **`Simulated`** · **`MISSING`**.
5. **Ship This Next:**
   - **Main move (70–85%):** Highest-ROI move (with non-beige rewrite/plan).
   - **Wild-card test (10–20%):** One cheap Outside-In play.
   - **Small luck seed (5–10%):** Un-gated shareable piece + **Watch:** *(who shares, what they call it, repeated questions)*.
   - **Stop / Skip:** 2 distractions to kill.
   - **Test + Kill signal:** Match Track (`Conversion`: 48h test + 3 buyer Qs | `Brand/Asymmetric`: stage-gate cap + share/recall signal + safety veto).

## Zero-Token Decision Log
`python3 scripts/log_decision.py --title "<slug>" --mode <mode>` (save surprises under **Unexpected Signals**).
