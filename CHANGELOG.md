# Changelog

All notable changes to this project are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Planned

- Additional adapters for non-SDL LVGL simulator backends.

## [0.1.0] - 2026-08-24

### Added

- Portable `lvgl-preview` Agent Skill with progressive-disclosure references.
- Reversible native SDL preview, explicit `OK`/`NO-GO` decision, and rollback tooling.
- Codex, Claude Code, GitHub Copilot, Cursor, and Gemini CLI installation guidance.
- Local installers, validation, smoke tests, CI configuration, and community health files.

### Changed

- Removed machine-specific paths and the unsafe `git checkout` rollback behavior from the source material.

### Limitations

- The native backend supports projects exposing `sdl_hal_init(width, height)` and `LV_COLOR_DEPTH`.
- A desktop preview never verifies physical hardware.
