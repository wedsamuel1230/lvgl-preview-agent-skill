#!/usr/bin/env bash
set -euo pipefail
script_dir="$(CDPATH="" cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(CDPATH="" cd -- "$script_dir/.." && pwd -P)"
python3 "$repo_root/skills/lvgl-preview/scripts/validate_skill.py" --root "$repo_root"
python3 -m unittest discover -s "$repo_root/tests" -p 'test_*.py' -v
"$repo_root/scripts/install.sh" --agent generic --scope project --project-root "$repo_root" --target-dir "$repo_root/.smoke-install" --dry-run
echo "PASS smoke test"
