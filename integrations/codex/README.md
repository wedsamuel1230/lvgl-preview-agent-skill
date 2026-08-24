# OpenAI Codex

Codex uses filesystem skills. Install the canonical directory with:

```sh
scripts/install.sh --agent codex --scope user
```

For project-local use:

```sh
scripts/install.sh --agent codex --scope project
```

The adapter targets `~/.codex/skills` for explicit Codex user installation and `.agents/skills` for project installation. Ask Codex to use `lvgl-preview` when previewing an LVGL display. Codex plugin behavior is not claimed by this adapter.
