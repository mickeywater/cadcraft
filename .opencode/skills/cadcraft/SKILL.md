---
name: CADCraft
description: Drive CADCraft CAD (draw, edit, dimension, inspect, render DXF/DWG) via MCP tools or cadcraft-cli
---

# CADCraft — agent workflow

CADCraft is headless-first. Prefer MCP tools (`cadcraft_*`); fall back to
`cadcraft-cli` for batch jobs. Full refs:
https://raw.githubusercontent.com/storytold/cadcraft/main/docs/mcp.md
https://raw.githubusercontent.com/storytold/cadcraft/main/docs/cli.md

## Draw / edit
- `command_line {"text": "line 0,0 @10,0 @0,5 c"}` — type like a person; space = Enter.
- `execute {"command": "<id>", "params": {...}}` — exact JSON form; `list_commands {"filter":"dim"}` for ids.
- Chain handles: `--cmd 'viewport.set {"handle":"{last}","scale":1}'` (CLI) — `{last}` = prior handle.

## Verify every change (both steps, in order)
1. `inspect_drawing {}` — counts, extents, layers; `query_entities` for specifics.
2. `render {}` — look at the PNG before calling it done.

## Files
- `open {"path":"..."}`, `save {"path":"..."}` (.svg/.png/.pdf = export, drawing kept).
- CLI: `cadcraft-cli info` (check `skipped`/`readNotes`), `convert` (extents fit),
  `run --export` (current view if zoom/pan changed, else extents).
- Framing: `--window x0,y0,x1,y1` exact rect; `zoom {"mode":"object"}` after select.
- Exit codes: 0 ok, 1 failed, 2 usage. Errors/warnings → stderr; `mcp` speaks MCP on stdout only.

## Limits
- No C++/ActiveX plugins; LISP core + `command`/`get…` mostly runs (APPLOAD).
- Unmodelled entities are dropped on save — check `info` notes first.
- `screenshot`/`ui_click` exist only bridged (`cadcraft-cli mcp --connect …`).
