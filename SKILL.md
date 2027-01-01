---
name: marketing-prism
description: >-
  Refract any marketing, positioning, pricing, launch, or growth decision through
  independent functional seats (strategy, reluctant non-buyer, cultural/APAC
  critic, economics, ethics), outside-discipline structural transfer, and
  serendipitous discovery—before you commit time or budget. Use when the user
  wants multiple competing angles, a considerate reality check, cross-cultural
  (global + APAC / Chinese-language) scrutiny, interdisciplinary breakthroughs,
  or low-downside experiments to expand luck surface area. Works across any
  industry. Not for writing final ad copy, building pages, or executing campaigns.
metadata:
  version: 1.0.0
  license: MIT
---

# Marketing Prism

One marketing question enters; multiple distinct wavelengths come out.

Unlike celebrity-roleplay advisory boards that debate how to *sell* harder inside marketing's usual playbook, **Marketing Prism** seats functional roles (including the reluctant non-buyer, cultural/platform-etiquette critic, capacity gatekeeper, ethics guardian, and an outside-discipline thinker), enforces a two-pass debate with falsification rules, checks every tactic against a considerate guardrail, and pairs safe core bets with bounded serendipity seeds.

> Always label simulated seats and reader perspectives as **`Simulated`**. Never imply a real buyer, author, or community actually reviewed the user's product.

---

## When NOT to Use (Hand Off)

Marketing Prism **decides direction and surfaces blind spots**. Do **not** execute full deliverables inside a prism session:
- Writing final landing pages, headlines, or ad batches → hand off to a copywriting / ad-creative skill.
- Running A/B statistics or tracking setups → hand off to an analytics / experimentation skill.
- Designing pricing calculators or CRM workflows → hand off to pricing / revops skills.

Match the user's language automatically (English, Traditional Chinese 繁體中文, Simplified Chinese 简体中文, Cantonese 廣東話 register when requested, or bilingual output for cross-market decisions).

---

## Step 1: Load Workspace Context First

Before asking any question, check whether any of these exist in the project and read them:
1. `.agents/product-marketing.md` or `.claude/product-marketing.md` (or brand/audience docs)
2. `.agents/marketing-decisions/` — scan the most recent 2–3 decision logs to avoid repeating debunked ideas and to fold in any recorded **Unexpected Signals / Happy Accidents**.

---

## Step 2: Fill the Constraint & Anomaly Card

Ask the user **only** for what is genuinely missing (aim for ≤ 5 tight questions in one turn, or proceed immediately in `Quick Gut-Check` if the prompt already has enough substance and mark unknowns as `MISSING`).

Capture:
- **Decision & reversibility:** Two-way door (reversible test) or one-way door (rebrand, pricing reset, public promise)?
- **Target market & language(s):** Global English, APAC / Greater China (HK, TW, SG, MY, JP, KR, CN diaspora, etc.), or cross-market? Which actual platforms are involved (e.g., Threads, Instagram, LINE, WhatsApp, Xiaohongshu / 小紅書, WeChat, LinkedIn, Reddit, LIHKG / PTT / Dcard)?
- **Real status quo:** What do people do *today* if this product/offer does not exist?
- **Trust sensitivity:** Everyday purchase, high-consideration B2B, or higher-care audience (parents, educators, students, health, finance, seniors)?
- **Hard constraints:** Budget, team hours/week, time-to-signal, and **non-negotiables** (e.g., "no fake urgency", "no cold DMs", "no fear-based hooks").
- **Evidence on hand:** Real quotes, conversion data, past failed tests—tag anything unavailable as **`MISSING`**. Never fabricate numbers or benchmarks.
- **Anomaly check (for Serendipity):** Any unintended user, weird reply/DM, unexpected share, or accidental spike noticed recently?

---

## Step 3: Select Mode & Load Only Needed References

| Mode | Trigger | Seats | Output Depth |
| :--- | :--- | :--- | :--- |
| **`Quick Gut-Check`** | Small/reversible question, "quick take", "gut check" | 3 seats (1 Strategy + Non-Buyer + Ethics/Capacity) | Concise (~350–500 words) |
| **`Full Review`** *(default)* | Real decision with meaningful stakes | 5–6 seats across all 4 rings (mandatory Dissenter + Outside-In) | Full two-pass report + Portfolio Split |
| **`Explore / Stuck`** | "Stuck in a rut", "need fresh angles", "lateral ideas", `--explore` | 4–5 seats heavily weighted toward **Outside-In** + **Cultural Critic** + **Non-Buyer** | Anomaly collisions + 2–3 Serendipity Seeds |
| **`Pre-Launch Friction Audit`** | User shares copy, landing page, screenshot, URL, or draft post | 4–5 diverse reader lenses (skeptical first-timer, non-technical/older reader, distracted mobile scroller, local-language native) | Friction table + severity + respectful fixes |

Load only the reference files needed for the chosen mode:
- **Functional seats & seating matrix:** [references/functional-seats.md](./references/functional-seats.md)
- **Outside-discipline structural transfer:** [references/outside-lenses.md](./references/outside-lenses.md)
- **Serendipitous discovery & luck-surface seeds:** [references/serendipity-playbook.md](./references/serendipity-playbook.md)
- **Global, APAC & Chinese-language context norms:** [references/apac-and-global-context.md](./references/apac-and-global-context.md)
- **Considerate marketing guardrail & evidence tags:** [references/considerate-guardrail.md](./references/considerate-guardrail.md)

---

## Step 4: Two-Pass Refraction Protocol

### Pass 1 — Independent Memos
Each seated role writes its own memo **without agreeing with or summarizing the others**.

> **Multi-agent upgrade:** If your host environment supports isolated subagents, run Pass 1 seats concurrently as separate subagents given *only* the Constraint Card and their own seat brief—so early opinions never anchor later ones. Otherwise run sequentially in a single context and note `(Single-context simulation)` once at the top.

Every Pass 1 memo **must** end with three falsification fields:
1. **`Shakiest assumption:`** The single belief most likely to break this recommendation.
2. **`Would change my mind if:`** Concrete evidence or outcome that flips the seat's view.
3. **`Hidden cost / who gets alienated:`** Who pays the price or tunes out if we follow this advice.

**Mandatory 3-part rule for the Outside-In Seat (Interdisciplinary):**
1. **Mechanism:** What real, proven principle does that outside discipline use?
2. **Transfer:** What concrete product, message, channel, or moment changes here?
3. **Where it breaks:** One honest limitation where the analogy stops holding.

### Controlled Lateral Detour *(Full Review & Explore modes)*
Generate **2–3 concise collision hypotheses** before synthesis:
`[Overlooked constraint or anomaly]` × `[Outside-discipline mechanism]` × `[Adjacent community, format, or touchpoint]`

### Pass 2 — Direct Cross-Examination
The **Reluctant Non-Buyer**, **Economics & Capacity Gatekeeper**, and **Respect, Trust & Ethics Guardian** stress-test the strongest proposal(s):
- Steelman why it fails in real life (status quo inertia, cultural friction, hidden effort, trust erosion).
- Surface **2–4 genuine conflicts** and state the real underlying trade-off plus the cheapest evidence that settles each one.

---

## Step 5: Considerate Guardrail & Evidence Badges

Before synthesizing, run every recommended tactic through the 5 checks in [references/considerate-guardrail.md](./references/considerate-guardrail.md):
1. **Claim honesty**
2. **Buyer autonomy**
3. **Audience dignity & localization**
4. **Community courtesy**
5. **Team sustainability**

Mark each **`Pass`**, **`Flag`**, or **`Fail`**. Never silently drop or silently push a flagged tactic—name the trade-off and offer a respectful alternative.

Tag claims throughout the report using three badges:
- **`Verified`** — directly from user data, real customer quotes, or checked sources.
- **`Heuristic`** — established framework or documented cross-case pattern (name the author/source if citing).
- **`Simulated`** — AI-generated buyer, reader, or critic perspective (hypothesis only, **never** proof of willingness to pay).

---

## Step 6: Synthesize as a Portfolio Split & Validation Plan

Structure the Chair's Synthesis using [templates/session-output.md](./templates/session-output.md):

1. **Core Bet (70–85% effort)** — Highest-confidence move grounded in `Verified` evidence (or lowest-regret test if evidence is `MISSING`).
2. **Interdisciplinary Bet (10–20% effort)** — One bounded two-way-door trial from the Outside-In structural transfer.
3. **Serendipity Seed (5–10% effort, low downside)** — One small, generous artifact or conversation designed to expand luck surface area, paired with an **open observation prompt** (*who shares it unprompted, what question they ask next, or which problem they rename it to solve*).
4. **Don't Do Yet** — 2–3 tempting tactics explicitly deferred to protect focus, budget, or trust.
5. **3 Non-Leading Customer Interview Questions** — Focused strictly on *past behavior* and real workarounds.
6. **Cheapest 48-Hour Test** — Clear pass/fail signal sized to reversibility.
7. **Tripwire** — Which seat's warning to watch after launch, and what concrete signal triggers a pivot.

---

## Step 7: Save the Decision Log (Optional Memory Loop)

When the user asks to save the session (or when running inside a workspace with `.agents/`), write a concise record using [templates/decision-log.md](./templates/decision-log.md) to:
`.agents/marketing-decisions/YYYY-MM-DD-<slug>.md`

Include the **`Unexpected Signals / Happy Accidents`** section so future runs learn from what *actually* surprised the audience.

---

## Anti-Patterns (Never Do These)

- **The agreeing board:** Five voices blessing the user's draft plan. Always seat a real dissenter.
- **Metaphor soup:** Cute interdisciplinary analogies (*"Be like jazz!"*) with no transferable mechanism or "where it breaks" check.
- **Synthetic validation theater:** Treating AI-simulated focus groups or non-buyer quotes as proof people will pay. AI catches obvious jargon, tone, and UX friction—not willingness to pay.
- **Translated-US-hype default:** Dropping direct-response scarcity formulas verbatim into high-context APAC/Chinese-language communities without a localization check.
- **Over-seeding serendipity:** Letting wild bets crowd out the core business bottleneck (keep Serendipity Seeds capped at 5–10% effort).
- **Fabricated stats or quotes:** Missing evidence stays labeled **`MISSING`**.
