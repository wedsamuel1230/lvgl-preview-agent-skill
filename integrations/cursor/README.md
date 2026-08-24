# Cursor

Install to a user or project Agent Skills directory:

```sh
scripts/install.sh --agent cursor --scope user
scripts/install.sh --agent cursor --scope project
```

The user target is `~/.cursor/skills/lvgl-preview`; the project target is `.cursor/skills/lvgl-preview`. Cursor also supports the portable `.agents/skills` roots. Ask Cursor to use `lvgl-preview` or invoke it with `/lvgl-preview` when supported by the active client version. No Cursor plugin manifest is added because the skill directory is the documented integration surface.
