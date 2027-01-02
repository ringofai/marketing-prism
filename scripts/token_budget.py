#!/usr/bin/env python3
"""Measure approximate token footprint and mode-by-mode input budgets for marketing-prism.

Zero external dependencies. Uses a conservative heuristic (~3.8 chars/token for English Markdown).
Exit code 1 if any file exceeds its token ceiling.
"""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

BUDGETS: dict[str, int] = {
    "SKILL.md": 1100,
    "references/functional-seats.md": 550,
    "references/100-checks-bank.md": 1650,
    "references/vertical-regulated.md": 250,
    "references/vertical-retail.md": 250,
    "references/vertical-b2b.md": 250,
    "references/outside-lenses.md": 600,
    "references/serendipity-playbook.md": 500,
    "references/apac-and-global-context.md": 750,
    "references/considerate-guardrail.md": 450,
}

MODES: dict[str, list[str]] = {
    "quick": ["SKILL.md"],
    "audit (EN)": ["SKILL.md"],
    "audit (localized)": ["SKILL.md", "references/apac-and-global-context.md"],
    "explore": [
        "SKILL.md",
        "references/outside-lenses.md",
        "references/serendipity-playbook.md",
    ],
    "full (global)": ["SKILL.md", "references/functional-seats.md"],
    "full (+1 vertical)": [
        "SKILL.md",
        "references/functional-seats.md",
        "references/vertical-b2b.md",
    ],
    "full (+vert+loc)": [
        "SKILL.md",
        "references/functional-seats.md",
        "references/vertical-b2b.md",
        "references/apac-and-global-context.md",
    ],
    "nightshift (100q)": [
        "SKILL.md",
        "references/100-checks-bank.md",
    ],
    "deep / forge": [
        "SKILL.md",
        "references/functional-seats.md",
        "references/100-checks-bank.md",
        "references/vertical-regulated.md",
        "references/vertical-retail.md",
        "references/vertical-b2b.md",
        "references/outside-lenses.md",
        "references/serendipity-playbook.md",
        "references/apac-and-global-context.md",
        "references/considerate-guardrail.md",
    ],
}


def est_tokens(path: pathlib.Path) -> int:
    text = path.read_text(encoding="utf-8")
    return max(1, round(len(text) / 3.8))


def main() -> int:
    sizes: dict[str, int] = {}
    failed = False

    print("=== File Token Budget ===")
    for rel, ceiling in BUDGETS.items():
        p = ROOT / rel
        if not p.exists():
            print(f"MISSING  {rel}")
            failed = True
            continue
        tok = est_tokens(p)
        sizes[rel] = tok
        status = "OK  " if tok <= ceiling else "OVER"
        if tok > ceiling:
            failed = True
        print(f"{status}  {rel:42s} ~{tok:4d} / {ceiling:4d} tok")

    print("\n=== Mode Input Footprint (Progressive Disclosure) ===")
    for mode, files in MODES.items():
        total = sum(sizes.get(f, 0) for f in files)
        print(f"  {mode:20s} ~{total:4d} input tok  ({len(files)} file{'s' if len(files) != 1 else ''})")

    if failed:
        print("\nFAIL: One or more files exceeded their token budget.", file=sys.stderr)
        return 1
    print("\nPASS: All files within token budgets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
