---
name: lvgl-preview
description: Build and inspect a desktop preview of an LVGL embedded UI at a requested display size, rotation, and color depth before hardware bring-up. Use when the user asks to preview, render, resize, compare, or troubleshoot an LVGL display UI, simulator, or board profile.
license: MIT
---

# LVGL Preview

Use this skill for desktop composition checks of LVGL interfaces. A passing desktop preview is not evidence that a physical display, touch controller, bus, timing configuration, pin map, backlight, or power system works.

## Supported tasks

- Preview or resize an LVGL screen for a board profile.
- Review layout, clipping, orientation, color-depth, or visual-regression changes.
- Build and launch a configured native LVGL simulator.
- Diagnose why a local preview fails to configure, build, launch, or stay alive.

Do not use this skill for browser UI work, flashing hardware, asserting physical-display correctness, or changing a board driver without a separate hardware bring-up plan.

## Start gate

1. Identify the project root, LVGL major version, build system, simulator backend, logical width, logical height, rotation, and color depth.
2. Read `references/project-detection.md`; inspect the project's build files and display initialization before running commands.
3. Confirm that the requested build and launch are authorized. Project build files can execute arbitrary build logic; do not run an unfamiliar build or launch command silently.
4. Use `references/display-profiles.md` only as a starting point. Do not infer controller, offsets, inversion, touch mapping, GPIOs, timing, or electrical limits from a resolution alone.

## Deterministic workflow

Run from this skill directory or use an absolute path to the scripts:

```sh
python3 scripts/preview.py --project-root /path/to/project \
  --width W --height H --rotation R --color-depth D --dry-run
python3 scripts/preview.py --project-root /path/to/project \
  --width W --height H --rotation R --color-depth D
```

The dry run must identify the exact source/configuration files and build/executable paths before the mutating run. The script uses a reversible local backup, never invokes a shell, never prints environment variables, and refuses ambiguous file matches. Load `references/preview-backend.md` for project-specific integration details.

The mutating run:

1. Patches only an identified `sdl_hal_init(width, height)` call and `LV_COLOR_DEPTH` definition.
2. Builds with `cmake --build` unless `--no-build` is explicitly selected.
3. Launches the identified executable and records liveness, logs, dimensions, rotation, and depth under the project's `.lvgl-preview/` directory.
4. Leaves the preview pending until the user explicitly answers `OK` or `NO-GO`.

Record the decision with:

```sh
python3 scripts/record_decision.py --project-root /path/to/project --decision OK
```

The decision recorder stops the preview process. Use `NO-GO` to additionally restore the exact pre-preview files and verify the rollback. Never treat silence, build success, screenshots, or “looks reasonable” as approval.

## Verification and handoff

Report separately:

- build result and executable path;
- runtime liveness and preview dimensions;
- user decision and rollback proof, if applicable;
- physical behavior that remains unverified.

Run `python3 scripts/validate_skill.py` before claiming the skill package is valid. Stop after three repair attempts for the same failure, or sooner if the simulator, required tools, or safe rollback is unavailable. Use `references/troubleshooting.md` for failure-specific checks.
