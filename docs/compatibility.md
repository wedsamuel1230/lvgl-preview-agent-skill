# Compatibility research

Research date: 2026-08-24. Sources below are official specifications or first-party documentation. No vendor marketplace, public repository, or release was contacted or modified.

## Portable Agent Skills

Source: [Agent Skills specification](https://agentskills.io/specification)

- A skill is a directory containing `SKILL.md`; `scripts/`, `references/`, and `assets/` are conventional optional directories.
- `SKILL.md` requires YAML frontmatter with `name` and `description`.
- `name` is 1–64 characters, lowercase alphanumeric plus hyphens, and must match the parent directory.
- `description` is 1–1024 characters and should explain both capability and activation context.
- `license`, `compatibility`, `metadata`, and experimental `allowed-tools` are optional. Vendor-specific fields should not be required by the canonical skill.
- Progressive disclosure is expected: metadata at discovery, concise instructions on activation, and supporting resources on demand.

This repository keeps the canonical frontmatter to portable fields and uses vendor manifests/adapters outside the skill body.

## OpenAI Codex

Sources: [Codex skills documentation](https://developers.openai.com/codex/skills/), [Codex source documentation pointer](https://github.com/openai/codex/blob/main/docs/skills.md), and [Codex repository skill examples](https://github.com/openai/codex/tree/main/.codex/skills).

- Codex supports the Agent Skills format and discovers skills from filesystem skill roots.
- The official Codex repository demonstrates `.codex/skills` as a project-local convention.
- The local/global installer targets `~/.codex/skills` for explicit Codex installation and also supports the portable `~/.agents/skills` root.
- Codex plugin behavior is intentionally not asserted here because the official web page was not accessible to the local HTTP client during research. This repository does not invent a Codex plugin manifest.

Status: skill layout tested locally; Codex application invocation and plugin installation untested in this checkout.

## Claude Code

Sources: [Claude Code skills](https://code.claude.com/docs/en/skills) and [Claude Code plugins](https://code.claude.com/docs/en/plugins).

- Personal skills live in `~/.claude/skills/<skill-name>/SKILL.md`; project skills live in `.claude/skills/<skill-name>/SKILL.md`.
- `description` drives automatic selection; skills can also be invoked directly with `/<skill-name>`.
- A plugin can contain `skills/<skill-name>/SKILL.md` and may use `.claude-plugin/plugin.json` for plugin identity, description, and version.
- `claude --plugin-dir <path>` is the documented local development/test path; marketplace installation is a separate distribution step.
- Claude accepts the portable Agent Skills frontmatter fields; Claude-only fields should remain outside the canonical portability contract.

Status: `.claude-plugin/plugin.json` and skill layout validated locally; Claude CLI and marketplace behavior untested.

## GitHub Copilot

Sources: [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Adding skills to Copilot cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills), and [Adding skills to Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

- Copilot supports the Agent Skills open standard.
- Project skills can live in `.github/skills`, `.claude/skills`, or `.agents/skills`.
- Personal skills can live in `~/.copilot/skills` or `~/.agents/skills`.
- GitHub CLI can discover/install skills from GitHub when a repository URL exists; this local repository has no public URL yet.
- Automatic invocation is client-controlled; the canonical description is the portable trigger surface.

Status: portable layout validated locally; Copilot service and `gh skill` installation untested.

## Cursor

Sources: [Cursor Agent Skills](https://cursor.com/docs/skills) and [Cursor plugins](https://cursor.com/docs/plugins).

- Cursor documents Agent Skills as an open standard and supports `SKILL.md` directories with scripts and references.
- Project roots include `.agents/skills/` and `.cursor/skills/`; user-level roots include `~/.agents/skills/` and `~/.cursor/skills/`.
- Cursor can discover nested project skills and scope them to the relevant directory.
- Cursor supports installing skills from GitHub repository links; no public URL is assumed here.
- This repository does not add a Cursor plugin manifest because the skill-only installation path is sufficient and a plugin manifest would be an unverified vendor-specific duplication.

Status: directory layout and documentation validated locally; Cursor application and marketplace behavior untested.

## Gemini CLI

Sources: [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/) and [Gemini CLI extensions](https://geminicli.com/docs/extensions/).

- User skills can live in `~/.gemini/skills/` or `~/.agents/skills/`.
- Workspace skills can live in `.gemini/skills/` or `.agents/skills/`; `.agents/skills` takes precedence within the same scope.
- Gemini CLI uses progressive disclosure and can list, enable, disable, link, and install skills; GitHub installation requires a repository URL.
- Extensions are a broader packaging mechanism. This project does not need a persistent service or extension, so it does not add a Gemini extension or MCP server.

Status: portable layout validated locally; Gemini CLI skill commands and extension packaging untested.

## GitHub repository practices

Sources: [GitHub repository best practices](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories), [default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file), and [Dependabot configuration](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-dependency-updates).

- GitHub recommends a README and repository license, and identifies citation, contribution, code-of-conduct, and security files as useful project expectations.
- GitHub recommends security features such as Dependabot alerts, secret scanning, push protection, and code scanning for public repositories.
- Community health files include `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue templates, and pull-request templates.
- The repository includes these files, a least-privilege CI workflow, and Dependabot configuration without enabling or publishing anything externally.

## Compatibility policy

“Tested” in the README means the local repository validator, fixture smoke tests, or a documented local command passed. It never means a vendor service or physical display was verified. Vendor application integrations are marked tested, experimental, or untested explicitly.
