from __future__ import annotations

import subprocess
import sys
import tempfile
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
            "software-product": ("production/product-spec.md", "SOFTWARE_PRODUCT"),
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

    def test_software_product_scaffold_creates_engineering_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            result = self.run_script(
                NEW_PROJECT, "Sistema Empresarial", "--type", "software-product",
                "--parent", str(parent),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            root = parent / "sistema-empresarial"
            for relative in (
                "production/product-spec.md",
                "production/architecture.md",
                "production/test-plan.md",
                "production/security-review.md",
            ):
                self.assertTrue((root / relative).is_file(), relative)
            state = (root / "PROJECT_STATE.md").read_text(encoding="utf-8")
            self.assertIn("## Software engineering state", state)
            state_path = root / "PROJECT_STATE.md"
            state = state.replace(
                "| A1 | | Critical / Important / Optional | | | NOT RUN | |",
                "| A1 | Login and role access work | Critical | Each role can access only permitted screens and records | Runtime test | NOT RUN | |",
            )
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 0, audit.stdout + audit.stderr)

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

    def test_approved_software_product_requires_engineering_and_runtime_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            result = self.run_script(
                NEW_PROJECT, "Sistema Seguro", "--type", "software-product",
                "--parent", str(parent),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            root = parent / "sistema-seguro"
            state_path = root / "PROJECT_STATE.md"
            state = state_path.read_text(encoding="utf-8")
            state = state.replace(
                "| A1 | | Critical / Important / Optional | | | NOT RUN | |",
                "| A1 | Role access is enforced | Critical | Each role sees only authorized records | Runtime test | PASS | qa/quality-report.md |",
            )
            state = state.replace("- Overall status: UNVERIFIED", "- Overall status: APPROVED")
            state = state.replace(
                "| Final output | | |",
                "| Final output | output/app-release.zip | Verified artifact |",
            ).replace(
                "| Evidence/QA report | | |",
                "| Evidence/QA report | qa/quality-report.md | Runtime test record |",
            )
            state_path.write_text(state, encoding="utf-8")
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            self.assertIn("populated engineering field: test/build commands", audit.stdout)
            self.assertIn("QA report must record software/runtime tests and results", audit.stdout)

            state = state.replace(
                "- Test/build commands and latest results:",
                "- Test/build commands and latest results: pytest -q (passed); npm run build (passed)",
            ).replace(
                "- Deployment target/status (not published unless verified):",
                "- Deployment target/status: Not deployed; approved hosting account not connected",
            ).replace(
                "- Backup/rollback plan:",
                "- Backup/rollback plan: Database backup before migrations; documented restore procedure",
            )
            state_path.write_text(state, encoding="utf-8")
            (root / "qa" / "quality-report.md").write_text(
                "# Software QA Report\n\n"
                "- Runtime tests: critical role journeys executed in the test environment.\n"
                "- Test result: all defined checks passed; no production deployment was performed.\n"
                "- Build result: production build completed successfully in the recorded environment.\n",
                encoding="utf-8",
            )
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

if __name__ == "__main__":
    unittest.main()
