# Contributing to Marketing Prism

Contributions that keep the skill **practical, honest, culturally sharp, and token-light** are warmly welcome.

## High-Impact Contributions
1. **Regional / Language Context Packs** (under `references/`): Japan, Korea, Southeast Asia (ID/TH/VN/PH), Europe (GDPR/tone norms), LatAm, Middle East/Arabic. Keep each file **≤ 650 tokens**.
2. **Outside-In Discipline Lenses**: Add a row to `references/outside-lenses.md` with a real transferable mechanism—no vague metaphors.
3. **Real Anonymized Before/After Examples** (`examples/`): Show the exact messy input, vanilla AI reply, and what `marketing-prism` caught.
4. **Eval Cases** (`evals/evals.json`): Edge cases where AI tends to agree, hallucinate stats, or miss cultural nuance.

## Pull Request Checklist
Run our zero-dependency validator before opening a PR:
```bash
python3 scripts/validate_skill.py
```
- All relative links pass.
- Every file stays within its token budget (`scripts/token_budget.py`).
- No fabricated stats, testimonials, or "replaces real user research" claims.
