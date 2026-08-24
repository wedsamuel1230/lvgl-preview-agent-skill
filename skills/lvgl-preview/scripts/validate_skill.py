#!/usr/bin/env python3
"""Validate the portable lvgl-preview skill package without third-party dependencies."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}, text
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        item = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if item:
            values[item.group(1)] = item.group(2).strip().strip('"')
    return values, text[match.end() :]


def validate(root: Path) -> list[str]:
    failures: list[str] = []
    personal_path = re.compile(r"/" + r"(?:Users|home)/")
    secret_patterns = (
        re.compile(r"-----BEGIN [A-Z ]+ PRIVATE KEY-----"),
        re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    )
    skill_dir = root / "skills" / "lvgl-preview"
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return ["skills/lvgl-preview/SKILL.md is missing"]
    meta, body = frontmatter(skill_file.read_text(encoding="utf-8"))
    if meta.get("name") != "lvgl-preview":
        fail("canonical skill name must be lvgl-preview", failures)
    if len(meta.get("name", "")) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta.get("name", "")):
        fail("skill name is not lowercase kebab-case", failures)
    if not 1 <= len(meta.get("description", "")) <= 1024:
        fail("description must be 1-1024 characters", failures)
    if meta.get("license") != "MIT":
        fail("skill must declare MIT license", failures)
    if len(meta.get("compatibility", "")) > 500:
        fail("compatibility exceeds 500 characters", failures)
    if personal_path.search(skill_file.read_text(encoding="utf-8")):
        fail("canonical skill contains a personal absolute path", failures)
    for phrase in ("OK", "NO-GO", "hardware", "--project-root", "record_decision.py"):
        if phrase not in body:
            fail(f"canonical skill lacks required contract phrase: {phrase}", failures)
    for path in (skill_dir / "scripts/preview.py", skill_dir / "scripts/record_decision.py", skill_dir / "references/project-detection.md", skill_dir / "references/preview-backend.md", skill_dir / "references/display-profiles.md"):
        if not path.is_file():
            fail(f"missing skill resource: {path.relative_to(root)}", failures)
    for markdown in root.rglob("*.md"):
        if any(part in {".git", "node_modules"} for part in markdown.relative_to(root).parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        if personal_path.search(text):
            fail(f"personal absolute path found in {markdown.relative_to(root)}", failures)
        if any(pattern.search(text) for pattern in secret_patterns):
            fail(f"likely secret found in {markdown.relative_to(root)}", failures)
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (markdown.parent / target).resolve()
            if not resolved.is_file():
                fail(f"broken relative link {target} in {markdown.relative_to(root)}", failures)
    for manifest in (root / ".claude-plugin/plugin.json", root / "skills/lvgl-preview/evals/evals.json"):
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(f"invalid JSON {manifest.relative_to(root)}: {exc}", failures)
    version = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8")).get("version")
    if version != "0.1.0":
        fail("plugin version must be 0.1.0", failures)
    for script in (skill_dir / "scripts/preview.py", skill_dir / "scripts/record_decision.py", skill_dir / "scripts/validate_skill.py"):
        if not script.stat().st_mode & 0o111:
            fail(f"script is not executable: {script.relative_to(root)}", failures)
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[3]))
    args = parser.parse_args()
    failures = validate(Path(args.root).expanduser().resolve())
    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        return 1
    print("PASS skill structure, frontmatter, links, manifests, paths, and script permissions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
