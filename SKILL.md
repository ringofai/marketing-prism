---
name: marketing-prism
description: >-
  First-principles, token-light pre-launch marketing stress test. Finds the #1
  fatal reason strangers ignore, distrust, or veto your idea before you build or
  spend—without sanding off bold creative edge. Checks Switching Force,
  Believability, Chain Veto, and Beige Check across Conversion, Brand/Asymmetric,
  and Hybrid tracks. Works across any industry and major AI agent. Not for final copy.
metadata:
  version: 2.0.0
  license: MIT
---

# Marketing Prism

Find the **#1 reason strangers will do nothing**—before you write, build, or spend a dollar.

> Label AI buyer/reader takes **`Simulated`** (never proof of willingness to pay). Absent data stays **`MISSING`**.

## Voice Rule (Hard Requirement)
- **To the user (marketer/founder):** Be blunt, practical, zero fluff. Name the fatal flaw first—no polite warm-up, no textbook labels.
- **Rewritten customer-facing copy:** Match the *buyer's* trust context (sharp/witty for social & consumer; calm, licensed, forwardable for regulated finance & enterprise B2B).
- **Beige check:** If a rival could slap their logo on your rewrite and nothing breaks, **throw it away**.

## Step 1 — Pick Track & Real Cycle (Before Critiquing)
- **`Conversion`** *(SaaS, SME, D2C, paid ads)* → judge clarity, unit math, trust, net payback.
- **`Brand / Asymmetric`** *(stunts, memes, polarizing brand, mascot)* → **never** judge with 14-day UTM/coupon math or 20-person mockup polls. Judge memorability, shareability, polarization upside & stage-gated downside cap.
- **`Hybrid`** *(editorial/meme hook + paid incentive/offer)* → split the scorecard: hook = shares/recall; incentive = net post-fraud/post-return payback.

Match the test clock to reality (**never force a 48h SaaS test on non-SaaS**):
- *Digital / low-stakes:* 48h test · *Retail / MOQ:* pre-MOQ waitlist / small batch · *Regulated / B2B:* legal pre-clear + forwardable memo + 30/90-day gate · *Brand stunt:* stage-gate cap + safety veto.

## Token Budget & Lazy Loading
Load **only** the refs triggered below—never load all `references/` upfront. Single-context compact output by default (subagents only if asked for `deep`). Check `.agents/product-marketing.md` and newest `.agents/marketing-decisions/*.md` *if present*.

| Mode | Trigger | Load Only | Cap |
| :--- | :--- | :--- | :--- |
| **`quick`** | Fast gut-check | *None* (`SKILL.md` only) | ≤ 280w |
| **`audit`** | Draft post, page, screenshot | `apac-and-global-context.md` *(if APAC/non-EN)* | Table + rewrites |
| **`explore`** | Stuck, anomalies, fresh angles | `outside-lenses.md` + `serendipity-playbook.md` | 2–3 plays + 1 seed |
| **`full`** *(default)* | Real launch, pricing, campaign | `functional-seats.md` *(+ `vertical-gates.md` if regulated/retail/B2B; + `apac-and-global-context.md` if APAC/ZH/JP/KR)* | ≤ 550w |
| **`deep`** | Explicit one-way door | Above + `outside-lenses.md` + `considerate-guardrail.md` + optional subagents | Full memo |

Refs: `./references/functional-seats.md`, `./references/vertical-gates.md`, `./references/outside-lenses.md`, `./references/serendipity-playbook.md`, `./references/apac-and-global-context.md`, `./references/considerate-guardrail.md`.

## Step 2 — Run the 4 First-Principles Kill-Shot Gates
Score each **`PASS` / `RISK` / `KILL`**. Find the **#1 weak link first**—everything else is decoration until it's fixed.

1. **Switching Force:** Why drop what they already do today (free tools, group chats, habit, nothing)? *If the pain is weak or unpaid (`MISSING` WTP), flag it.*
2. **Believability:** Why trust *your* claim when feeds are full of hype? Need receipts, real origin, or licensing—never fake stats/scarcity.
3. **Chain Veto *(Multi-Party "Who Says No")*:** Beyond the buyer, who can kill this? Check **end-user vs. gift-buyer · boss/InfoSec/procurement · regulator/legal · distributor/channel margin · platform ban rules · incentive abusers/flippers · blocked clip/link sharing**.
   - *Tribe filter:* Ask if a skeptical non-buyer reveals a broken offer—or is simply **not the target tribe** (polarization can win!).
4. **Beige Check (Memory & Edge):** Three seconds after scrolling past, will anyone remember or share this?
   - **Real harm / fake urgency / lies** → **`Fail`**.
   - **Obvious parody, comedy, or mascot theater** *(non-vulnerable audience)* → **`Pass (Edge)`** — do **not** sanitize it.

End each key critique with: `Wrong if:` · `Who bounces:` · Badges: **`Verified`** / **`Heuristic`** / **`Simulated`** / **`MISSING`**.

## Step 3 — Ship This Next (≤ 5 Tight Lines)
- **#1 Kill-Shot to Fix First** *(+ usable replacement line/move)*
- **Main Move (70–85%):** Highest-ROI step on the chosen **Track**
- **Outside-In / Wild-Card (10–20%):** One stealable non-marketing move + flop risk *(`full`/`explore`/`deep`)*
- **Luck Seed (5–10%):** Tiny un-gated shareable artifact + **Watch:** *(who shares, new label, repeated Qs)*
- **Stop / Skip:** 2 distractions to kill · **Cycle-Matched Test + Kill Signal**

## Zero-Token Decision Log
`python3 scripts/log_decision.py --title "<slug>" --mode <mode>` (record surprises under **Unexpected Signals**).
