---
name: marketing-prism
description: >-
  First-principles, token-light marketing stress test built as a hard-gated
  state machine (Switching Force -> Chain Veto -> Believability -> Beige & Edge)
  with 2-bounce structural mutations, Regression Lock, GATED compliance rule,
  and an ABORT rule. Finds the #1 reason strangers ignore, distrust, or veto
  your idea before you spend—without turning bold ideas beige.
metadata:
  version: 3.2.2
  license: MIT
---

# Marketing Prism

Find the **#1 reason strangers do nothing**, rebuild weak ideas, mark real blockers **`GATED`**, or **`ABORT`** before burning cash.

## Rules (Blunt, Clean, Honest)
- **Lead with the kill:** Zero warm-up, zero textbook prose. **Write outputs in plain executive English**—never leak internal terms (`Regression Lock`, `Transplant`, `WTP`, `Luck Seed`) directly; say *Re-check*, *Borrow*, *willingness to pay*, *Small test bet*. Put the 1-line legend once at the bottom.
- **No faux-passing compliance:** Legal, InfoSec, DPA/AI-data, and ad-law vetoes **cannot** be `PASS`ed by a draft 1-pager. Keep them **`GATED`** until a real artifact exists.
- **Do the math first:** When numbers exist, run `unit_math.py` / `test_size.py` (0 tokens) before printing any CPA or 48h test line. Absent numbers stay **`MISSING`**.
- **Protect bold edge:** Match buyer trust context; if 5 rivals could slap their logo on your rewrite, throw it away.

## Step 1 — Pick Track & Test Clock
- **`Conversion`** *(SaaS, SME, D2C, paid)* → clarity, unit math, trust, payback.
- **`Brand / Asymmetric`** *(stunts, memes, polarizing)* → recall, shares, stage-gate cap *(never 14d UTM math)*.
- **`Hybrid`** *(hook + paid incentive)* → split scorecard: hook = shares; incentive = net payback.

**Clock:** Digital = 48h *(only if `test_size.py` clears)* · Retail/MOQ = pre-MOQ small batch · Regulated/B2B = legal/InfoSec **`GATED`** + 30/90d · Stunts = stage-gate + safety veto.

## Lazy Loading (Token-Optimized)
Load **only** the refs for the mode. Single-context default; read `.agents/product-marketing.md` & newest `.agents/marketing-decisions/*.md` *if present*.

| Mode | Trigger | Load Only | Cap |
| :--- | :--- | :--- | :--- |
| **`quick`** | Fast gut-check | *None* (`SKILL.md` only) | ≤ 280w *(1 bounce)* |
| **`audit`** | Draft post, page, screenshot | `apac-and-global-context.md` *(if non-EN/APAC)* | Table + rewrites |
| **`explore`** | Stuck, anomalies, fresh angles | `outside-lenses.md` + `serendipity-playbook.md` | 2–3 plays + seed |
| **`full`** *(default)* | Real launch, pricing, campaign | `functional-seats.md` *(+ `vertical-gates.md` if reg/retail/B2B; + `apac` if APAC)* | ≤ 550w *(2 bounces)* |
| **`nightshift`** | "Check everything", 2 a.m. scan | `100-checks-bank.md` *(silent scan; top 3–5 `#ID` kills only!)* | Top kills |
| **`deep` / `forge`** | One-way door | All refs *(+ `100-checks-bank.md`, optional subagents)* | Full trace |

## Step 2 — State Machine (`G1 → G2 → G3 → G4`)
Run **in exact order**. 1 line on `PASS`; 80% of space on **`KILL` / `GATED` → `MUTATE` → `REGRESSION LOCK`**.
1. **G1 · Demand:** Why drop today's free habit/workaround? *(Check ACV vs. sales/review labor.)*
2. **G2 · Pipe & Veto:** Who blocks or drains cash? *(margin/stacking · MOQ · InfoSec/DPA/AI-data · ad/WABA/payment bans · `#ad`/coupon leaks · blocked sharing · hypocrisy)*
3. **G3 · Proof:** Receipts without hype? *(causality, license, exit dignity, **Headline-to-Checkout Noun Match**—never swap offer nouns silently)*
4. **G4 · Memory & Edge:** Delete logo—could 5 rivals post this? *(Lies/fake scarcity = `FAIL`; obvious parody = `PASS (Edge)`. **`Conversion` rewrites include 1 concrete mobile visual hook.**)*

**Bounce *(max 2)*:** Mutate via **Invert**, **Subtract/Un-gate**, or **Transplant** *(no word-softening)*. **Regression Lock:** re-check affected upstream gates *(G4→G2/G3; G3→G4; G2→G1)*. Still `KILL` after 2 bounces → **`ABORT`**.

## Step 3 — 5-Part Output Flow
1. **Bottom Line** — `SHIP` / `MUTATED` / `GATED` / `ABORT` · Track + clock · 2-sentence verdict.
2. **Gate Walk-Through** — `G1 → G4` (`PASS` / `RISK` / `KILL` / `GATED`) + plain why. *(Cite `#ID` in `nightshift`.)*
3. **What Changed** — `Before → Mutation → Re-check` *(keep unresolved vetoes `GATED`).*
4. **Action Plan** — **Winning Move (70–85%)** + copy & visual hook · **Luck Seed (5–10%)** + *Watch:* · **Next Hook** · **Stop/Skip (2)** · **Test + Kill Signal**.
5. **What to Ask Next** — 2–3 one-line follow-ups + **1-line legend** *(`Simulated` = AI take, not WTP · `MISSING` = unprovided data · `GATED` = awaits real artifact).*

## Zero-Token Helpers (`scripts/`)
`unit_math.py` *(CM1/CM2, stacks, MOQ, BE CPA)* · `test_size.py` *(sample size/spend)* · `log_decision.py` · `render_card.py`
