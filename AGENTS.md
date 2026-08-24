# Repository instructions

- Keep `skills/lvgl-preview/SKILL.md` compliant with the portable Agent Skills specification.
- Treat the scripts as safety-sensitive: no shell interpolation, secret collection, telemetry, or destructive rollback commands.
- Preserve one canonical skill; adapters must remain thin and documented.
- Run `scripts/validate.sh` and `scripts/smoke-test.sh` after behavior changes.
- Do not publish, push, create a public repository, or create a release without explicit maintainer authorization.
