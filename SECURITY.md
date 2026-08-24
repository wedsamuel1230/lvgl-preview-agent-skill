# Security policy

## Scope

This project contains agent instructions and local scripts that can inspect and build a user-selected LVGL project. It does not collect telemetry or transmit project data.

## Safe use

- Review the project build files before authorizing a build; CMake and compiler configuration can execute arbitrary local commands.
- Use the script’s dry run before a mutating preview.
- Do not pass secrets in command-line arguments, logs, issue reports, or skill content.
- Keep `.lvgl-preview/` runtime state out of public commits when it contains local paths.
- Do not use a desktop preview as evidence of hardware safety or correctness.

## Reporting a vulnerability

Do not open a public issue for a security vulnerability. Use GitHub’s private vulnerability reporting feature when this repository is hosted publicly. Until a repository owner and private contact are configured, preserve the report privately and do not disclose it publicly. Include reproduction steps, affected version, impact, and a minimal proof of concept without credentials.

## Supported versions

The latest release receives security fixes. Older versions should be upgraded before reporting a suspected issue.
