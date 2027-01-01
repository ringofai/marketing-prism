#!/usr/bin/env python3
"""Zero-token unit-economics & voucher-stacking calculator for marketing-prism.

Computes CM1/CM2 contribution waterfalls, single & stacked discount floors,
return-adjusted break-even CPA/ROAS, LTV-adjusted headroom, and MOQ cash lock.
Uses only Python stdlib (zero dependencies, zero LLM tokens).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


def compute(
    price: float,
    cogs: float,
    shipping: float = 0.0,
    fulfillment: float = 0.0,
    platform_fee_pct: float = 0.0,
    payment_pct: float = 0.029,
    payment_fixed: float = 0.30,
    return_rate: float = 0.0,
    promo_pct: float = 0.0,
    stack_pct: float = 0.0,
    stack_mode: str = "multiplicative",
    creator_pct: float = 0.0,
    moq: int = 0,
    ad_budget: float = 0.0,
    repeat_orders: float = 1.0,
) -> dict:
    def waterfall(net_rev: float) -> dict:
        platform_fee = net_rev * platform_fee_pct
        payment_fee = (net_rev * payment_pct + payment_fixed) if net_rev > 0 else 0.0
        creator_fee = net_rev * creator_pct
        cm1 = net_rev - cogs
        pre_return_cm2 = net_rev - cogs - shipping - fulfillment - platform_fee - payment_fee - creator_fee
        # Conservative return model: lose revenue & outbound shipping/fulfillment on returned orders
        return_drag = return_rate * (net_rev - cogs + shipping + fulfillment)
        cm2 = pre_return_cm2 - return_drag
        be_roas = (net_rev / cm2) if cm2 > 0 else None
        return {
            "net_revenue": round(net_rev, 2),
            "platform_fee": round(platform_fee, 2),
            "payment_fee": round(payment_fee, 2),
            "creator_fee": round(creator_fee, 2),
            "cm1": round(cm1, 2),
            "return_drag": round(return_drag, 2),
            "cm2_first_order": round(cm2, 2),
            "cm2_margin_pct": round((cm2 / net_rev * 100), 1) if net_rev > 0 else 0.0,
            "breakeven_cpa_order1": round(max(cm2, 0.0), 2),
            "breakeven_roas_order1": round(be_roas, 2) if be_roas is not None else None,
            "breakeven_cpa_ltv": round(max(cm2 * repeat_orders, 0.0), 2),
        }

    base = waterfall(price)
    single_rev = price * (1.0 - promo_pct)
    single = waterfall(single_rev)

    if stack_mode == "additive":
        stacked_discount = min(promo_pct + stack_pct, 1.0)
    else:
        stacked_discount = 1.0 - (1.0 - promo_pct) * (1.0 - stack_pct)
    stacked_rev = price * (1.0 - stacked_discount)
    stacked = waterfall(stacked_rev)

    moq_cash = moq * cogs
    total_cash_lock = moq_cash + ad_budget

    def units_to_cover(cost: float, cm2: float) -> int | None:
        if cm2 <= 0:
            return None
        return math.ceil(cost / cm2)

    if stacked["cm2_first_order"] <= 0:
        verdict = "KILL"
        reason = f"Stacked discount ({stacked_discount*100:.1f}% {stack_mode}) goes cash-negative (${stacked['cm2_first_order']:.2f}/order)."
    elif single["cm2_first_order"] <= 0:
        verdict = "KILL"
        reason = f"Primary promo ({promo_pct*100:.1f}% off) loses money on every order (${single['cm2_first_order']:.2f})."
    elif base["cm2_first_order"] <= 0:
        verdict = "KILL"
        reason = "Full-price order loses money before ads."
    elif ad_budget > 0 and single["breakeven_cpa_order1"] < 15 and repeat_orders <= 1.0:
        verdict = "HOLD"
        reason = f"Thin 1st-order CPA ceiling (${single['breakeven_cpa_order1']:.2f}) with no repeat LTV modeled."
    else:
        verdict = "CLEAR"
        reason = "Positive contribution floor across modeled tiers (validate against real CAC)."

    return {
        "verdict": verdict,
        "reason": reason,
        "inputs": {
            "price": price,
            "cogs": cogs,
            "shipping": shipping,
            "fulfillment": fulfillment,
            "platform_fee_pct": platform_fee_pct,
            "payment_pct": payment_pct,
            "payment_fixed": payment_fixed,
            "return_rate": return_rate,
            "promo_pct": promo_pct,
            "stack_pct": stack_pct,
            "stack_mode": stack_mode,
            "creator_pct": creator_pct,
            "moq": moq,
            "ad_budget": ad_budget,
            "repeat_orders": repeat_orders,
        },
        "base": base,
        "single_promo": single,
        "stacked_promo": {**stacked, "effective_discount_pct": round(stacked_discount * 100, 1)},
        "cash_lock": {
            "moq_cash": round(moq_cash, 2),
            "ad_budget": round(ad_budget, 2),
            "total_locked": round(total_cash_lock, 2),
            "units_to_recover_ads_single": units_to_cover(ad_budget, single["cm2_first_order"]) if ad_budget else 0,
            "units_to_recover_total_single": units_to_cover(total_cash_lock, single["cm2_first_order"]) if total_cash_lock else 0,
            "units_to_recover_ads_stacked": units_to_cover(ad_budget, stacked["cm2_first_order"]) if ad_budget else 0,
        },
    }


def fmt_report(res: dict) -> str:
    b = res["base"]
    s = res["single_promo"]
    st = res["stacked_promo"]
    cl = res["cash_lock"]
    inp = res["inputs"]

    def roas(v: float | None) -> str:
        return f"{v:.2f}x" if v is not None else "NEG (never)"

    def units(v: int | None) -> str:
        return f"{v:,}" if v is not None else "NEVER (loss/unit)"

    def money(v: float) -> str:
        return f"-${abs(v):.2f}" if v < 0 else f"${v:.2f}"

    mode_lbl = "add" if inp["stack_mode"] == "additive" else "mult"
    lines = [
        f"UNIT MATH VERDICT: [{res['verdict']}] — {res['reason'].replace('$-', '-$')}",
        "",
        "| Tier | Net Rev | CM1 | Fees+Ret | CM2 (Ord 1) | Margin | BE CPA (Ord 1) | BE CPA (LTV) | BE ROAS |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        f"| Full Price | {money(b['net_revenue'])} | {money(b['cm1'])} | {money(b['platform_fee']+b['payment_fee']+b['creator_fee']+b['return_drag'])} | {money(b['cm2_first_order'])} | {b['cm2_margin_pct']:.1f}% | {money(b['breakeven_cpa_order1'])} | {money(b['breakeven_cpa_ltv'])} | {roas(b['breakeven_roas_order1'])} |",
        f"| Single ({inp['promo_pct']*100:.0f}% off) | {money(s['net_revenue'])} | {money(s['cm1'])} | {money(s['platform_fee']+s['payment_fee']+s['creator_fee']+s['return_drag'])} | {money(s['cm2_first_order'])} | {s['cm2_margin_pct']:.1f}% | {money(s['breakeven_cpa_order1'])} | {money(s['breakeven_cpa_ltv'])} | {roas(s['breakeven_roas_order1'])} |",
        f"| Stacked ({st['effective_discount_pct']:.1f}% {mode_lbl}) | {money(st['net_revenue'])} | {money(st['cm1'])} | {money(st['platform_fee']+st['payment_fee']+st['creator_fee']+st['return_drag'])} | {money(st['cm2_first_order'])} | {st['cm2_margin_pct']:.1f}% | {money(st['breakeven_cpa_order1'])} | {money(st['breakeven_cpa_ltv'])} | {roas(st['breakeven_roas_order1'])} |",
    ]
    if cl["total_locked"] > 0:
        lines.extend([
            "",
            f"Cash locked pre-proof: ${cl['total_locked']:,.2f} (MOQ ${cl['moq_cash']:,.2f} + Ads ${cl['ad_budget']:,.2f})",
            f"Units to recover ads (single / stacked): {units(cl['units_to_recover_ads_single'])} / {units(cl['units_to_recover_ads_stacked'])}",
            f"Units to recover MOQ + ads (single promo): {units(cl['units_to_recover_total_single'])}",
        ])
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description="Zero-token unit-economics & discount-stacking calculator.")
    p.add_argument("--demo", action="store_true", help="Run a sample DTC wellness promo-stack calculation.")
    p.add_argument("--json", action="store_true", help="Output JSON instead of Markdown table.")
    p.add_argument("--price", type=float, default=39.0)
    p.add_argument("--cogs", type=float, default=7.5)
    p.add_argument("--shipping", type=float, default=6.0)
    p.add_argument("--fulfillment", type=float, default=2.25)
    p.add_argument("--platform-fee-pct", type=float, default=0.0)
    p.add_argument("--payment-pct", type=float, default=0.029)
    p.add_argument("--payment-fixed", type=float, default=0.30)
    p.add_argument("--return-rate", type=float, default=0.05)
    p.add_argument("--promo-pct", type=float, default=0.0)
    p.add_argument("--stack-pct", type=float, default=0.0)
    p.add_argument("--stack-mode", choices=("multiplicative", "additive"), default="multiplicative")
    p.add_argument("--creator-pct", type=float, default=0.0)
    p.add_argument("--moq", type=int, default=0)
    p.add_argument("--ad-budget", type=float, default=0.0)
    p.add_argument("--repeat-orders", type=float, default=1.0)
    args = p.parse_args()

    if args.demo:
        res = compute(
            price=39.0, cogs=7.5, shipping=6.0, fulfillment=2.25,
            payment_pct=0.029, payment_fixed=0.30, return_rate=0.06,
            promo_pct=0.30, stack_pct=0.25, stack_mode="additive",
            creator_pct=0.10, moq=10000, ad_budget=40000, repeat_orders=1.0,
        )
    else:
        if args.price <= 0:
            print("ERROR: --price must be > 0", file=sys.stderr)
            return 1
        res = compute(
            price=args.price, cogs=args.cogs, shipping=args.shipping,
            fulfillment=args.fulfillment, platform_fee_pct=args.platform_fee_pct,
            payment_pct=args.payment_pct, payment_fixed=args.payment_fixed,
            return_rate=args.return_rate, promo_pct=args.promo_pct,
            stack_pct=args.stack_pct, stack_mode=args.stack_mode,
            creator_pct=args.creator_pct, moq=args.moq,
            ad_budget=args.ad_budget, repeat_orders=args.repeat_orders,
        )

    print(json.dumps(res, indent=2) if args.json else fmt_report(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
