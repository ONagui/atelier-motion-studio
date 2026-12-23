# Atelier Motion Studio 2.0

Focused creative-production Skill for product films, scroll-led experiences, video editing, motion graphics, sound and graphic assets. Operational software engineering is separate to avoid loading unrelated context.

## Claude Free packages
Run `python3 scripts/package_skills.py` to build `Atelier-Motion-Studio-Free.zip` and `Atelier-Software-Engineering-Free.zip` in `dist/`. GitHub Actions uploads both as the `atelier-free-skill-packages` artifact. Each ZIP has `SKILL.md` at its root and excludes test suites, changelog and repository-maintenance files. Upload only the Skill needed. Skills do not increase quota or grant tools/permissions.

## Architecture
- Root `SKILL.md`: six creative modalities plus creative HYBRID.
- `references/playbooks/` and `references/qa/`: one file per creative modality.
- `references/quality-lab.md`: shared QA gates; canonical statuses remain in the decision framework.
- `references/shared-production.md`: recovery and parameter cards loaded only when needed.
- `software-engineering/`: independent Skill for applications, APIs, business systems, persistence, authorization, tests and deployment.
- `templates/RESUME_CHECKPOINT.md`: context handoff of at most 15 lines.
- `scripts/package_skills.py`: separate ZIP builder; `scripts/skill_audit.py`: static audit.

## Classification boundary
A narrative scroll-led microsite remains SCROLL_WEB even with a simple form/content source. An operational product with accounts, persistent business data, role permissions, APIs or business workflows belongs to Atelier Software Engineering. HYBRID is reserved for creative deliverables.

## Validation
Run `python3 scripts/skill_audit.py`, `python3 -m unittest discover -s tests -v` and `python3 scripts/package_skills.py`. CI checks structure, packaging and scaffold behavior on Python 3.10–3.12. These checks do not prove Claude activation, runtime behavior, animation quality, software correctness or deployment.
