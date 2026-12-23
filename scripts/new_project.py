#!/usr/bin/env python3
"""Create a non-destructive Atelier Motion Studio project scaffold.

Examples:
  python3 scripts/new_project.py "Meu Comercial" --type product-film
  python3 scripts/new_project.py "Site + Filme" --type hybrid --secondary scroll-web --secondary product-film
"""
from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path

MODALITIES = ("product-film", "scroll-web", "video-edit", "motion-graphics", "sound", "graphic-asset", "software-product", "hybrid")
SECONDARY_MODALITIES = MODALITIES[:-1]
COMMON_DIRS = ("brief", "assets/originals", "assets/working", "production", "output", "qa")

STARTERS = {
    "product-film": {
        "production/storyboard.md": "# Storyboard\n\n| ID | Time | Purpose | Visual | Camera | Action | Light | Sound |\n|---|---|---|---|---|---|---|---|\n",
        "production/shot-list.md": "# Shot List\n\n| ID | Time | Purpose | Framing | Camera | Action | Continuity | Transition | Sound |\n|---|---|---|---|---|---|---|---|---|\n",
    },
    "scroll-web": {
        "production/story-map.md": "# Story Map\n\n| Chapter | Trigger/progress | Scene/state | Content | Interaction | Reduced-motion fallback |\n|---|---|---|---|---|---|\n",
        "production/technical-plan.md": "# Technical Plan\n\n- Entry point:\n- Dependencies/versions:\n- Target browsers/devices:\n- Performance budget and measurement method:\n- Accessibility/fallback plan:\n- Run/build instructions:\n",
    },
    "video-edit": {
        "production/beat-map.md": "# Beat Map\n\n| Time | Beat | Source | Edit | Caption | Audio |\n|---|---|---|---|---|---|\n",
        "production/edit-notes.md": "# Edit Notes\n\n- Source specs:\n- Reframe strategy:\n- Caption verification:\n- Audio:\n- Export target:\n",
    },
    "motion-graphics": {
        "production/motion-spec.md": "# Motion Specification\n\n| Element | Start/end state | Trigger | Duration | Easing | Hold/readability | Exit |\n|---|---|---|---|---|---|---|\n",
        "production/style-frame.md": "# Style Frame\n\n- Message hierarchy:\n- Canvas/safe areas:\n- Grid/type/color:\n- Motion vocabulary:\n",
    },
    "sound": {
        "production/track-map.md": "# Track Map\n\n| Track | Role | Source/rights | Processing | Entry/exit | Review |\n|---|---|---|---|---|---|\n",
        "production/mix-notes.md": "# Mix Notes\n\n- Sample rate/channels:\n- Dialogue priority:\n- Cleanup/automation:\n- Target delivery spec:\n- Measurement method/results (if performed):\n",
    },
    "graphic-asset": {
        "production/asset-register.md": "# Asset Register\n\n| Asset | Purpose | Dimensions/profile | Editable source | Dependencies | Rights | Export |\n|---|---|---|---|---|---|---|\n",
        "production/style-spec.md": "# Visual Specification\n\n- Use case:\n- Canvas/color profile:\n- Grid/hierarchy:\n- Typography:\n- Safe areas:\n- Export variants:\n",
    },
    "software-product": {
        "production/product-spec.md": "# Product Specification\n\n- Users and roles:\n- Business outcome:\n- Primary workflows:\n- User stories:\n- Functional requirements:\n- Non-functional requirements:\n- Acceptance criteria with examples:\n- Out of scope:\n",
        "production/architecture.md": "# Architecture\n\n- Existing repository/baseline inspected:\n- Stack/runtime and rationale:\n- System context/components:\n- Data entities/relationships:\n- API contracts:\n- Authentication/authorization model:\n- Architecture decisions and trade-offs:\n- Deployment target/constraints:\n",
        "production/test-plan.md": "# Test Plan\n\n- Baseline test/build result:\n- Unit tests (domain rules/calculations):\n- Integration tests (API/database/auth):\n- End-to-end critical journeys:\n- Role/permission denial tests:\n- Accessibility/responsive checks:\n- Security checks (authorized, non-destructive):\n- Build/startup/deployment verification:\n",
        "production/security-review.md": "# Security and Privacy Review\n\n- Data classification/minimization:\n- Trust boundaries/threats:\n- Roles and server-side authorization:\n- Input/output validation:\n- Secrets/session handling:\n- Dependency risks:\n- Logging/retention/backups:\n- Authorized checks performed and evidence:\n- Known risks/mitigations:\n",
    },
    "hybrid": {
        "production/deliverable-map.md": "# Deliverable Map\n\n| Deliverable | Primary modality | Required source | Dependencies | Acceptance IDs | Integration owner/order |\n|---|---|---|---|---|---|\n",
        "production/integration-plan.md": "# Hybrid Integration Plan\n\n- Primary deliverable and modality:\n- Secondary workstreams:\n- Shared assets/design constraints:\n- Cross-workstream dependencies/order:\n- Integration checkpoints:\n- End-to-end acceptance criteria:\n- Fallback if one workstream is blocked:\n",
    },
}

def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    if slug:
        return slug
    safe = re.sub(r"[^\w-]+", "-", value.lower(), flags=re.UNICODE).strip("-_")
    return safe or "atelier-project"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Human-readable project name")
    parser.add_argument("--type", choices=MODALITIES, default="product-film",
                        help="Primary project modality (default: product-film)")
    parser.add_argument("--secondary", action="append", choices=SECONDARY_MODALITIES, default=[],
                        help="Additional required modality for a hybrid project; may be repeated")
    parser.add_argument("--parent", type=Path, default=Path.cwd(),
                        help="Parent directory for the new project")
    args = parser.parse_args()

    if args.secondary and args.type != "hybrid":
        parser.error("--secondary can only be used with --type hybrid")
    if len(set(args.secondary)) != len(args.secondary):
        parser.error("secondary modalities must be unique")

    root = args.parent.expanduser().resolve() / slugify(args.name)
    if root.exists():
        print(f"Refusing to overwrite existing path: {root}")
        return 2

    repo_root = Path(__file__).resolve().parent.parent
    brief_template = repo_root / "templates" / "creative-brief.md"
    state_template = repo_root / "templates" / "PROJECT_STATE.md"
    missing_templates = [p.name for p in (brief_template, state_template) if not p.is_file()]

    try:
        for directory in COMMON_DIRS:
            (root / directory).mkdir(parents=True, exist_ok=True)

        brief_text = (brief_template.read_text(encoding="utf-8") if brief_template.is_file()
                      else "# Creative Brief\n\n- Working title:\n- Primary modality:\n")
        state_text = (state_template.read_text(encoding="utf-8") if state_template.is_file()
                      else "# Project State\n\n## Exact next action\n- Define the brief.\n")

        primary = args.type.upper().replace("-", "_")
        secondary = ", ".join(item.upper().replace("-", "_") for item in args.secondary) or "None"
        brief_text = brief_text.replace("- Working title:", f"- Working title: {args.name}", 1)
        brief_text = brief_text.replace("- Deliverable type:", f"- Deliverable type: {args.type}", 1)
        brief_text = brief_text.replace("- Primary modality: PRODUCT_FILM / SCROLL_WEB / VIDEO_EDIT / MOTION_GRAPHICS / SOUND / GRAPHIC_ASSET / HYBRID",
                                        f"- Primary modality: {primary}", 1)
        brief_text = brief_text.replace("- Primary modality:", f"- Primary modality: {primary}", 1) if "- Primary modality:" in brief_text and f"- Primary modality: {primary}" not in brief_text else brief_text

        state_lines = []
        for line in state_text.splitlines():
            if line.startswith("- Project:"):
                line = f"- Project: {args.name}"
            elif line.startswith("- Primary modality:"):
                line = f"- Primary modality: {primary}"
            elif line.startswith("- Secondary workstreams:"):
                line = f"- Secondary workstreams: {secondary}"
            state_lines.append(line)
        state_text = "\n".join(state_lines) + "\n"

        (root / "brief" / "creative-brief.md").write_text(brief_text, encoding="utf-8")
        (root / "PROJECT_STATE.md").write_text(state_text, encoding="utf-8")
        for relative, content in STARTERS[args.type].items():
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        for modality in args.secondary:
            for relative, content in STARTERS[modality].items():
                filename = Path(relative).name
                target = root / "production" / "streams" / modality / filename
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")

        (root / "qa" / "quality-report.md").write_text(
            "# Quality Report\n\n- Overall status: UNVERIFIED\n- Critical checks: NOT RUN\n- Evidence: none\n- Known issues: not yet assessed\n",
            encoding="utf-8")
    except Exception:
        print(f"Scaffold creation failed. Inspect partial directory before retrying: {root}")
        raise

    print(f"Created {args.type} project scaffold: {root}")
    if args.type == "hybrid" and not args.secondary:
        print("WARNING: no secondary workstreams supplied; add them to the deliverable map and create their production streams.")
    if missing_templates:
        print("WARNING: template(s) missing; fallback starter content was used: " + ", ".join(missing_templates))
    print("Primary modality is filled in the brief and state. Original asset folder is empty; no renders or QA checks have been performed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
