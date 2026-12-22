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

    def test_each_modality_creates_its_own_scaffold(self) -> None:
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
                self.assertIn(f"- Primary modality: {state_value}", state)
                self.assertIn("## Acceptance criteria and traceability", state)
                self.assertIn("## Delivery manifest", state)

    def test_project_audit_requires_real_acceptance_criteria(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            result = self.run_script(NEW_PROJECT, "Auditável", "--type", "motion-graphics", "--parent", str(parent))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            root = parent / "auditavel"
            audit = self.run_script(PROJECT_AUDIT, str(root))
            self.assertEqual(audit.returncode, 1)
            self.assertIn("no populated acceptance criterion row", audit.stdout)

            state_path = root / "PROJECT_STATE.md"
            state = state_path.read_text(encoding="utf-8")
            state = state.replace(
                "| A1 | | Critical / Important / Optional | | | NOT RUN | |",
                "| A1 | Confirm title legibility | Critical | All titles readable at target size | Visual review | NOT RUN | |",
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

if __name__ == "__main__":
    unittest.main()
