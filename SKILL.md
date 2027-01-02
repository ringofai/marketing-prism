---
name: marketing-prism
description: >-
  Token-light marketing stress test (Switching Force -> Chain Veto ->
  Believability -> Beige & Edge) with 2-bounce rebuilds, 100 silent checks,
  GATED compliance, and ABORT rule. Keeps bold ideas bold before you spend.
metadata:
  version: 3.2.3
  license: MIT
---

# Marketing Prism

Find the #1 reason strangers do nothing, rebuild weak ideas, mark real blockers `GATED`, or `ABORT` before burning cash.

## Rules
- Lead with the kill. Zero preamble, zero textbook prose, zero draft re-quoting.
- Plain executive English in outputs: never leak internal terms (`Regression Lock`, `Transplant`, `WTP`, `Luck Seed`); say *Re-check*, *Borrow*, *willingness to pay*, *Small test bet*. Put the 1-line legend once at bottom.
- Cap bloat, not rebuilds: 1 line max on `PASS`; spend 80% of output on `KILL`/`GATED` fixes and copy.
- No faux-passing compliance: Legal, InfoSec, DPA/AI-data, and ad-law vetoes stay `GATED` until a real artifact exists.
- Math first: when numbers exist, run `unit_math.py` / `test_size.py` (0 tokens) before printing CPA or 48h test lines. Missing data stays `MISSING`.
- Protect bold edge: if 5 rivals could slap their logo on your rewrite, throw it away.

## Step 1: Track & Clock
- Conversion (SaaS, SME, D2C, paid): clarity, unit math, trust, payback.
- Brand / Asymmetric (stunts, memes, polarizing): recall, shares, stage-gate cap (no 14d UTM math).
- Hybrid (hook + paid incentive): split scorecard (hook = shares; incentive = net payback).

Clock: Digital = 48h (only if `test_size.py` clears) | Retail/MOQ = pre-MOQ small batch | Regulated/B2B = legal/InfoSec `GATED` + 30/90d | Stunts = stage-gate + safety veto.

## Lazy Loading
Load only the refs needed for the mode. Read `.agents/product-marketing.md` and newest `.agents/marketing-decisions/*.md` if present.

| Mode | Trigger | Load Only | Output Target |
| :--- | :--- | :--- | :--- |
| quick | Fast gut-check | None (`SKILL.md` only) | <= 250w, 1 bounce |
| audit | Draft post, page, screenshot | `apac-and-global-context.md` (if non-EN/APAC) | Table + rewrites |
| explore | Stuck, fresh angles | `outside-lenses.md` + `serendipity-playbook.md` | 2-3 plays + seed |
| full (default) | Launch, pricing, campaign | `functional-seats.md` + only matching `vertical-{regulated,retail,b2b}.md` (+ `apac` if APAC) | <= 550w, 2 bounces |
| nightshift | "Check everything", deep scan | `100-checks-bank.md` (silent scan; top 3-5 `#ID` kills only) | Top kills |
| deep / forge | One-way door | All refs (+ optional subagents) | Full trace |

## Step 2: State Machine (`G1 -> G2 -> G3 -> G4`)
Run in exact order:
1. G1 Demand: Why drop today's free habit/workaround? Check ACV vs. sales/review labor.
2. G2 Pipe & Veto: Who blocks or drains cash? Margin/stacking, MOQ, InfoSec/DPA/AI-data, ad/WABA/payment bans, `#ad`/coupon leaks, blocked sharing, hypocrisy.
3. G3 Proof: Receipts without hype? Causality, license, exit dignity, headline-to-checkout noun match (no silent offer swap).
4. G4 Memory & Edge: Delete logo—could 5 rivals post this? Lies/fake scarcity = `FAIL`; obvious parody = `PASS (Edge)`. Conversion rewrites include 1 concrete mobile visual hook.

Bounce (max 2): Mutate structurally via Invert, Subtract/Un-gate, or Borrow (no word-softening). Re-check affected upstream gates (G4->G2/G3; G3->G4; G2->G1). Still `KILL` after 2 bounces -> `ABORT`.

## Step 3: 5-Part Output Flow
1. Bottom Line: `SHIP` / `MUTATED` / `GATED` / `ABORT` | Track + clock | 2-sentence verdict.
2. Gate Walk-Through: G1->G4 (`PASS` / `RISK` / `KILL` / `GATED`) + plain why (cite `#ID` in `nightshift`).
3. What Changed: Before -> Mutation -> Re-check (keep unresolved vetoes `GATED`).
4. Action Plan: Winning Move (70-85%) + copy & visual hook | Small test bet (5-10%) + Watch: | Next Hook | Stop/Skip (2) | Test + Kill Signal.
5. What to Ask Next: 2-3 one-line follow-ups + 1-line legend (`Simulated` = AI take, not willingness to pay; `MISSING` = unprovided data; `GATED` = awaits real artifact).

## Zero-Token Helpers (`scripts/`)
`unit_math.py` (CM1/CM2, stacks, MOQ, BE CPA) | `test_size.py` (sample size/spend) | `log_decision.py` | `render_card.py`
