#!/usr/bin/env bash
set -euo pipefail
script_dir="$(CDPATH="" cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(CDPATH="" cd -- "$script_dir/.." && pwd -P)"
python3 "$repo_root/skills/lvgl-preview/scripts/validate_skill.py" --root "$repo_root"
python3 -m unittest discover -s "$repo_root/tests" -p 'test_*.py' -v
if command -v shellcheck >/dev/null 2>&1; then
  shellcheck "$repo_root/scripts/install.sh" "$repo_root/scripts/uninstall.sh" "$repo_root/scripts/validate.sh" "$repo_root/scripts/smoke-test.sh"
else
  echo "SKIP shellcheck is not installed"
fi
if command -v markdownlint >/dev/null 2>&1; then
  markdownlint "$repo_root" --ignore 'skills/lvgl-preview/references/display-profiles.md'
else
  echo "SKIP markdownlint is not installed"
fi
