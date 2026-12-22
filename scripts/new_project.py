#!/usr/bin/env python3
"""Create a non-destructive Atelier Motion Studio project scaffold.

Examples:
  python3 scripts/new_project.py "Meu Comercial" --type product-film
  python3 scripts/new_project.py "Site Interativo" --type scroll-web --parent ./projects
  python3 scripts/new_project.py "Identidade Visual" --type graphic-asset
"""
from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path

MODALITIES = ("product-film", "scroll-web", "video-edit", "motion-graphics", "sound", "graphic-asset", "hybrid")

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
    "hybrid": {
        "production/deliverable-map.md": "# Deliverable Map\n\n| Deliverable | Primary modality | Required source | Dependencies | Acceptance IDs |\n|---|---|---|---|---|\n",
    },
}

def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    if slug:
        return slug
    # Preserve non-Latin names rather than collapsing every one to the same slug.
    safe = re.sub(r"[^\w-]+", "-", value.lower(), flags=re.UNICODE).strip("-_")
    return safe or "atelier-project"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Human-readable project name")
    parser.add_argument("--type", choices=MODALITIES, default="product-film",
                        help="Primary project modality (default: product-film)")
    parser.add_argument("--parent", type=Path, default=Path.cwd(),
                        help="Parent directory for the new project")
    args = parser.parse_args()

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
                      else "# Creative Brief\n\n- Working title:\n")
        state_text = (state_template.read_text(encoding="utf-8") if state_template.is_file()
                      else "# Project State\n\n## Exact next action\n- Define the brief.\n")

        brief_text = brief_text.replace("- Working title:", f"- Working title: {args.name}", 1)
        brief_text = brief_text.replace("- Deliverable type:", f"- Deliverable type: {args.type}", 1)
        state_lines = []
        for line in state_text.splitlines():
            if line.startswith("- Project:"):
                line = f"- Project: {args.name}"
            elif line.startswith("- Primary modality:"):
                line = f"- Primary modality: {args.type.upper().replace(chr(45), chr(95))}"
            state_lines.append(line)
        state_text = chr(10).join(state_lines) + chr(10)

        (root / "brief" / "creative-brief.md").write_text(brief_text, encoding="utf-8")
        (root / "PROJECT_STATE.md").write_text(state_text, encoding="utf-8")
        for relative, content in STARTERS[args.type].items():
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        (root / "qa" / "quality-report.md").write_text(
            "# Quality Report\n\n- Overall status: UNVERIFIED\n- Critical checks: NOT RUN\n- Evidence: none\n- Known issues: not yet assessed\n",
            encoding="utf-8")
    except Exception:
        # Do not leave a misleading partial scaffold without reporting it.
        print(f"Scaffold creation failed. Inspect partial directory before retrying: {root}")
        raise

    print(f"Created {args.type} project scaffold: {root}")
    if missing_templates:
        print("WARNING: template(s) missing; fallback starter content was used: " + ", ".join(missing_templates))
    print("Original asset folder is empty. No renders or QA checks have been performed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
