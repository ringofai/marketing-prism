#!/usr/bin/env python3
"""Validate marketing-prism structure, frontmatter, links, JSON manifests, scripts, English-only rule, and budgets."""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NON_LATIN = re.compile(
    r"[\u3000-\u303f\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uff00-\uffef\u0400-\u04ff\u0600-\u06ff\u0e00-\u0e7f]"
)


def check_frontmatter() -> list[str]:
    errors: list[str] = []
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m:
        return ["SKILL.md is missing valid YAML frontmatter."]
    fm = m.group(1)
    if not re.search(r"^name:\s*marketing-prism\s*$", fm, re.M):
        errors.append("SKILL.md frontmatter must declare `name: marketing-prism`.")
    if not re.search(r"^description:\s*", fm, re.M):
        errors.append("SKILL.md frontmatter is missing `description`.")
    if not re.search(r"version:\s*\d+\.\d+\.\d+", fm):
        errors.append("SKILL.md metadata.version missing or not semver.")
    return errors


def check_relative_links() -> tuple[int, list[str]]:
    errors: list[str] = []
    checked = 0
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((\./[^)#]+)\)", text):
            checked += 1
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")
    return checked, errors


def check_english_only() -> list[str]:
    errors: list[str] = []
    skip_suffixes = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".zip"}
    for p in sorted(ROOT.rglob("*")):
        if ".git" in p.parts or not p.is_file() or p.suffix.lower() in skip_suffixes:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in enumerate(text.splitlines(), 1):
            if NON_LATIN.search(line):
                errors.append(f"Non-English script in {p.relative_to(ROOT)}:{lineno}")
                break
    return errors


def check_100_checks_bank() -> list[str]:
    p = ROOT / "references" / "100-checks-bank.md"
    if not p.exists():
        return ["Missing references/100-checks-bank.md"]
    nums = [int(m.group(1)) for m in re.finditer(r"(?m)^(\d{2,3})\.\s", p.read_text(encoding="utf-8"))]
    missing = sorted(set(range(1, 101)) - set(nums))
    dups = sorted({n for n in nums if nums.count(n) > 1})
    errors: list[str] = []
    if len(nums) != 100 or missing or dups:
        errors.append(f"100-checks-bank.md numbering invalid: count={len(nums)} missing={missing} dups={dups}")
    return errors


def check_json_files() -> list[str]:
    errors: list[str] = []
    required_json = [
        ".claude-plugin/plugin.json",
        ".codex-plugin/plugin.json",
        "evals/evals.json",
    ]
    for rel in required_json:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing required manifest: {rel}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
            continue
        if rel.endswith("plugin.json") and not data.get("name"):
            errors.append(f"{rel} missing required 'name' field.")
    return errors


import tempfile


def check_assets_and_scripts() -> list[str]:
    errors: list[str] = []
    pngs = sorted((ROOT / "assets").glob("*.png"))
    if not pngs:
        errors.append("Missing PNG visual assets in assets/.")
    for png in pngs:
        data = png.read_bytes()
        if len(data) < 1024 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
            errors.append(f"Invalid PNG asset in {png.relative_to(ROOT)}.")

    with tempfile.TemporaryDirectory() as tmpdir:
        demo_card = str(pathlib.Path(tmpdir) / "card.html")
        smoke_cmds = [
            ([sys.executable, str(ROOT / "scripts/render_card.py"), "--demo", "-o", demo_card], "render_card.py --demo"),
            ([sys.executable, str(ROOT / "scripts/unit_math.py"), "--demo"], "unit_math.py --demo"),
            ([sys.executable, str(ROOT / "scripts/unit_math.py"), "--demo-saas"], "unit_math.py --demo-saas"),
            ([sys.executable, str(ROOT / "scripts/test_size.py"), "--demo"], "test_size.py --demo"),
            ([sys.executable, str(ROOT / "evals/run_evals.py"), "--check"], "evals/run_evals.py --check"),
            ([sys.executable, str(ROOT / "evals/run_evals.py"), "--score-file", str(ROOT / "examples/risky-creative-kept-bold.md"), "--case", "bold-edge-preserved-not-beige"], "score risky-creative-kept-bold.md"),
            ([sys.executable, str(ROOT / "evals/run_evals.py"), "--score-file", str(ROOT / "examples/b2b-cfo-infosec-audit.md"), "--case", "b2b-agency-ai-audit-sla-clock"], "score b2b-cfo-infosec-audit.md"),
        ]
        for cmd, label in smoke_cmds:
            if subprocess.call(cmd, stdout=subprocess.DEVNULL) != 0:
                errors.append(f"{label} failed.")
    return errors


def main() -> int:
    errors = []
    errors.extend(check_frontmatter())
    link_count, link_errors = check_relative_links()
    errors.extend(link_errors)
    errors.extend(check_english_only())
    errors.extend(check_100_checks_bank())
    errors.extend(check_json_files())
    errors.extend(check_assets_and_scripts())

    rc = subprocess.call([sys.executable, str(ROOT / "scripts/token_budget.py")])
    if rc != 0:
        errors.append("Token budget check failed.")

    print(f"\nChecked {link_count} relative Markdown links.")
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
