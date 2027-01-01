#!/usr/bin/env python3
"""Runnable evaluation harness for marketing-prism (zero external dependencies).

Modes:
  --check                     Validate evals.json schema, unfamous-case rule, and rubric checks (CI-safe).
  --print-prompts             Print blind baseline-vs-Prism prompts for any model run.
  --score-file FILE --case ID Score a saved model output against deterministic structural & rubric checks.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVALS_PATH = ROOT / "evals" / "evals.json"

BANNED_FAMOUS_BRANDS = {
    "liquid death",
    "red bull",
    "stratos",
    "quibi",
    "patagonia",
    "spotify wrapped",
    "dove",
    "duolingo",
}


def load_evals() -> dict:
    return json.loads(EVALS_PATH.read_text(encoding="utf-8"))


def check_suite() -> int:
    data = load_evals()
    errors: list[str] = []
    cases = data.get("cases", [])
    if len(cases) < 6:
        errors.append(f"Expected >= 6 eval cases, found {len(cases)}.")
    seen_ids: set[str] = set()
    valid_modes = {"quick", "audit", "explore", "full", "nightshift", "deep", "forge"}
    for idx, c in enumerate(cases, 1):
        cid = c.get("id", "")
        if not cid or cid in seen_ids:
            errors.append(f"Case #{idx} missing or duplicate id: {cid!r}")
        seen_ids.add(cid)
        if c.get("mode") not in valid_modes:
            errors.append(f"{cid}: invalid mode {c.get('mode')!r}")
        prompt = c.get("prompt", "")
        if len(prompt) < 25:
            errors.append(f"{cid}: prompt too short.")
        if not c.get("assertions"):
            errors.append(f"{cid}: missing assertions list.")
        if not c.get("checks"):
            errors.append(f"{cid}: missing machine-gradable 'checks' object.")
        blob = (cid + " " + prompt).lower()
        for brand in BANNED_FAMOUS_BRANDS:
            if brand in blob:
                errors.append(f"{cid}: memorized famous-brand fixture '{brand}' banned; use unfamous everyday launches.")

    print(f"Eval suite v{data.get('version')}: {len(cases)} unfamous cases checked.")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("EVAL CHECK PASSED.")
    return 0


def score_text(text: str, case: dict) -> tuple[bool, list[str]]:
    checks = case.get("checks", {})
    lines: list[str] = []
    ok = True
    low = text.lower()

    for term in checks.get("must_include_any", []):
        if isinstance(term, list):
            hit = any(t.lower() in low for t in term)
            lines.append(f"{'PASS' if hit else 'FAIL'}  any-of {term}")
            ok = ok and hit
        else:
            hit = term.lower() in low
            lines.append(f"{'PASS' if hit else 'FAIL'}  includes {term!r}")
            ok = ok and hit

    for term in checks.get("must_include_regex", []):
        hit = bool(re.search(term, text, re.I))
        lines.append(f"{'PASS' if hit else 'FAIL'}  regex /{term}/")
        ok = ok and hit

    for term in checks.get("must_not_match", []):
        hit = not bool(re.search(term, text, re.I))
        lines.append(f"{'PASS' if hit else 'FAIL'}  absent /{term}/")
        ok = ok and hit

    if "max_words" in checks:
        wc = len(text.split())
        hit = wc <= checks["max_words"]
        lines.append(f"{'PASS' if hit else 'FAIL'}  words {wc} <= {checks['max_words']}")
        ok = ok and hit

    if checks.get("require_5_part_flow"):
        markers = ["bottom line", "gate walk-through", "what changed", "action plan", "what to ask next"]
        found = sum(1 for m in markers if m in low)
        hit = found >= 4
        lines.append(f"{'PASS' if hit else 'FAIL'}  5-part flow headings ({found}/5)")
        ok = ok and hit

    est_out_tok = round(len(text) / 3.8)
    lines.append(f"INFO  estimated output tokens: ~{est_out_tok} tok ({len(text.split())} words)")
    return ok, lines


def main() -> int:
    p = argparse.ArgumentParser(description="Runnable evaluation harness for marketing-prism.")
    p.add_argument("--check", action="store_true", help="Validate eval suite integrity & zero famous-brand bias.")
    p.add_argument("--print-prompts", action="store_true", help="Print blind prompts for live model benchmarking.")
    p.add_argument("--score-file", type=pathlib.Path, help="Path to saved model output markdown/text.")
    p.add_argument("--case", type=str, help="Case ID to score against.")
    args = p.parse_args()

    if args.check:
        return check_suite()

    data = load_evals()
    if args.print_prompts:
        for c in data["cases"]:
            print(f"=== {c['id']} ({c['mode']}) ===\n{c['prompt']}\n")
        return 0

    if args.score_file and args.case:
        cases = {c["id"]: c for c in data["cases"]}
        if args.case not in cases:
            print(f"ERROR: unknown case id '{args.case}'.", file=sys.stderr)
            return 1
        text = args.score_file.read_text(encoding="utf-8")
        ok, report = score_text(text, cases[args.case])
        print(f"=== Scoring {args.case} on {args.score_file} ===")
        print("\n".join(report))
        print("RESULT:", "PASS" if ok else "FAIL")
        return 0 if ok else 1

    p.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
