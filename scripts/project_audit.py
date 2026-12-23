#!/usr/bin/env python3
"""Static structural audit for an Atelier Motion Studio project.

Checks structure and minimum planning/manifest fields only. It does not assess
creative quality, render correctness, runtime behavior, accessibility, or licensing.
"""
from __future__ import annotations

import argparse
from pathlib import Path

MODALITY_FILES = {
    "PRODUCT_FILM": ("production/storyboard.md", "production/shot-list.md"),
    "SCROLL_WEB": ("production/story-map.md", "production/technical-plan.md"),
    "VIDEO_EDIT": ("production/beat-map.md", "production/edit-notes.md"),
    "MOTION_GRAPHICS": ("production/motion-spec.md", "production/style-frame.md"),
    "SOUND": ("production/track-map.md", "production/mix-notes.md"),
    "GRAPHIC_ASSET": ("production/asset-register.md", "production/style-spec.md"),
    "SOFTWARE_PRODUCT": ("production/product-spec.md", "production/architecture.md", "production/test-plan.md", "production/security-review.md"),
    "HYBRID": ("production/deliverable-map.md", "production/integration-plan.md"),
}
COMMON_DIRS = ("brief", "assets/originals", "assets/working", "production", "output", "qa")
COMMON_FILES = ("PROJECT_STATE.md", "brief/creative-brief.md", "qa/quality-report.md")
PLACEHOLDERS = {"", "-", "tbd", "todo", "not yet", "not run", "planned", "n/a", "not applicable"}

def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]

def meaningful(value: str) -> bool:
    return value.strip().lower() not in PLACEHOLDERS

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path, default=Path.cwd())
    root = parser.parse_args().project.expanduser().resolve()
    if not root.is_dir():
        print(f"PROJECT AUDIT: INVALID — folder not found: {root}")
        return 2

    state_path = root / "PROJECT_STATE.md"
    problems: list[str] = []
    for item in COMMON_DIRS:
        if not (root / item).is_dir():
            problems.append(f"missing directory: {item}")
    for item in COMMON_FILES:
        path = root / item
        if not path.is_file() or path.stat().st_size == 0:
            problems.append(f"missing/empty file: {item}")

    if state_path.is_file():
        state = state_path.read_text(encoding="utf-8")
        modality = None
        for line in state.splitlines():
            if line.startswith("- Primary modality:"):
                modality = line.split(":", 1)[1].strip().upper()
                break
        if modality not in MODALITY_FILES:
            problems.append("PROJECT_STATE.md must declare a supported Primary modality")
        else:
            for item in MODALITY_FILES[modality]:
                path = root / item
                if not path.is_file() or path.stat().st_size == 0:
                    problems.append(f"missing/empty modality file for {modality}: {item}")

        if modality == "SOFTWARE_PRODUCT":
            engineering_marker = "## Software engineering state"
            if engineering_marker not in state:
                problems.append("SOFTWARE_PRODUCT state missing Software engineering state section")
            else:
                engineering = state.split(engineering_marker, 1)[1].split("## ", 1)[0].lower()
                for required in ("users/roles", "stack/runtime", "data model", "security/privacy",
                                 "test/build commands", "deployment target/status", "backup/rollback"):
                    if required not in engineering:
                        problems.append(f"SOFTWARE_PRODUCT state missing engineering field: {required}")

        secondary_value = ""
        for line in state.splitlines():
            if line.startswith("- Secondary workstreams:"):
                secondary_value = line.split(":", 1)[1].strip()
                break
        if secondary_value and secondary_value.lower() not in {"none", "n/a"}:
            for secondary in (item.strip().upper() for item in secondary_value.split(",")):
                if secondary not in MODALITY_FILES or secondary == "HYBRID":
                    problems.append(f"unsupported secondary workstream in PROJECT_STATE.md: {secondary}")
                    continue
                folder = secondary.lower().replace("_", "-")
                for item in MODALITY_FILES[secondary]:
                    filename = Path(item).name
                    path = root / "production" / "streams" / folder / filename
                    if not path.is_file() or path.stat().st_size == 0:
                        problems.append(f"missing/empty secondary workstream file for {secondary}: production/streams/{folder}/{filename}")

        marker = "## Acceptance criteria and traceability"
        if marker not in state:
            problems.append("PROJECT_STATE.md missing acceptance/traceability section")
            acceptance_lines = []
        else:
            acceptance_lines = state.split(marker, 1)[1].split("## ", 1)[0].splitlines()

        populated_critical = []
        for line in acceptance_lines:
            if not line.lstrip().startswith("| A"):
                continue
            cells = table_cells(line)
            if len(cells) < 7:
                continue
            criterion_id, requirement, priority, pass_condition, evidence_method, status = cells[:6]
            if (criterion_id.startswith("A") and meaningful(requirement)
                    and priority.lower() == "critical"
                    and meaningful(pass_condition) and meaningful(evidence_method)):
                populated_critical.append(criterion_id)
        if not populated_critical:
            problems.append("PROJECT_STATE.md must contain at least one populated Critical acceptance criterion (requirement, pass condition, and evidence method)")

        manifest_marker = "## Delivery manifest"
        if manifest_marker not in state:
            problems.append("PROJECT_STATE.md missing delivery manifest section")
            manifest_lines = []
        else:
            manifest_lines = state.split(manifest_marker, 1)[1].split("## ", 1)[0].splitlines()

        overall_status = None
        for line in state.splitlines():
            if line.startswith("- Overall status:"):
                overall_status = line.split(":", 1)[1].strip().upper()
                break

        if modality == "SOFTWARE_PRODUCT" and overall_status in {"APPROVED", "APPROVED WITH RESERVATIONS"}:
            engineering = state.split("## Software engineering state", 1)[1].split("## ", 1)[0]
            engineering_lines = [line.strip() for line in engineering.splitlines()]
            required_fields = (
                "test/build commands and latest results",
                "deployment target/status",
                "backup/rollback plan",
            )
            for required in required_fields:
                value = next(
                    (line.split(":", 1)[1].strip() for line in engineering_lines
                     if line.lower().startswith(f"- {required}:")),
                    "",
                )
                if not meaningful(value):
                    problems.append(
                        f"completed SOFTWARE_PRODUCT requires a populated engineering field: {required}"
                    )
            qa_path = root / "qa" / "quality-report.md"
            if not qa_path.is_file():
                problems.append("completed SOFTWARE_PRODUCT requires a software QA report")
            else:
                qa_text = qa_path.read_text(encoding="utf-8").lower()
                if not (("software" in qa_text or "runtime" in qa_text)
                        and "test" in qa_text and "result" in qa_text and len(qa_text.strip()) >= 120):
                    problems.append(
                        "completed SOFTWARE_PRODUCT QA report must record software/runtime tests and results"
                    )

        if overall_status in {"APPROVED", "APPROVED WITH RESERVATIONS"}:
            manifest = {}
            for line in manifest_lines:
                if not line.lstrip().startswith("|"):
                    continue
                cells = table_cells(line)
                if len(cells) >= 3 and cells[0].lower() not in {"item", "---"}:
                    manifest[cells[0].lower()] = cells[1]
            final_output = manifest.get("final output", "")
            qa_report = manifest.get("evidence/qa report", "")
            if not meaningful(final_output):
                problems.append("completed delivery requires a real Final output path/specification in the manifest")
            if not meaningful(qa_report):
                problems.append("completed delivery requires an Evidence/QA report location in the manifest")
            for key, value in (("Final output", final_output), ("Evidence/QA report", qa_report)):
                if meaningful(value) and any(token in value.lower() for token in ("planned", "todo", "tbd", "not yet", "placeholder")):
                    problems.append(f"completed delivery has placeholder text in manifest field: {key}")

    if problems:
        print("PROJECT AUDIT: INCOMPLETE")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("PROJECT AUDIT: STRUCTURE OK")
    print("Static structure/schema checks only; no creative, runtime, export, accessibility, or rights validation.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
