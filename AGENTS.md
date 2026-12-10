# AGENTS.md

This repo is OpenCode wiring for CADCraft, not CADCraft source. It holds `opencode.json` (MCP server), `.opencode/skills/cadcraft/SKILL.md` (agent workflow), and `cadcraft-opencode-install-guide.md` (verified install reference). No app code, build, tests, or lint.

## Setup

- Requires `cadcraft-cli` on `PATH` (`which cadcraft-cli`; v0.17.1 verified). MCP entry is `["cadcraft-cli", "mcp"]` over stdio — see `opencode.json:2-12`. No auth, no port.
- GUI-bridge mode is opt-in only: start `cadcraft --control 7979`, then `cadcraft-cli mcp --connect 127.0.0.1:7979`. `--connect` fails closed (never falls back to headless). `screenshot` / `ui_click` exist only in bridge mode.
- Skill file must stay exactly `.opencode/skills/cadcraft/SKILL.md` with a `description` frontmatter field, or discovery breaks. ID comes from the path (`cadcraft`).

## How to work

- Prefer MCP tools (`cadcraft_*`); fall back to `cadcraft-cli` for batch jobs. Load the workflow with the `skill` tool or `@cadcraft` — full detail lives in the skill, not here.
- Verify every drawing change in order: `inspect_drawing` (counts/extents/layers; `query_entities` for specifics), then `render` (look at the PNG before calling it done).
- `save` to `.svg`/`.png`/`.pdf` exports only — the drawing stays open. CLI equivalents: `cadcraft-cli info` (always check `skipped`/`readNotes` before saving — unmodelled entities are dropped on save), `convert` (fits model-space extents), `run --export` (current view if zoom/pan changed, else extents).
- CLI I/O contract (`docs/cli.md`): exit `0` ok / `1` failed / `2` usage. Results on stdout (`info`/`commands` pretty JSON, `--compact` for one line; `run` one JSON line per `--cmd`); errors/warnings/`wrote …` on stderr; `mcp` speaks MCP on stdout only. `{last}` in a `--cmd` value substitutes the prior handle.
- `command_line` types like a person (space = Enter, e.g. `line 0,0 @10,0 @0,5 c`). For exact JSON form use `execute` + `list_commands` catalog. Coordinates are drawing units, y up.
- Headless Linux notes: needs coverage font for CJK/Arabic (`fonts-noto-cjk`, or `CADCRAFT_FONTALT`/`CADCRAFT_FONTFALLBACK`); settings/logs at `~/.config/cadcraft/` (override `CADCRAFT_CONFIG_DIR`; logs in `logs/cadcraft.log`). Diagnose with `RUST_LOG=debug`.
- Put process scripts in `./.tmp/` (create it if missing); keep the repo root clean.

## Don't

- Don't add build/test/lint config — there is nothing to build here.
- Don't duplicate the skill or install guide into new docs; edit them in place. Keep this file to wiring/gotchas agents would otherwise guess wrong.
