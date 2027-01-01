#!/usr/bin/env python3
"""Scaffold a marketing decision log file locally with zero AI tokens spent."""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "decision"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a Marketing Prism decision log.")
    parser.add_argument("--title", required=True, help="Short decision title or slug")
    parser.add_argument(
        "--mode",
        default="full",
        choices=["quick", "audit", "explore", "full", "deep"],
        help="Marketing Prism mode used",
    )
    parser.add_argument("--markets", default="Global EN", help="Target markets/languages")
    parser.add_argument(
        "--out-dir",
        default=".agents/marketing-decisions",
        help="Output directory for decision logs",
    )
    args = parser.parse_args()

    today = dt.date.today().isoformat()
    slug = slugify(args.title)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{today}-{slug}.md"

    content = f"""---
date: {today}
decision: {args.title}
mode: {args.mode}
markets: {args.markets}
status: testing
---

# {args.title}

## Portfolio Split
- **Core Bet (70-85%):**
- **Outside-In Bet (10-20%):**
- **Serendipity Seed (5-10%):** (Watch for:)

## Shakiest Assumption
-

## Tripwire / Pivot Signal
-

## 48-Hour Test Result
- **What actually happened:**
- **Decision:** Keep / Pivot / Drop

## Unexpected Signals / Happy Accidents
-
"""
    if target.exists():
        print(f"Already exists: {target}")
        return 1
    target.write_text(content, encoding="utf-8")
    print(f"Created decision log: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
