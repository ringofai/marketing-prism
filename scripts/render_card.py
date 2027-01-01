#!/usr/bin/env python3
"""Render a concise, shareable 1-page HTML Decision Card from a JSON file (0 AI tokens).

Usage:
    python3 scripts/render_card.py decision.json -o card.html
    python3 scripts/render_card.py --demo -o demo-card.html
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib

DEMO_DATA = {
    "title": "Paid $19/mo AI Newsletter for SME Founders",
    "track": "Conversion",
    "status": "MUTATED",
    "verdict": "Generic 'AI tips' dies immediately against free threads. Mutated into anonymized real ad/page teardowns—3 un-gated issues before any paywall.",
    "gates": [
        {"gate": "G1 · Switching Force", "result": "KILL → PASS", "note": "Free feeds teach theory; nobody fixes my broken ad every Tuesday."},
        {"gate": "G2 · Chain Veto", "result": "RISK → PASS", "note": "Founders fear leaking metrics → anonymized numbers + redacted screenshots."},
        {"gate": "G3 · Believability", "result": "KILL → PASS", "note": "Zero proof → ship 3 un-gated live teardowns first (MISSING lifts flagged)."},
        {"gate": "G4 · Beige & Edge", "result": "PASS", "note": "\"Watch a real $400 ad bleed stop\" — impossible for tutorial spam to copy."},
    ],
    "winning_move": "Ship 3 free Tuesday teardowns of real submitted drafts before building a paywall.",
    "luck_seed": "Reply to 3 live 'review my page' posts with raw 5-line fixes. Watch: who asks to submit theirs next.",
    "next_hook": "Track which industry submits fastest—spin that into a dedicated teardown series.",
    "kill_signal": "<10 real draft submissions after 3 free issues → ABORT paywall.",
}

BADGE_CLASS = {
    "PASS": "pass",
    "PASS (Edge)": "edge",
    "RISK": "risk",
    "KILL": "kill",
    "FAIL": "kill",
    "SHIP": "pass",
    "MUTATED": "edge",
    "ABORT": "kill",
}


def badge_cls(text: str) -> str:
    upper = text.upper()
    if "ABORT" in upper or upper.startswith("KILL") or "FAIL" in upper:
        return "kill"
    if "MUTATED" in upper or "EDGE" in upper or "→ PASS" in upper:
        return "edge"
    if "RISK" in upper:
        return "risk"
    return "pass"


def render_html(data: dict) -> str:
    esc = html.escape
    title = esc(str(data.get("title", "Marketing Prism Decision")))
    track = esc(str(data.get("track", "Conversion")))
    status = esc(str(data.get("status", "MUTATED")))
    verdict = esc(str(data.get("verdict", "")))
    winning_move = esc(str(data.get("winning_move", "")))
    luck_seed = esc(str(data.get("luck_seed", "")))
    next_hook = esc(str(data.get("next_hook", "")))
    kill_signal = esc(str(data.get("kill_signal", "")))

    gate_rows = []
    for g in data.get("gates", []):
        name = esc(str(g.get("gate", "")))
        res = esc(str(g.get("result", "")))
        note = esc(str(g.get("note", "")))
        cls = badge_cls(res)
        gate_rows.append(
            f'<div class="gate">'
            f'<div class="gate-top"><span class="gate-name">{name}</span>'
            f'<span class="badge {cls}">{res}</span></div>'
            f'<p class="gate-note">{note}</p></div>'
        )
    gates_html = "\n".join(gate_rows)
    s_cls = badge_cls(status)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Marketing Prism Card</title>
<style>
  :root {{ color-scheme: dark; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;
    background: #090b10; color: #e8ecf4; padding: 32px 16px;
    display: flex; justify-content: center;
  }}
  .card {{
    width: 100%; max-width: 720px; background: #10141d;
    border: 1px solid #242c3d; border-radius: 16px; padding: 28px;
    box-shadow: 0 24px 60px rgba(0,0,0,.45);
  }}
  .meta {{ display: flex; gap: 8px; align-items: center; margin-bottom: 14px; flex-wrap: wrap; }}
  .pill {{
    font-size: 11px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
    padding: 4px 10px; border-radius: 999px; background: #1a2130; color: #9db0d1; border: 1px solid #2c364c;
  }}
  .badge {{
    font-size: 11px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase;
    padding: 3px 9px; border-radius: 999px;
  }}
  .pass {{ background: rgba(34,197,94,.14); color: #4ade80; border: 1px solid rgba(34,197,94,.35); }}
  .edge {{ background: rgba(96,165,250,.15); color: #93c5fd; border: 1px solid rgba(96,165,250,.4); }}
  .risk {{ background: rgba(251,191,36,.14); color: #fcd34d; border: 1px solid rgba(251,191,36,.35); }}
  .kill {{ background: rgba(248,113,113,.14); color: #fca5a5; border: 1px solid rgba(248,113,113,.4); }}
  h1 {{ font-size: 22px; line-height: 1.25; margin-bottom: 10px; color: #f8fafc; }}
  .verdict {{ font-size: 14.5px; line-height: 1.5; color: #c7d2e5; margin-bottom: 22px; }}
  .gates {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; margin-bottom: 22px; }}
  .gate {{ background: #151b27; border: 1px solid #232b3b; border-radius: 10px; padding: 14px; }}
  .gate-top {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }}
  .gate-name {{ font-size: 12.5px; font-weight: 700; color: #e2e8f0; }}
  .gate-note {{ font-size: 13px; line-height: 1.45; color: #9fb0cb; }}
  .grid-next {{ display: grid; gap: 10px; border-top: 1px solid #222a3a; padding-top: 18px; }}
  .row {{ font-size: 13.5px; line-height: 1.45; color: #d5deec; }}
  .row strong {{ color: #f8fafc; }}
  footer {{
    margin-top: 22px; padding-top: 14px; border-top: 1px solid #1e2636;
    display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap;
    font-size: 11.5px; color: #70819e;
  }}
  footer a {{ color: #93c5fd; text-decoration: none; }}
</style>
</head>
<body>
  <article class="card">
    <div class="meta">
      <span class="pill">Marketing Prism v3.0</span>
      <span class="pill">Track: {track}</span>
      <span class="badge {s_cls}">{status}</span>
    </div>
    <h1>{title}</h1>
    <p class="verdict">{verdict}</p>
    <section class="gates">{gates_html}</section>
    <section class="grid-next">
      <div class="row"><strong>Winning Move:</strong> {winning_move}</div>
      <div class="row"><strong>Luck Seed (5–10%):</strong> {luck_seed}</div>
      <div class="row"><strong>Next-Campaign Hook:</strong> {next_hook}</div>
      <div class="row"><strong>Kill Signal:</strong> {kill_signal}</div>
    </section>
    <footer>
      <span>AI critiques are Simulated hypotheses — not proof of WTP.</span>
      <a href="https://github.com/ringofai/marketing-prism">Built with marketing-prism</a>
    </footer>
  </article>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a shareable HTML Decision Card.")
    parser.add_argument("input", nargs="?", help="Path to JSON decision payload")
    parser.add_argument("--demo", action="store_true", help="Render built-in sample card")
    parser.add_argument("-o", "--output", default="decision-card.html", help="Output HTML path")
    args = parser.parse_args()

    if args.demo or not args.input:
        data = DEMO_DATA
    else:
        data = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))

    out = pathlib.Path(args.output)
    out.write_text(render_html(data), encoding="utf-8")
    print(f"Rendered Decision Card: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
