# Real-World Backtest & Calibration (Why v1.3.0 Exists)

We blind-tested `marketing-prism` v1.2.0 on **4 real campaigns** (3 breakout winners + 1 \$1.75B flop) *without hindsight*, compared its initial advice against **verified published outcomes**, and fixed every systematic failure mode in **v1.3.0**.

| Campaign | Published Real-World Outcome (`Verified`) | What v1.2.0 Got **Right** | What v1.2.0 Got **Wrong** | **v1.3.0 Fix** |
| :--- | :--- | :--- | :--- | :--- |
| **Liquid Death** (*"Murder Your Thirst"*) | **\$333M** 2024 revenue, **\$1.4B** March 2024 valuation, **133K+** stores, **14M+** followers. Origin spoof ad: **\$1.5K** prod + ~**\$5K** paid → **3M views / 80K followers** *(Retail Dive, UpMarket, Digital Agency Network)* | Spotted bar/sober-cover wedge, heavy-water freight economics, missing spring-origin proof | Tried to sanitize *"Murder Your Thirst"* → *"End Your Thirst"* and kill parody/metal ads (which *were* the growth engine) | **`Brand/Asymmetric` track** + **`Pass (Edge)`** for obvious parody + **Beige Check** + Non-Buyer *"not the tribe?"* filter |
| **Duolingo** (*Unhinged Owl + Guilt Pushes*) | TikTok **~35K → 16M** *(PR Daily, Aug 2025)* / **18.7M** *(Dec 2026)*; Dead Duo: **558K likes / 20K comments**; DE "Cult Mass": **34.83M impressions / 12.63% ER**. **Also:** May 2025 AI-memo backlash forced them to wipe TikTok/IG *(EnrichLabs / PR Daily)* | Warned about opt-outs & trust blowups (real corporate trust breaches *do* force resets!) | Tried to stop brand-account flirting and judge organic TikTok on **14-day UTM paid-trial clicks** | Don't use 14-day UTM stopwatches on brand/meme flywheels; keep hard trust guardrails for **real** corporate/values breaches |
| **Red Bull Stratos** (*39 km Space Jump, 2012*) | **8M+** concurrent YouTube viewers (record at the time), **52M+** YouTube views; reported global Q4 sales lift varies by source (**7%–29%** — cite conservatively) *(YouTube blog, YouGov, Guinness)* | Demanded **60s broadcast delay** + **independent safety veto** (Red Bull used both!) | Told them to shrink the stunt into a **10× cheaper jump** + **20-store coupon scans** | Never shrink asymmetric fame bets into local coupons; cap downside with **stage-gates + safety veto** |
| **Quibi** (*Mobile-Only Paid Video, 2020*) | **\$1.75B** raised, projected **7M** Y1 subs, reached ~**500K**, **shut down in 6 months** returning ~\$350M *(Wikipedia, LA Times, TechCrunch)* | **Nailed it blind:** *"Banning TV, desktop, screenshots, and clip-sharing turns a \$4.99–\$7.99/mo app into a growth graveyard... Spending \$1.75B before proving WTP is cash arson."* Scored `Community: Fail` on blocked sharing | None—proved why we must *keep* the Non-Buyer, `MISSING` WTP, and anti-share-friction kills | Explicitly preserve **blocked sharing / forced friction** and **unvalidated capital lock-in** as automatic kills |

---

## Key Calibration Lesson
**Polarizing creative edge ≠ unvalidated product friction.**
- Keep **weird, funny, shareable hooks** (Liquid Death, Duolingo, Red Bull).
- Kill **unvalidated WTP, blocked word-of-mouth, fake urgency, and un-gated cash burn** (Quibi, scammy SaaS funnels).
