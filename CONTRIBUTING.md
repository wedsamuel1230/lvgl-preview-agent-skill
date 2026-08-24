# Contributing

Thanks for improving `lvgl-preview`.

## Before opening a pull request

1. Keep the canonical instructions in `skills/lvgl-preview/SKILL.md` portable and concise.
2. Put vendor-specific behavior in `integrations/` or focused references; do not duplicate the full skill.
3. Do not add personal paths, credentials, telemetry, generated binaries, or proprietary assets.
4. Add or update a fixture test for behavior changes.
5. Run `scripts/validate.sh` and `scripts/smoke-test.sh`.

## Changes to preview behavior

Document the supported project shape, safety boundary, rollback behavior, and the exact verification command. Do not claim a physical display or touch controller works from an SDL preview.

## Commit and release style

Use small, descriptive commits. Update `CHANGELOG.md` for user-visible changes. Releases use Semantic Versioning and are prepared by a maintainer after CI passes; this repository does not publish releases automatically.
