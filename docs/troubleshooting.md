# Repository troubleshooting

## Installation refused

Run the installer with `--dry-run` and inspect the destination. If an unrelated directory already exists, choose a different `--target-dir` or pass `--force` only after confirming that the directory is the intended `lvgl-preview` installation.

## A client does not list the skill

Restart or reload the client if it only scans skill roots at startup. Verify that the destination contains `lvgl-preview/SKILL.md`, the file name is exact, and the frontmatter name matches the directory. For project-only use, prefer the client’s documented project root.

## Local preview is unavailable

The repository does not bundle SDL2, CMake, LVGL, or a native simulator. Use the target project’s documented setup and run the dry run first. See `skills/lvgl-preview/references/preview-backend.md`.
