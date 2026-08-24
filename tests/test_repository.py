from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/lvgl-preview"
FIXTURE = ROOT / "tests/fixtures/native-simulator"


class RepositoryTests(unittest.TestCase):
    def run_command(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        return subprocess.run(args, cwd=ROOT, text=True, capture_output=True, check=check)

    def test_skill_validator(self) -> None:
        result = self.run_command("python3", str(SKILL / "scripts/validate_skill.py"), "--root", str(ROOT))
        self.assertIn("PASS", result.stdout)

    def test_scripts_have_help(self) -> None:
        for script in (SKILL / "scripts/preview.py", SKILL / "scripts/record_decision.py", SKILL / "scripts/validate_skill.py"):
            result = self.run_command("python3", str(script), "--help")
            self.assertIn("usage", result.stdout.lower())
        for script in (ROOT / "scripts/install.sh", ROOT / "scripts/uninstall.sh"):
            result = self.run_command(str(script), "--help")
            self.assertIn("Usage", result.stdout)

    def test_preview_dry_run_is_non_mutating(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            shutil.copytree(FIXTURE, project)
            before = (project / "src/main.c").read_bytes(), (project / "lv_conf.h").read_bytes()
            result = self.run_command(
                "python3", str(SKILL / "scripts/preview.py"), "--project-root", str(project),
                "--width", "320", "--height", "820", "--rotation", "0", "--color-depth", "16", "--dry-run",
            )
            self.assertIn('"height": 820', result.stdout)
            self.assertEqual(before[0], (project / "src/main.c").read_bytes())
            self.assertEqual(before[1], (project / "lv_conf.h").read_bytes())

    def test_preview_reject_restores_exact_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            shutil.copytree(FIXTURE, project)
            executable = project / "bin/main"
            executable.parent.mkdir()
            executable.write_text("#!/bin/sh\nsleep 20\n")
            executable.chmod(0o755)
            before_main = (project / "src/main.c").read_bytes()
            before_config = (project / "lv_conf.h").read_bytes()
            result = self.run_command(
                "python3", str(SKILL / "scripts/preview.py"), "--project-root", str(project),
                "--width", "320", "--height", "820", "--rotation", "0", "--color-depth", "16", "--no-build",
            )
            self.assertIn('"runtime_gate": true', result.stdout)
            decision = self.run_command(
                "python3", str(SKILL / "scripts/record_decision.py"), "--project-root", str(project), "--decision", "NO-GO",
            )
            self.assertIn('"rollback": "passed"', decision.stdout)
            self.assertEqual(before_main, (project / "src/main.c").read_bytes())
            self.assertEqual(before_config, (project / "lv_conf.h").read_bytes())

    def test_preview_approval_stops_process_and_keeps_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            shutil.copytree(FIXTURE, project)
            executable = project / "bin/main"
            executable.parent.mkdir()
            executable.write_text("#!/bin/sh\nsleep 20\n")
            executable.chmod(0o755)
            result = self.run_command(
                "python3", str(SKILL / "scripts/preview.py"), "--project-root", str(project),
                "--width", "320", "--height", "820", "--rotation", "0", "--color-depth", "16", "--no-build",
            )
            state = json.loads(result.stdout)
            patched_main = (project / "src/main.c").read_bytes()
            patched_config = (project / "lv_conf.h").read_bytes()
            decision = self.run_command(
                "python3", str(SKILL / "scripts/record_decision.py"), "--project-root", str(project), "--decision", "OK",
            )
            self.assertIn('"rollback": "not required"', decision.stdout)
            final_state = json.loads((project / ".lvgl-preview/state.json").read_text())
            self.assertIsNone(final_state["process_id"])
            self.assertEqual(state["main_file"], "src/main.c")
            self.assertEqual(patched_main, (project / "src/main.c").read_bytes())
            self.assertEqual(patched_config, (project / "lv_conf.h").read_bytes())

    def test_install_is_idempotent_and_refuses_unmanaged_target(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "skills"
            command = str(ROOT / "scripts/install.sh")
            first = self.run_command(command, "--target-dir", str(target), "--agent", "generic", "--scope", "user")
            self.assertIn("Installed", first.stdout)
            marker = target / "lvgl-preview/.lvgl-preview-skill.json"
            self.assertTrue(marker.is_file())
            second = self.run_command(command, "--target-dir", str(target), "--agent", "generic", "--scope", "user")
            self.assertIn("Installed", second.stdout)
            unmanaged = Path(temporary) / "unmanaged"
            (unmanaged / "lvgl-preview").mkdir(parents=True)
            (unmanaged / "lvgl-preview/unrelated.txt").write_text("keep me")
            result = self.run_command(command, "--target-dir", str(unmanaged), check=False)
            self.assertNotEqual(result.returncode, 0)

    def test_manifests_and_evals_are_json(self) -> None:
        for path in (ROOT / ".claude-plugin/plugin.json", SKILL / "evals/evals.json", ROOT / "CITATION.cff"):
            self.assertTrue(path.is_file(), path)
        manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(manifest["version"], "0.1.0")
        evals = json.loads((SKILL / "evals/evals.json").read_text())
        self.assertEqual({item["kind"] for item in evals["evals"]}, {"positive", "negative", "ambiguous"})


if __name__ == "__main__":
    unittest.main()
