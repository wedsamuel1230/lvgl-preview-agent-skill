#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Install the canonical lvgl-preview skill into a supported agent skill root.

Usage: install.sh [options]
  --agent NAME       generic|codex|claude|copilot|cursor|gemini (default: generic)
  --scope SCOPE      user|project (default: user)
  --project-root DIR Project root for --scope project (default: current directory)
  --target-dir DIR   Override the skill-root destination
  --dry-run           Show the destination without changing files
  --force             Replace an existing installer-managed skill
  --help              Show this help
EOF
}

agent=generic
scope=user
project_root="$(pwd -P)"
target_dir=""
dry_run=0
force=0

while (($#)); do
  case "$1" in
    --agent) [[ $# -ge 2 ]] || { echo "ERROR --agent requires a value" >&2; exit 2; }; agent="$2"; shift 2 ;;
    --scope) [[ $# -ge 2 ]] || { echo "ERROR --scope requires a value" >&2; exit 2; }; scope="$2"; shift 2 ;;
    --project-root) [[ $# -ge 2 ]] || { echo "ERROR --project-root requires a value" >&2; exit 2; }; project_root="$2"; shift 2 ;;
    --target-dir) [[ $# -ge 2 ]] || { echo "ERROR --target-dir requires a value" >&2; exit 2; }; target_dir="$2"; shift 2 ;;
    --dry-run) dry_run=1; shift ;;
    --force) force=1; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "ERROR unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

case "$agent" in generic|codex|claude|copilot|cursor|gemini) ;; *) echo "ERROR unsupported agent: $agent" >&2; exit 2 ;; esac
case "$scope" in user|project) ;; *) echo "ERROR unsupported scope: $scope" >&2; exit 2 ;; esac

script_dir="$(CDPATH="" cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
repo_root="$(CDPATH="" cd -- "$script_dir/.." && pwd -P)"
skill_source="$repo_root/skills/lvgl-preview"
[[ -f "$skill_source/SKILL.md" ]] || { echo "ERROR canonical skill not found: $skill_source" >&2; exit 1; }

if [[ -z "$target_dir" ]]; then
  if [[ "$scope" == user ]]; then
    home_dir="${HOME:-}"
    [[ -n "$home_dir" ]] || { echo "ERROR HOME is not set; pass --target-dir" >&2; exit 1; }
    case "$agent" in
      generic|copilot) target_dir="$home_dir/.agents/skills" ;;
      codex) target_dir="$home_dir/.codex/skills" ;;
      claude) target_dir="$home_dir/.claude/skills" ;;
      cursor) target_dir="$home_dir/.cursor/skills" ;;
      gemini) target_dir="$home_dir/.gemini/skills" ;;
    esac
  else
    case "$agent" in
      generic|codex|copilot) target_dir="$project_root/.agents/skills" ;;
      claude) target_dir="$project_root/.claude/skills" ;;
      cursor) target_dir="$project_root/.cursor/skills" ;;
      gemini) target_dir="$project_root/.gemini/skills" ;;
    esac
  fi
fi

destination="$target_dir/lvgl-preview"

if ((dry_run)); then
  echo "DRY-RUN agent=$agent scope=$scope"
  echo "source=$skill_source"
  echo "destination=$destination"
  exit 0
fi

mkdir -p "$target_dir"
target_dir="$(CDPATH="" cd -- "$target_dir" && pwd -P)"
destination="$target_dir/lvgl-preview"
if [[ -e "$destination" && ! -f "$destination/.lvgl-preview-skill.json" ]]; then
  if (( ! force )); then
    echo "ERROR destination exists and is not installer-managed: $destination" >&2
    echo "Choose another --target-dir or review it before using --force." >&2
    exit 1
  fi
  echo "Replacing unmanaged destination because --force was supplied: $destination"
fi
if [[ -e "$destination" ]]; then
  echo "Updating installer-managed lvgl-preview installation: $destination"
fi

temp_dir="$(mktemp -d "$target_dir/.lvgl-preview-install.XXXXXX")"
cleanup() { rm -rf -- "$temp_dir"; }
trap cleanup EXIT
cp -R "$skill_source" "$temp_dir/lvgl-preview"
printf '%s\n' '{"name":"lvgl-preview","version":"0.1.0","managed_by":"lvgl-preview installer"}' > "$temp_dir/lvgl-preview/.lvgl-preview-skill.json"
if [[ -e "$destination" ]]; then rm -rf -- "$destination"; fi
mv -- "$temp_dir/lvgl-preview" "$destination"
echo "Installed lvgl-preview for $agent at $destination"
