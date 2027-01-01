# Marketing Prism

**One marketing question enters. Multiple distinct wavelengths come out.**

`marketing-prism` is an open-source, industry-agnostic AI agent skill for thoughtful, cross-cultural, and genuinely creative marketing decisions. It builds on the strengths of multi-perspective advisory boards like `marketing-council`—while fixing the blind spots that make celebrity-roleplay councils feel noisy, US-centric, or detached from real buyers.

> 一個讓你**先看清盲點、再決定怎麼做**的 AI 行銷決策 skill。結合跨領域思維（Interdisciplinary Thinking）、意外發現（Serendipitous Discovery）、不買單客戶視角（The 13th Chair），以及 Global / APAC 華語市場語境。

---

## Why Marketing Prism?

| Traditional Marketing Council | **Marketing Prism** |
| :--- | :--- |
| Roleplays famous marketers (mostly Western direct-response) | Uses **functional seats** across 4 rings (frameworks cited, not impersonated) |
| All marketers debating how to *sell* harder | Always seats **The Reluctant Non-Buyer**, **Cultural/APAC Critic**, **Economics/Capacity**, and **Ethics Guardian** |
| One-pass monologue that anchors later voices | **Two-pass debate** (supports isolated subagents) + mandatory **falsification rule** (*shakiest assumption*, *what changes my mind*, *who gets alienated*) |
| Western low-context defaults | Built-in **Global + APAC / Chinese-language** norms (HK/TW/CN/SG/MY, Threads, LINE, WhatsApp, Xiaohongshu, WeChat, LIHKG/PTT/Dcard) |
| Trapped inside marketing's usual playbook | **Outside-In Seat** (structural transfer with mandatory *Where It Breaks* check) |
| Pure optimization or random brainstorms | **Serendipity Playbook**: anomaly mining, collision hypotheses, and a **70–85% Core / 10–20% Interdisciplinary / 5–10% Serendipity Seed** portfolio split |
| Blurs simulated opinions with facts | Explicit **`Verified`** / **`Heuristic`** / **`Simulated`** badges + **`MISSING`** data rule |
| One-shot advice | **Decision Log** with **`Unexpected Signals / Happy Accidents`** memory loop |

---

## Install

Using the `skills` CLI (supports Claude Code, Codex, Cursor, Gemini CLI, and compatible agents):

```bash
npx skills add ringofai/marketing-prism
```

Or copy this repository into your agent's skills directory (e.g., `.agents/skills/marketing-prism/` or `~/.claude/skills/marketing-prism/`).

---

## Four Modes

1. **`Quick Gut-Check`** — 3 seats (1 Strategy + Non-Buyer + Ethics/Capacity), concise ~350–500 words. Best for small, reversible choices.
2. **`Full Review`** *(default)* — 5–6 seats across all 4 rings, two-pass debate, lateral detour collisions, 5-point considerate guardrail check, portfolio split, and 48-hour validation plan.
3. **`Explore / Stuck`** — Heavy on **Outside-In** structural transfers + **Cultural Critic** + **Serendipity Seeds** when you feel stuck in a rut or stuck optimizing the same funnel.
4. **`Pre-Launch Friction Audit`** — Stress-tests real copy, landing pages, screenshots, or posts through diverse reader lenses (skeptical first-timer, non-technical/older reader, distracted mobile scroller, local-language native, high-context community insider).

---

## Example Prompts

```text
/marketing-prism Full review: We're launching a monthly B2B workflow kit in English and Traditional Chinese (HK/TW). Budget is $500/month and 6 hours/week. Tell me what we're missing.
```

```text
/marketing-prism Explore mode: People keep screenshotting our free checklist and sharing it in LINE groups, but paid conversions are flat. Give me outside-discipline transfers and 2 low-downside serendipity seeds.
```

```text
/marketing-prism Pre-Launch Friction Audit: Review this draft Threads post and landing page intro for Hong Kong and Taiwan readers. Flag jargon, hard-sell tone, or anything that feels translated.
```

```text
/marketing-prism Quick gut-check: Should we add a 48-hour countdown timer to our workshop page?
```

---

## Repository Structure

```text
marketing-prism/
├── SKILL.md                                  # Core protocol (progressive disclosure)
├── references/
│   ├── functional-seats.md                   # 4 rings, seating matrix & reader lenses
│   ├── outside-lenses.md                     # Interdisciplinary structural transfer rules
│   ├── serendipity-playbook.md               # Anomaly mining, collisions & luck seeds
│   ├── apac-and-global-context.md            # Global, APAC & Chinese-language norms
│   └── considerate-guardrail.md              # 5-point guardrail & evidence badges
├── templates/
│   ├── session-output.md                     # Structured output format
│   └── decision-log.md                       # Persistent memory + happy-accident log
├── LICENSE                                   # MIT
└── README.md
```

---

## Honesty Note

Marketing Prism labels every simulated seat and reader reaction as **`Simulated`**. It is built to sharpen thinking, catch jargon and cultural friction, expand your luck surface area, and surface assumptions worth testing—**not** to replace real customer conversations or prove willingness to pay.

---

## License

[MIT](./LICENSE) © 2027 ringofai
