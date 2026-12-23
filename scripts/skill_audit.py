#!/usr/bin/env python3
"""Static structural audit for the two independently packaged Atelier Skills."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parent.parent
REQUIRED=["SKILL.md","README.md","LICENSE","CHANGELOG.md","references/decision-and-delivery-framework.md","references/free-toolchain.md","references/quality-lab.md","references/shared-production.md","references/advanced-craft-standards.md","references/claude-free-workflow.md","references/test-suite.md","software-engineering/references/test-suite.md","templates/PROJECT_STATE.md","templates/RESUME_CHECKPOINT.md","templates/creative-brief.md","templates/claude-project-instructions.md","scripts/new_project.py","scripts/project_audit.py","scripts/package_skills.py","scripts/skill_audit.py","tests/test_scaffolding.py"]
def main():
 errors=[]
 for p in REQUIRED:
  if not (ROOT/p).is_file(): errors.append(f"missing required file: {p}")
 skill=(ROOT/"SKILL.md").read_text(encoding="utf-8") if (ROOT/"SKILL.md").exists() else ""
 for phrase in ("QUICK","STANDARD","DEEP","RESUME_CHECKPOINT.md","SCROLL_WEB vs software","Português e English"):
  if phrase.casefold() not in skill.casefold(): errors.append(f"core missing: {phrase}")
 if "SOFTWARE_PRODUCT" in skill: errors.append("creative Skill must not activate SOFTWARE_PRODUCT")
 for m in ("product-film","scroll-web","video-edit","motion-graphics","sound","graphic-assets"):
  for p in (f"references/playbooks/{m}.md",f"references/qa/{m}.md"):
   if not (ROOT/p).is_file(): errors.append(f"missing modality file: {p}")
 for p in ("software-engineering/SKILL.md","software-engineering/references/test-suite.md","software-engineering/references/software-engineering-playbook.md","software-engineering/references/software-quality.md","software-engineering/references/decision-and-delivery-framework.md","software-engineering/templates/PROJECT_STATE.md","software-engineering/templates/RESUME_CHECKPOINT.md"):
  if not (ROOT/p).is_file(): errors.append(f"missing independent software Skill file: {p}")
 for suite, expected in ((ROOT/"references/test-suite.md",24),(ROOT/"software-engineering/references/test-suite.md",4)):\n  if suite.is_file():\n   nums=[int(n) for n in re.findall(r"(?m)^## Test (\\d+) —",suite.read_text(encoding="utf-8"))]\n   if nums != list(range(1,expected+1)): errors.append(f"scenario numbering/count invalid in {suite.relative_to(ROOT)}: {nums}")\n for p in ROOT.rglob("*.md"):
  if ".git" in p.parts: continue
  data=p.read_text(encoding="utf-8")
  for target in re.findall(r"(?<![\w/])((?:references|templates|scripts|tests)/[A-Za-z0-9_./-]+\.(?:md|py))",data):
   if not (ROOT/target).is_file() and not (p.parent/target).is_file(): errors.append(f"broken path in {p.relative_to(ROOT)}: {target}")
 if errors:
  print("SKILL AUDIT: FAILED"); print("\n".join("- "+e for e in errors)); return 1
 print("SKILL AUDIT: PASS — modular creative Skill + independent software Skill")
 print("Static checks only; does not prove model activation, runtime behavior or deliverable quality.")
 return 0
if __name__=="__main__": raise SystemExit(main())
