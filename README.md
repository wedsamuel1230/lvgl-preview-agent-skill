# lvgl-preview

[![CI](https://img.shields.io/badge/CI-local%20validation-informational.svg)](scripts/validate.sh)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/release-v0.1.0-informational.svg)](CHANGELOG.md)

`lvgl-preview` is a portable Agent Skill for building and inspecting a native desktop preview of an LVGL embedded UI before hardware bring-up. It supports a reversible SDL workflow with display dimensions, rotation, color depth, runtime liveness, explicit user approval, and rollback.

This repository is local and release-ready, but it has not been published to GitHub and does not imply vendor endorsement.

## Features

- Agent Skills-standard `SKILL.md` with concise, progressive-disclosure instructions.
- Native SDL preview for conventional CMake LVGL simulators.
- Dry-run inspection before source changes.
- Exact backups and rollback on build/runtime failure or `NO-GO`.
- Explicit separation between desktop composition and physical hardware verification.
- Thin installation guidance for Codex, Claude Code, GitHub Copilot, Cursor, and Gemini CLI.
- Dependency-free local validation and fixture smoke tests.

## Supported scope

The bundled backend targets a native LVGL simulator exposing `sdl_hal_init(width, height)` and `LV_COLOR_DEPTH`. It has been designed around LVGL 9-style native desktop projects and should be adapted, not guessed, for LVGL MicroPython, Emscripten, browser, Unity, or embedded-only backends.

The bundled profile includes the Waveshare ESP32-S3-LCD-3.16 at 320×820, RGB565/16-bit, rotation 0. The profile is a composition starting point; it does not prove the board’s controller, timing, GPIO, touch, backlight, power, or physical orientation.

## Prerequisites

- Python 3.9+
- CMake and a configured native build directory
- SDL2 development/runtime libraries
- A local LVGL simulator project and native executable

## Quick start

From a checkout:

```sh
python3 skills/lvgl-preview/scripts/validate_skill.py
python3 skills/lvgl-preview/scripts/preview.py \
  --project-root /path/to/lvgl-simulator \
  --width 320 --height 820 --rotation 0 --color-depth 16 --dry-run
python3 skills/lvgl-preview/scripts/preview.py \
  --project-root /path/to/lvgl-simulator \
  --width 320 --height 820 --rotation 0 --color-depth 16
```

After the SDL window passes the runtime gate, inspect it and answer exactly `OK` or `NO-GO`:

```sh
python3 skills/lvgl-preview/scripts/record_decision.py \
  --project-root /path/to/lvgl-simulator --decision OK
```

The decision recorder stops the preview process. Use `NO-GO` to also restore the exact backed-up source/configuration files.

## Installation by coding agent

The safest general method is to install only `skills/lvgl-preview/` into the agent’s skill directory. The installer is idempotent and refuses to overwrite an unrelated existing skill unless `--force` is supplied.

```sh
# Preview the target without changing files
scripts/install.sh --agent generic --scope user --dry-run

# Install into ~/.agents/skills/lvgl-preview
scripts/install.sh --agent generic --scope user

# Install into the current project’s .agents/skills/lvgl-preview
scripts/install.sh --agent generic --scope project
```

Agent-specific examples:

```sh
scripts/install.sh --agent codex --scope user
scripts/install.sh --agent claude --scope user
scripts/install.sh --agent copilot --scope user
scripts/install.sh --agent cursor --scope user
scripts/install.sh --agent gemini --scope user
```

Claude Code can also test the plugin directly from this checkout with `claude --plugin-dir .`. Do not use a marketplace install until this repository has an actual public owner and URL.

## Example prompts

- “Preview this LVGL screen and report visual/layout issues.”
- “Build the simulator for this LVGL project and capture a preview.”
- “Compare this LVGL implementation with the supplied design.”
- “Diagnose why the LVGL preview does not launch.”

For direct Claude Code invocation, use `/lvgl-preview`. Other agents can activate the skill automatically or be asked explicitly to use `lvgl-preview`.

## Example workflow

1. Identify the LVGL version, native backend, project root, display size, rotation, and color depth.
2. Inspect the build files and run the dry run.
3. Explain and authorize the local CMake build and executable launch.
4. Run the preview and inspect the window.
5. Record `OK` or `NO-GO`; report desktop evidence and hardware gaps separately.

## Configuration

`preview.py` accepts `--project-root`, `--main-file`, `--config-file`, `--build-dir`, and `--executable`. The project root can also be supplied through `LVGL_PREVIEW_PROJECT`. Paths must remain inside the project root.

Runtime state is written to the target project’s `.lvgl-preview/` directory. Add that directory to the target project’s ignore rules; this repository already ignores it.

## Compatibility matrix

| Agent/tool | Integration type | Installation | Automatic invocation | Manual invocation | Tested status | Known limitation |
|---|---|---|---|---|---|---|
| Agent Skills clients | Portable `SKILL.md` | Copy `skills/lvgl-preview` into a supported skill root | Client-dependent | Ask the agent to use `lvgl-preview` | Structure-tested | Client discovery rules vary. |
| OpenAI Codex | Path-based skill | `scripts/install.sh --agent codex --scope user` | Supported by Codex skill discovery | Ask Codex to use `lvgl-preview` | Path package tested locally; Codex UI not tested here | Plugin marketplace behavior is not claimed. |
| Claude Code | Personal/project skill or Claude plugin | Installer, or `claude --plugin-dir .` | Supported through `description` | `/lvgl-preview` | Manifest and layout validated; Claude CLI not installed here | Marketplace publication is not included. |
| GitHub Copilot | Project/personal Agent Skill | Installer or `.agents/skills` / `.github/skills` copy | Supported by Copilot Agent Skills | Prompt Copilot to use `lvgl-preview` | Layout validated; Copilot service not tested here | `gh skill` installation requires a published repository. |
| Cursor | Project/personal Agent Skill | Installer, `.cursor/skills`, or `.agents/skills` | Supported by Cursor Agent Skills | `/lvgl-preview` | Layout validated; Cursor not installed here | Cursor plugin packaging is not claimed. |
| Gemini CLI | User/workspace Agent Skill | Installer, `.gemini/skills`, or `.agents/skills` | Supported by Gemini CLI skill discovery | Ask Gemini CLI to activate `lvgl-preview` | Layout validated; Gemini CLI not installed here | GitHub `skills install` requires a published repository. |

See `docs/compatibility.md` for official sources and the evidence behind this matrix.

## Troubleshooting

Read `skills/lvgl-preview/references/troubleshooting.md`. Common causes are an unconfigured CMake build, missing SDL2, multiple display/configuration matches, a wrong executable path, or a physical hardware issue being mistaken for a desktop preview issue.

## Security considerations

Review `SECURITY.md` before installing the skill. Build systems execute project-defined commands. The preview scripts use argument lists instead of shells, do not print secrets, do not collect telemetry, and use reversible local backups. Never run a project build or executable without authorization.

## Development and testing

```sh
scripts/validate.sh
scripts/smoke-test.sh
```

The tests use a lightweight fixture and do not require SDL2 or a real LVGL simulator. For an end-to-end check, use the local LVGL simulator documented by the target project and record the manual environment in the issue or release review.

## Contributing and releases

See `CONTRIBUTING.md`. Releases use Semantic Versioning and Keep a Changelog. The initial release target is `v0.1.0`; no release or public repository is created by the local build.

## License and acknowledgements

Licensed under the MIT License; see `LICENSE`. The workflow is informed by the Agent Skills open standard and LVGL’s native simulator patterns. LVGL, OpenAI Codex, Claude Code, GitHub Copilot, Cursor, Gemini CLI, SDL, and Waveshare are referenced only for compatibility context and are not endorsing this project.
