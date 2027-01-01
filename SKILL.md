---
name: marketing-prism
description: >-
  Token-efficient pre-launch marketing stress test. Refract any launch, pricing,
  positioning, or post through functional seats (strategy, reluctant non-buyer,
  cultural/APAC critic, economics, ethics), outside-discipline transfer, and
  serendipity seeds before spending budget. Global + APAC/Chinese-language aware.
  Not for final copy, ads, or analytics.
metadata:
  version: 1.2.0
  license: MIT
---

# Marketing Prism

Stress-test a marketing decision or draft **before you ship**—without burning tokens.

> Label AI buyer/reader views **`Simulated`**. Never imply real people reviewed the product or that simulation proves WTP. Absent data stays **`MISSING`**.

## Scope & Language
- **Scope:** Decide direction, surface blind spots, check tone/ethics, design cheap tests. Hand off execution (copy, ads, tracking, calculators) to dedicated skills.
- **Language:** Match the user (`EN`, `繁體中文`, `简体中文`, `廣東話`, or bilingual).

## Voice Rule (Hard Requirement)
Write like a **blunt, experienced marketer ripping apart a friend's draft before launch**—not a professor or McKinsey slide deck.
- **Cut theory labels in prose.** Show the real problem and exact fix (*"Nobody reads line 3—delete it,"* not *"This introduces cognitive friction"*).
- **Name what's broken first.** No polite warm-up ("Great direction!"). Lead with the weakest spot costing clicks, trust, or cash.
- **Rewrite, don't just diagnose.** Whenever critiquing copy, pricing, or positioning, give a usable replacement line.
- **Banned tone:** Academic jargon, soft hedging, metaphor essays, textbook bullet lists.

## Token Budget Rules
1. Load **only** the files listed for the chosen mode—never read all `references/` upfront.
2. Default to **single-context compact output**. Spawn parallel subagents only if the user asks for `deep` / `multi-agent` on a high-stakes one-way door.
3. Do not interrogate; infer defaults, mark unknowns `MISSING`, ask ≤ 3 short questions only when blocked.
4. Memory check: read `.agents/product-marketing.md` and the newest `.agents/marketing-decisions/*.md` *if present*.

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

1. **Verdict First (2 lines):** What works? What's the #1 thing killing results right now? *(Door: 2-way/1-way · Evidence / `MISSING`)*
2. **Seat (no celebrity cosplay):** 3 seats (`quick`), 4–5 readers (`audit`), or 4–5 roles (`full`/`explore`/`deep`): **Strategist** · **Non-Buyer ("13th Chair")** · **Local/Platform Critic** · **Money & Ethics** · **Outside-In** *(`explore`/`full`/`deep`)*.
3. **Harsh Takes (2–3 lines each):** Hit the weak spot directly—no agreeing chorus. End with `Risky bet:` · `Wrong if:` · `Who bounces:`.
   - **Outside-In:** Plain stealable move + exact change + one reason it might flop.
   - **Clashes (`full`/`deep`):** 2 real fights + which test settles each.
4. **Guardrail Check:** Score `Pass`/`Flag`/`Fail` on **Honesty · Autonomy · Dignity/Local · Community · Sustainability** (for any `Flag`/`Fail`, give the clean replacement). Badges: **`Verified`** · **`Heuristic`** · **`Simulated`** · **`MISSING`**.
5. **Ship This Next:**
   - **Main move (70–85%):** Highest-ROI fix + ready-to-use line/plan.
   - **Wild-card test (10–20%):** One cheap Outside-In play.
   - **Small luck seed (5–10%):** Un-gated shareable piece + **Watch:** *(who shares, what they call it, repeated questions)*.
   - **Stop / Skip:** 2 distractions to kill.
   - **48h test + 3 real-buyer questions** *(skip in `quick`)* + **Kill signal**.

## Zero-Token Decision Log
`python3 scripts/log_decision.py --title "<slug>" --mode <mode>` (save surprises under **Unexpected Signals**).
