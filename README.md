# agent-continue

[English](./README.md) | [简体中文](./README.zh-CN.md)

**Stop re-explaining your project every time you switch AI coding agents.**

`agent-continue` is a zero-dependency, MIT-licensed cross-agent handoff system and `/continue` skill for **Antigravity, Claude Code, Codex, Cursor, Windsurf, OpenClaw, and DeepSeek**. It gives every agent a consistent memory protocol, an Obsidian-compatible `docs/` vault sync, and optional anti-forget `Stop` guard hooks.

---

## Why This Exists

When you switch across agents because of rate limits, quotas, or model strengths, the new agent starts cold. `agent-continue` solves this with 5 tiny files and 1 slash command (`/continue`):

1. **`AGENTS.md`** — Universal project rules (read memory on start, update on milestones/exit, never re-ask locked decisions).
2. **`CLAUDE.md`** — One-line pointer for Claude Code (`See AGENTS.md.`).
3. **`CONTEXT.md`** — Project summary, stack, core design, real current progress, and *why* key decisions were made.
4. **`TASKS.md`** — Actionable `doing` / `todo` / `done` checklist.
5. **`HANDOFF.md`** — Ultra-lean handoff note (`<= 120 words` / `<= 300 CJK chars`) covering only 5 items: status, files changed, next step, blockers/failed attempts, and known bugs.

Optional **Obsidian Vault Sync**: keep `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` linked inside `docs/` (+ `docs/INDEX.md`). Editing notes in Obsidian immediately updates the files every agent reads.

---

## Quick Install (Zero Dependencies, Node.js >= 18)

### Option 1: One-Line Installer (Skill + Auto-Guard Hooks)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

> Want **skill only** without editing `hooks.json` / `settings.json`? Pass `--no-hooks`:
> - Clone & run `node bin/cli.mjs install --no-hooks`

### Option 2: `skills` CLI (Skill Only)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Option 3: Manual Clone
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks
```

---

## Using `/continue` Across Agents

| Agent | How to Resume | How to Save Handoff | Rules Auto-Loaded |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `/continue` | Auto-reminded on code edits (`Stop` hook) or `/continue handoff` | `AGENTS.md` |
| **Claude Code** | `/continue` | Auto-reminded on code edits (`Stop` hook) or `/continue handoff` | `CLAUDE.md` -> `AGENTS.md` |
| **Codex** | `$continue` or `/skills` -> `continue` | `/continue handoff` (or prompt) | `AGENTS.md` |
| **Cursor / Windsurf / OpenClaw** | `/continue` (when installed) | `/continue handoff` | `AGENTS.md` |
| **DeepSeek / Web Chat** | Paste: `Read AGENTS.md, CONTEXT.md, HANDOFF.md, and TASKS.md, then summarize status and next steps.` | Ask it to update `HANDOFF.md` & `TASKS.md` | Manual prompt |

---

## Bootstrapping Any Project

### Method A: Inside Any Agent Chat
Open any project (new or mid-flight) and run:
```text
/continue init
```
Or with Obsidian `docs/` vault sync:
```text
/continue init --obsidian
```
The agent scans your repo facts (never inventing unverified details), marks unknowns `[TBD]`, and populates `AGENTS.md`, `CLAUDE.md`, `CONTEXT.md`, `TASKS.md`, `HANDOFF.md`, and `HOW-TO-USE.md` in your language.

### Method B: From Terminal (Starter Templates)
```bash
# English templates
node bin/cli.mjs init /path/to/your-project --obsidian --lang en

# Chinese templates
node bin/cli.mjs init /path/to/your-project --obsidian --lang zh
```

---

## How the Anti-Forget Hook Works (`hooks/handoff-guard.mjs`)

Installed optionally to `~/.agents/hooks/handoff-guard.mjs` and wired non-destructively into Antigravity (`~/.gemini/config/hooks.json`) and Claude Code (`~/.claude/settings.json`):

- **Zero impact on unrelated projects**: does nothing unless the project has `HANDOFF.md` or `docs/HANDOFF.md`.
- **Zero false alarms on Q&A**: pure chat, reading files, or editing memory docs alone never triggers a reminder.
- **One-shot reminder**: if code files were edited in a turn without updating `HANDOFF.md`, `Stop` reminds the agent once (matching the language of `HANDOFF.md`), and never loops (`continuationActive` / `stop_hook_active` guarded).
- **Safe backups**: installer creates `.handoff-guard.bak` before touching existing config JSON and cleanly removes only its own entries on `uninstall`.

---

## CLI Reference

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Run tests locally:
```bash
npm test
```

## License

[MIT](./LICENSE) — free for anyone to download, modify, and use in any project or agent workflow.
