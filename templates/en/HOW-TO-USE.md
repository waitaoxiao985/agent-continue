# Multi-Agent Handoff Guide

## 1. Start Flow (Any Agent)
- **Antigravity / Claude Code**: type `/continue`
- **Codex**: type `$continue` or `/skills` -> `continue`
- **Web / API Chat**: paste `Read AGENTS.md, CONTEXT.md, HANDOFF.md, and TASKS.md, summarize current status and next steps, then confirm before editing.`

## 2. Auto-Save & End Flow
- Agents update `HANDOFF.md` and `TASKS.md` after milestones and before exiting.
- If `handoff-guard` hooks are installed (Antigravity / Claude Code), trying to finish after editing code without updating `HANDOFF.md` triggers an automatic reminder once.
- Before switching tools manually, send `/continue handoff`.

## 3. Obsidian Sync (When `--obsidian` Enabled)
- Open the project's `docs/` folder as an Obsidian vault.
- `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` in root and `docs/` are linked to the same file.
