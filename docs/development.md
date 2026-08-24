# Development

## Local checks

Run:

```sh
scripts/validate.sh
scripts/smoke-test.sh
```

The checks use only Python’s standard library and local shell tools. Optional `shellcheck` and `markdownlint` checks run when installed; their absence is reported rather than hidden.

## End-to-end manual check

Use a real native LVGL simulator only after reviewing its build files. Run the dry run, authorize the build, launch the preview, inspect the window, then record `OK` or `NO-GO`. Confirm the backup contents and restored hashes after rejection.

## Release checklist

- [ ] Confirm license holder and year.
- [ ] Review the complete diff for personal paths, secrets, proprietary assets, and unsupported claims.
- [ ] Run validation and smoke tests on macOS and Linux.
- [ ] Test at least one supported Agent Skills client.
- [ ] Test Claude local plugin loading if plugin distribution is desired.
- [ ] Update `CHANGELOG.md`, `CITATION.cff`, and `.claude-plugin/plugin.json` together.
- [ ] Obtain explicit owner, repository name, visibility, and publication approval.
- [ ] Only then create or push a GitHub repository and prepare `v0.1.0`.
