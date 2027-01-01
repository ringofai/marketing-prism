#!/usr/bin/env python3
"""Validate marketing-prism repository structure, frontmatter, links, JSON manifests, and budgets."""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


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


def check_assets_and_scripts() -> list[str]:
    errors: list[str] = []
    import xml.etree.ElementTree as ET
    svgs = sorted((ROOT / "assets").glob("*.svg"))
    if not svgs:
        errors.append("Missing SVG visual assets in assets/.")
    for svg in svgs:
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML in {svg.relative_to(ROOT)}: {exc}")
    rc_card = subprocess.call(
        [sys.executable, str(ROOT / "scripts/render_card.py"), "--demo", "-o", "/tmp/mp-demo-card.html"],
        stdout=subprocess.DEVNULL,
    )
    if rc_card != 0:
        errors.append("scripts/render_card.py --demo failed.")
    else:
        pathlib.Path("/tmp/mp-demo-card.html").unlink(missing_ok=True)
    return errors


def main() -> int:
    errors = []
    errors.extend(check_frontmatter())
    link_count, link_errors = check_relative_links()
    errors.extend(link_errors)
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
