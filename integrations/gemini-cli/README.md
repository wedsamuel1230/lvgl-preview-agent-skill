# Gemini CLI

Install to a user or workspace skill directory:

```sh
scripts/install.sh --agent gemini --scope user
scripts/install.sh --agent gemini --scope project
```

The user target is `~/.gemini/skills/lvgl-preview`; the workspace target is `.gemini/skills/lvgl-preview`. Gemini CLI also discovers `.agents/skills`. When this repository has a public URL, its documented `gemini skills install` command can be used instead. Ask Gemini CLI to activate `lvgl-preview`; the user-facing invocation syntax is client-version dependent.
