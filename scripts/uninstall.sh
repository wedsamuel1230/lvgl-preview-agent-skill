#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Remove an installer-managed lvgl-preview skill.

Usage: uninstall.sh --confirm [--target-dir DIR] [--dry-run] [--help]
The default target is ~/.agents/skills/lvgl-preview.
EOF
}

home_dir="${HOME:-}"
target_dir="${home_dir:+$home_dir/.agents/skills}"
dry_run=0
confirmed=0
while (($#)); do
  case "$1" in
    --target-dir) [[ $# -ge 2 ]] || { echo "ERROR --target-dir requires a value" >&2; exit 2; }; target_dir="$2"; shift 2 ;;
    --dry-run) dry_run=1; shift ;;
    --confirm) confirmed=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "ERROR unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done
[[ -n "$target_dir" ]] || { echo "ERROR HOME is not set; pass --target-dir" >&2; exit 1; }
if [[ -e "$target_dir" ]]; then target_dir="$(CDPATH="" cd -- "$target_dir" && pwd -P)"; fi
destination="$target_dir/lvgl-preview"
[[ -e "$destination" ]] || { echo "Nothing to remove: $destination"; exit 0; }
[[ -f "$destination/.lvgl-preview-skill.json" ]] || { echo "ERROR refusing to remove an unmanaged directory: $destination" >&2; exit 1; }
if ((dry_run)); then echo "DRY-RUN remove $destination"; exit 0; fi
((confirmed)) || { echo "ERROR removal is destructive; pass --confirm" >&2; exit 2; }
rm -rf -- "$destination"
echo "Removed installer-managed skill: $destination"
