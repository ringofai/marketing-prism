#!/usr/bin/env python3
"""Runnable evaluation harness for marketing-prism (zero external dependencies).

Hardened grader:
- Extracts only the `## Marketing Prism ...` section when scoring example markdown files
- Uses word-boundary regexes (never matching 'knowledge' for 'edge')
- Enforces strict 5/5 output headings and max_words caps
- Supports --check (CI), --print-prompts, and --score-file FILE --case ID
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
    "liquid death", "red bull", "stratos", "quibi",
    "patagonia", "spotify wrapped", "dove", "duolingo",
}


def load_evals() -> dict:
    return json.loads(EVALS_PATH.read_text(encoding="utf-8"))


def extract_skill_output(raw: str) -> str:
    """If scoring a wrapped example markdown file, isolate only the Marketing Prism output section."""
    m = re.search(r"(?ms)^## Marketing Prism[^\n]*\n(.*)", raw)
    return m.group(1).strip() if m else raw.strip()


def word_hit(term: str, text: str) -> bool:
    if term.startswith("#") or term.startswith("$"):
        return bool(re.search(re.escape(term) + r"(?!\d)", text, re.I))
    return bool(re.search(r"\b" + re.escape(term) + r"\b", text, re.I))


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
        if len(c.get("prompt", "")) < 25:
            errors.append(f"{cid}: prompt too short.")
        if not c.get("assertions"):
            errors.append(f"{cid}: missing assertions list.")
        checks = c.get("checks") or {}
        if not checks:
            errors.append(f"{cid}: missing machine-gradable 'checks' object.")
        if "max_words" not in checks:
            errors.append(f"{cid}: missing 'max_words' cap in checks.")
        blob = (cid + " " + c.get("prompt", "")).lower()
        for brand in BANNED_FAMOUS_BRANDS:
            if brand in blob:
                errors.append(f"{cid}: famous-brand fixture '{brand}' banned; use unfamous everyday launches.")

    print(f"Eval suite v{data.get('version')}: {len(cases)} unfamous cases checked.")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("EVAL CHECK PASSED.")
    return 0


def score_text(raw: str, case: dict) -> tuple[bool, list[str]]:
    text = extract_skill_output(raw)
    checks = case.get("checks", {})
    lines: list[str] = []
    ok = True

    for term in checks.get("must_include_any", []):
        if isinstance(term, list):
            hit = any(word_hit(t, text) for t in term)
            lines.append(f"{'PASS' if hit else 'FAIL'}  word-any {term}")
            ok = ok and hit
        else:
            hit = word_hit(term, text)
            lines.append(f"{'PASS' if hit else 'FAIL'}  word {term!r}")
            ok = ok and hit

    for term in checks.get("must_include_regex", []):
        hit = bool(re.search(term, text, re.I))
        lines.append(f"{'PASS' if hit else 'FAIL'}  regex /{term}/")
        ok = ok and hit

    for term in checks.get("must_not_match", []):
        hit = not bool(re.search(term, text, re.I))
        lines.append(f"{'PASS' if hit else 'FAIL'}  absent /{term}/")
        ok = ok and hit

    wc = len(text.split())
    if "max_words" in checks:
        hit = wc <= checks["max_words"]
        lines.append(f"{'PASS' if hit else 'FAIL'}  words {wc} <= {checks['max_words']}")
        ok = ok and hit

    if checks.get("require_5_part_flow"):
        markers = ["bottom line", "gate walk-through", "what changed", "action plan", "what to ask next"]
        low = text.lower()
        found = sum(1 for m in markers if m in low)
        hit = found == 5
        lines.append(f"{'PASS' if hit else 'FAIL'}  5-part flow headings ({found}/5)")
        ok = ok and hit

    est_out_tok = round(len(text) / 3.8)
    lines.append(f"INFO  skill output only: ~{est_out_tok} tok ({wc} words)")
    return ok, lines


def main() -> int:
    p = argparse.ArgumentParser(description="Hardened runnable evaluation harness for marketing-prism.")
    p.add_argument("--check", action="store_true")
    p.add_argument("--print-prompts", action="store_true")
    p.add_argument("--score-file", type=pathlib.Path)
    p.add_argument("--case", type=str)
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
        raw = args.score_file.read_text(encoding="utf-8")
        ok, report = score_text(raw, cases[args.case])
        print(f"=== Scoring {args.case} on {args.score_file} ===")
        print("\n".join(report))
        print("RESULT:", "PASS" if ok else "FAIL")
        return 0 if ok else 1

    p.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
