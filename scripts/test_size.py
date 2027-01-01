#!/usr/bin/env python3
"""Zero-token A/B test sample-size & minimum-spend calculator for marketing-prism.

Stops fantasy '48-hour smoke tests' by computing exact per-variant visitors,
conversions, ad spend, and days needed to detect a realistic lift.
Uses only Python stdlib (zero dependencies, zero LLM tokens).
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys


def compute_sample(
    baseline: float,
    mde_rel: float,
    alpha: float = 0.05,
    power: float = 0.80,
    cpc: float | None = None,
    daily_visits: int | None = None,
) -> dict:
    p1 = baseline
    p2 = baseline * (1.0 + mde_rel)
    if not (0.0 < p1 < 1.0 and 0.0 < p2 < 1.0 and p1 != p2):
        raise ValueError("Baseline and lifted conversion rate must stay strictly between 0 and 1.")
    nd = statistics.NormalDist()
    z_alpha = nd.inv_cdf(1.0 - alpha / 2.0)
    z_beta = nd.inv_cdf(power)
    p_bar = (p1 + p2) / 2.0
    num = (z_alpha * math.sqrt(2.0 * p_bar * (1.0 - p_bar)) + z_beta * math.sqrt(p1 * (1.0 - p1) + p2 * (1.0 - p2))) ** 2
    n_per_variant = math.ceil(num / ((p2 - p1) ** 2))
    total_n = n_per_variant * 2
    expected_conv_total = math.ceil(n_per_variant * p1 + n_per_variant * p2)

    out = {
        "baseline_pct": round(p1 * 100, 2),
        "target_pct": round(p2 * 100, 2),
        "mde_rel_pct": round(mde_rel * 100, 1),
        "alpha": alpha,
        "power": power,
        "per_variant": n_per_variant,
        "total_visits": total_n,
        "expected_conversions": expected_conv_total,
    }
    if cpc is not None and cpc > 0:
        out["cpc"] = round(cpc, 2)
        out["min_ad_spend"] = round(total_n * cpc, 2)
    if daily_visits is not None and daily_visits > 0:
        days = math.ceil(total_n / daily_visits)
        out["daily_visits"] = daily_visits
        out["min_days"] = days
        out["smoke_48h_feasible"] = days <= 2
    return out


def fmt_report(r: dict) -> str:
    lines = [
        f"TEST SIZING ({r['baseline_pct']:.2f}% -> {r['target_pct']:.2f}%, +{r['mde_rel_pct']:.0f}% rel lift, {int(r['power']*100)}% power, alpha={r['alpha']})",
        f"- Sample needed: {r['per_variant']:,} / variant  ({r['total_visits']:,} total visits, ~{r['expected_conversions']:,} total conversions)",
    ]
    if "min_ad_spend" in r:
        lines.append(f"- Min paid traffic cost @ ${r['cpc']:.2f} CPC: ${r['min_ad_spend']:,.2f}")
    if "min_days" in r:
        flag = "48h feasible" if r["smoke_48h_feasible"] else "TOO SLOW for 48h test — run qualitative/pre-order signal instead"
        lines.append(f"- Min duration @ {r['daily_visits']:,} visits/day: {r['min_days']} days ({flag})")
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description="Zero-token A/B sample-size & spend calculator.")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--baseline", type=float, default=0.025, help="Baseline conversion rate (decimal, e.g. 0.025).")
    p.add_argument("--mde-rel", type=float, default=0.25, help="Minimum relative lift to detect (e.g. 0.25 for +25%).")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.80)
    p.add_argument("--cpc", type=float, default=None)
    p.add_argument("--daily-visits", type=int, default=None)
    args = p.parse_args()

    try:
        if args.demo:
            res = compute_sample(0.025, 0.25, cpc=1.40, daily_visits=400)
        else:
            res = compute_sample(args.baseline, args.mde_rel, args.alpha, args.power, args.cpc, args.daily_visits)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(res, indent=2) if args.json else fmt_report(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
