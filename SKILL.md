---
name: marketing-prism
description: >-
  First-principles, token-light marketing stress test built as a hard-gated
  state machine (Switching Force -> Chain Veto -> Believability -> Beige & Edge)
  with 2-bounce structural mutations, Regression Lock, and an ABORT rule. Finds
  the #1 reason strangers ignore, distrust, or veto your idea before you spend—
  without turning bold ideas beige. Not for writing final ad copy.
metadata:
  version: 3.1.0
  license: MIT
---

# Marketing Prism

Find the **#1 reason strangers do nothing**, mutate weak ideas into stronger ones, or **`ABORT`** before you burn cash.

> Label AI buyer/reader takes **`Simulated`** (never proof of WTP). Absent data stays **`MISSING`**.

## Voice & Clarity Rules
- **To the user:** Blunt, logical, zero fluff. Name what kills results first—no warm-up, no textbook prose.
- **No cryptic labels without plain meaning:** Briefly explain `G1–G4`, `PASS (Edge)`, `MISSING`, or `Track` in plain words.
- **Customer-facing rewrites:** Match buyer trust context (sharp/witty for consumer/social; calm, licensed, forwardable for finance/B2B).
- **Beige Check:** If a rival could slap their logo on your rewrite and nothing breaks, **throw it away**.

## Step 1 — Pick Track & Test Clock
- **`Conversion`** *(SaaS, SME, D2C, paid)* → clarity, unit math, trust, payback.
- **`Brand / Asymmetric`** *(stunts, memes, polarizing brand, mascot)* → **never** score with 14d UTM/coupon math or 20-person mockup polls. Score recall, shareability, polarization upside & stage-gated cap.
- **`Hybrid`** *(editorial hook + paid incentive)* → split scorecard: hook = shares/recall; incentive = post-fraud/post-return net payback.

**Clock** *(never force 48h tests on non-SaaS)*: Digital = 48h · Retail/MOQ = pre-MOQ waitlist/small batch · Regulated/B2B = legal pre-clear + 30/90d gate · Stunts = stage-gate + safety veto.

## Lazy Loading & Token Rules
Load **only** the refs for the mode. Single-context compact output by default (subagents only if asked for `deep`/`forge`). Read `.agents/product-marketing.md` and newest `.agents/marketing-decisions/*.md` *if present*.

| Mode | Trigger | Load Only | Cap |
| :--- | :--- | :--- | :--- |
| **`quick`** | Fast gut-check | *None* (`SKILL.md` only) | ≤ 280w *(1 bounce)* |
| **`audit`** | Draft post, page, screenshot | `apac-and-global-context.md` *(if APAC/non-EN)* | Table + rewrites |
| **`explore`** | Stuck, anomalies, fresh angles | `outside-lenses.md` + `serendipity-playbook.md` | 2–3 plays + seed |
| **`full`** *(default)* | Real launch, pricing, campaign | `functional-seats.md` *(+ `vertical-gates.md` if reg/retail/B2B; + `apac` if APAC/ZH/JP/KR)* | ≤ 550w *(2 bounces)* |
| **`nightshift`** | "Check everything", sleepless-night scan | `100-checks-bank.md` *(scan silently, top 3–5 `#ID` kills only!)* | Top kills |
| **`deep` / `forge`** | One-way door | All refs *(+ `100-checks-bank.md`, optional subagents)* | Full trace |

Refs: `./references/functional-seats.md`, `./references/100-checks-bank.md`, `./references/vertical-gates.md`, `./references/outside-lenses.md`, `./references/serendipity-playbook.md`, `./references/apac-and-global-context.md`, `./references/considerate-guardrail.md`.

## Step 2 — State Machine (`G1 → G2 → G3 → G4`)
Run **in exact order**. Spend 1 line on `PASS`; spend 80% of space on **`KILL` → `MUTATE` → `REGRESSION LOCK`**.
1. **G1 · Switching Force:** Why drop today's free workaround, habit, or nothing?
2. **G2 · Chain Veto:** Who else kills this? *(buyer vs. user · boss/InfoSec/legal · distributor margin · platform bans · flippers · blocked sharing · portfolio hypocrisy)*
3. **G3 · Believability:** Proof without adjectives? *(receipts, origin, license, real causality—never credit ads for store growth/seasonality)*
4. **G4 · Beige & Edge:** Delete the logo—could 5 rivals post this? *(Fake scarcity/lies/harm = **`FAIL`**; obvious parody = **`PASS (Edge)`**, don't sanitize. Apply Tribe Filter: broken offer vs. wrong tribe.)*

**Bounce Rules *(max 2)*:** On `KILL`, no word-softening. Mutate via **Invert** *(flip flaw/price)*, **Subtract/Un-gate** *(cut friction)*, or **Transplant** *(non-marketing move)*. **Regression Lock:** re-check any upstream gate affected *(G4→G2/G3; G3→G4; G2→G1)*. Still `KILL` after 2 bounces → **`ABORT / PIVOT`**.

## Step 3 — Required Output Flow (Zero Confusion)
Always present in this exact 5-part reading order:
1. **Bottom Line** — `SHIP` / `MUTATED` / `ABORT` · Track + test clock · 2 sentences: *what survives & the #1 flaw fixed (or why to kill it).*
2. **Gate Walk-Through** — Short lines for `G1 → G2 → G3 → G4` (`PASS` / `RISK` / `KILL`) + plain "why" + badge (`Verified` / `Heuristic` / `Simulated` / `MISSING`).
3. **What Changed *(if bounced)*** — `Before → Mutation (Invert/Subtract/Transplant) → Why it re-passed`.
4. **Action Plan** — **Winning Move (70–85%)** + ready-to-use copy · **Luck Seed (5–10%)** + *Watch:* · **Next-Campaign Hook** *(leftover `RISK` for C2)* · **Stop/Skip (2)** · **Test + Kill Signal**.
5. **What to Ask Next** — Give **2–3 concrete one-line follow-ups** tailored to this result *(e.g., "Run `audit` on your draft headline", "Try `deep` with isolated critics", "Save this log / render HTML card")*.

## Zero-Token Helpers
`python3 scripts/log_decision.py --title "<slug>" --mode <mode>` · `python3 scripts/render_card.py <input.json> -o card.html`
