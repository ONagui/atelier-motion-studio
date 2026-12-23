#!/usr/bin/env python3
"""Build minimal, separate Claude Custom Skill ZIP packages."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
ROOT=Path(__file__).resolve().parent.parent
DIST=ROOT/"dist"
MOTION=["SKILL.md","references/decision-and-delivery-framework.md","references/free-toolchain.md","references/quality-lab.md","references/shared-production.md","references/advanced-craft-standards.md","references/claude-free-workflow.md","templates/PROJECT_STATE.md","templates/RESUME_CHECKPOINT.md","templates/creative-brief.md","templates/claude-project-instructions.md","scripts/new_project.py","scripts/project_audit.py"]+[f"references/playbooks/{m}.md" for m in ("product-film","scroll-web","video-edit","motion-graphics","sound","graphic-assets")]+[f"references/qa/{m}.md" for m in ("product-film","scroll-web","video-edit","motion-graphics","sound","graphic-assets")]
SOFTWARE=["software-engineering/SKILL.md","software-engineering/references/software-engineering-playbook.md","software-engineering/references/software-quality.md","software-engineering/references/decision-and-delivery-framework.md","references/free-toolchain.md","software-engineering/references/claude-free-workflow.md","software-engineering/templates/PROJECT_STATE.md","software-engineering/templates/RESUME_CHECKPOINT.md","software-engineering/templates/product-spec.md","software-engineering/templates/architecture.md","software-engineering/templates/test-plan.md","software-engineering/templates/security-review.md"]
def build(name,files):
 out=DIST/name
 missing=[p for p in files if not (ROOT/p).is_file()]
 if missing: raise SystemExit("Missing package files: "+", ".join(missing))
 with ZipFile(out,"w",ZIP_DEFLATED) as z:
  for p in files:
   arc=p.removeprefix("software-engineering/") if p.startswith("software-engineering/") else p
   z.write(ROOT/p,arc)
 with ZipFile(out) as z:
  names=z.namelist()
  if "SKILL.md" not in names: raise SystemExit(f"{name}: SKILL.md must be at ZIP root")
  if any("test-suite" in n or "CHANGELOG" in n for n in names): raise SystemExit(f"{name}: maintenance file included")
 print(f"{out.relative_to(ROOT)} — {out.stat().st_size} bytes, {len(files)} files")
def main():
 DIST.mkdir(exist_ok=True)
 build("Atelier-Motion-Studio-Free.zip",MOTION)
 build("Atelier-Software-Engineering-Free.zip",SOFTWARE)
if __name__=="__main__": main()
