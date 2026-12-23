from __future__ import annotations

import subprocess
import sys
import tempfile
import zipfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEW_PROJECT = ROOT / "scripts" / "new_project.py"
PROJECT_AUDIT = ROOT / "scripts" / "project_audit.py"

class ProjectScaffoldTests(unittest.TestCase):
    def run_script(self, script: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(script), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_each_modality_creates_its_own_scaffold_and_fills_brief(self) -> None:
        cases = {
            "product-film": ("production/storyboard.md", "PRODUCT_FILM"),
            "scroll-web": ("production/story-map.md", "SCROLL_WEB"),
            "video-edit": ("production/beat-map.md", "VIDEO_EDIT"),
            "motion-graphics": ("production/motion-spec.md", "MOTION_GRAPHICS"),
            "sound": ("production/track-map.md", "SOUND"),
            "graphic-asset": ("production/asset-register.md", "GRAPHIC_ASSET"),
            "hybrid": ("production/deliverable-map.md", "HYBRID"),
        }
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            for index, (modality, (starter, state_value)) in enumerate(cases.items()):
                name = f"Projeto {index}"
                result = self.run_script(NEW_PROJECT, name, "--type", modality, "--parent", str(parent))
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                root = parent / f"projeto-{index}"
                self.assertTrue((root / starter).is_file())
                state = (root / "PROJECT_STATE.md").read_text(encoding="utf-8")
                brief = (root / "brief" / "creative-brief.md").read_text(encoding="utf-8")
                self.assertIn(f"- Primary modality: {state_value}", state)
                self.assertIn(f"- Primary modality: {state_value}", brief)
                self.assertIn("## Acceptance criteria and traceability", state)
                self.assertIn("## Delivery manifest", state)

    def test_hybrid_scaffold_creates_requested_secondary_streams(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            result = self.run_script(
                NEW_PROJECT, "Site e Filme", "--type", "hybrid",
                "--secondary", "scroll-web", "--secondary", "product-film",
                "--parent", str(parent),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            root = parent / "site-e-filme"
            self.assertTrue((root / "production" / "integration-plan.md").is_file())
            self.assertTrue((root / "production" / "streams" / "scroll-web" / "story-map.md").is_file())
            self.assertTrue((root / "production" / "streams" / "product-film" / "shot-list.md").is_file())
            state = (root / "PROJECT_STATE.md").read_text(encoding="utf-8")
            self.assertIn("- Secondary workstreams: SCROLL_WEB, PRODUCT_FILM", state)
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            missing = root / "production" / "streams" / "scroll-web" / "story-map.md"
            missing.unlink()
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            self.assertIn("missing/empty secondary workstream file for SCROLL_WEB", audit.stdout)

    def test_project_audit_requires_populated_critical_criterion(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            result = self.run_script(NEW_PROJECT, "Auditável", "--type", "motion-graphics", "--parent", str(parent))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            root = parent / "auditavel"
            state_path = root / "PROJECT_STATE.md"
            state = state_path.read_text(encoding="utf-8")
            state = state.replace(
                "| A1 | | Critical / Important / Optional | | | NOT RUN | |",
                "| A1 | Add optional flourish | Optional | Optional element appears | Visual review | NOT RUN | |",
            )
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            self.assertIn("at least one populated Critical acceptance criterion", audit.stdout)

            state = state.replace(
                "| A1 | Add optional flourish | Optional | Optional element appears | Visual review | NOT RUN | |",
                "| A1 | Confirm title legibility | Critical | All titles readable at target size | Visual review | NOT RUN | |",
            )
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 0, audit.stdout + audit.stderr)

    def test_completed_delivery_requires_real_manifest_fields(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            self.run_script(NEW_PROJECT, "Entrega", "--type", "video-edit", "--parent", str(parent))
            root = parent / "entrega"
            state_path = root / "PROJECT_STATE.md"
            state = state_path.read_text(encoding="utf-8")
            state = state.replace(
                "| A1 | | Critical / Important / Optional | | | NOT RUN | |",
                "| A1 | Export opens | Critical | MP4 plays from start to end | Full playback | PASS | qa/quality-report.md |",
            )
            state = state.replace("- Overall status: UNVERIFIED", "- Overall status: APPROVED")
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            self.assertIn("real Final output path/specification", audit.stdout)
            self.assertIn("Evidence/QA report location", audit.stdout)

            state = state.replace(
                "| Final output | | |",
                "| Final output | output/final.mp4 — 1080x1920 H.264 | Verified playback |",
            ).replace(
                "| Evidence/QA report | | |",
                "| Evidence/QA report | qa/quality-report.md | Export playback and metadata recorded |",
            )
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 0, audit.stdout + audit.stderr)

    def test_scaffold_refuses_to_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            first = self.run_script(NEW_PROJECT, "Mesmo Nome", "--parent", str(parent))
            second = self.run_script(NEW_PROJECT, "Mesmo Nome", "--parent", str(parent))
            self.assertEqual(first.returncode, 0)
            self.assertEqual(second.returncode, 2)
            self.assertIn("Refusing to overwrite", second.stdout)

    def test_free_packages_are_separate_and_minimal(self) -> None:
        result = self.run_script(ROOT / "scripts" / "package_skills.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertLessEqual(len((ROOT / "templates" / "RESUME_CHECKPOINT.md").read_text(encoding="utf-8").splitlines()), 15)
        self.assertLessEqual(len((ROOT / "software-engineering" / "templates" / "RESUME_CHECKPOINT.md").read_text(encoding="utf-8").splitlines()), 15)
        motion = ROOT / "dist" / "Atelier-Motion-Studio-Free.zip"
        software = ROOT / "dist" / "Atelier-Software-Engineering-Free.zip"
        try:
            with zipfile.ZipFile(motion) as z:
                names = set(z.namelist())
                self.assertIn("SKILL.md", names)
                self.assertIn("references/playbooks/motion-graphics.md", names)
                self.assertNotIn("references/test-suite.md", names)
                self.assertNotIn("software-engineering/SKILL.md", names)
            with zipfile.ZipFile(software) as z:
                names = set(z.namelist())
                self.assertIn("SKILL.md", names)
                self.assertIn("references/software-engineering-playbook.md", names)
                self.assertNotIn("references/playbooks/motion-graphics.md", names)
                self.assertIn("references/claude-free-workflow.md", names)
                self.assertNotIn("references/test-suite.md", names)
        finally:
            for path in (motion, software):
                if path.exists(): path.unlink()
            if (ROOT / "dist").exists() and not any((ROOT / "dist").iterdir()):
                (ROOT / "dist").rmdir()

if __name__ == "__main__":
    unittest.main()
