# Architecture

## Single source of truth

The canonical skill is `skills/lvgl-preview/`. It contains one `SKILL.md`, scripts, focused references, assets, and evaluation prompts. Vendor documentation in `integrations/` explains how to expose that same directory; it does not copy the instructions.

```text
Agent -> discovers canonical SKILL.md -> reads references on demand
                                  \
                                   -> runs local preview scripts
                                       -> project .lvgl-preview state/log/backup
```

## Safety boundary

The preview script operates on an explicitly selected local project root. It refuses paths outside that root, refuses ambiguous source/configuration matches, uses argument-list subprocesses, and stores exact backups before changing files. A failed build, early process exit, or `NO-GO` restores the touched files.

The script deliberately does not flash hardware, run arbitrary project wrappers, infer driver pins, or assert panel correctness. A future backend should implement the same discovery, authorization, state, and hardware-boundary contracts.

## Why no MCP server

LVGL Preview does not require a persistent service or remote tool interface. A local CLI with deterministic files, subprocess arguments, and a rollback record is smaller, easier to audit, and portable across agents. An MCP server would add a network/process surface without improving the core preview workflow.

## Runtime state

`.lvgl-preview/` belongs to the selected target project, not this repository. It contains a run state, JSONL evidence ledger, logs, decision record, and backups. The repository’s `.gitignore` prevents accidental inclusion when the repository itself is used as a target.
