<div align="center">

# agent-continue

**Pass the baton between AI coding agents without losing your mind (or re-explaining your project at 2 AM).**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Late-night AI agents passing a glowing handoff scroll baton around an indie developer's desk" width="820" />

</div>

---

## Why I Built This (A Quick Story)

I'm a solo indie creator. When I build my retro-pixel Chinese horror game, [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), I'm mostly the director—I bring the game ideas, pacing, and taste, and a rotating crew of AI agents writes the actual code.

And that's where things used to fall apart.

One agent's quota hits zero right in the middle of refactoring a 3D scene. Another model is way better at debugging shaders, while a third is faster (or free) for writing UI and tests. So I'd switch from **Claude Code** to **Codex**, **Antigravity**, or **DeepSeek**—and the brand-new agent would cheerfully greet me with:

> *"Hi! I'd love to help. Could you tell me what this project is, what tech stack it uses, and what we're working on?"*

For the 50th time. At 2 AM. While I had 20 uncommitted files sitting in `git status`.

**I got tired of playing human clipboard.** So I turned the exact handoff system I built for my own game into `agent-continue`—a tiny, zero-dependency, MIT-licensed kit anyone can drop into any project in 10 seconds.

---

## 45-Second Video Demo

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45s promo preview showing quota 0%, /continue handoff, Obsidian sync, and Stop guard hook" width="760" />
</a>

**[Watch / Download Full 1080p60 Video (English + Voice-over)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[中文版 1080p60 原片 (中文配音)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Before vs. After

<div align="center">
<img src="./assets/before-after.jpg" alt="Left: 0% quota robot slumped and new robot confused by tangled yarn. Right: smooth sticky-note handoff while developer enjoys coffee." width="820" />
</div>

| Without `agent-continue` | With `/continue` |
| :--- | :--- |
| Claude runs out of quota → open Codex → spend 10 minutes pasting file paths, tech stack, and "why we didn't use Unity." | Type `/continue` (or `$continue`) → the new agent reads 4 tiny files + `git status` and picks up the baton in under 2 minutes. |
| New agent forgets what was already decided and asks *"Should we switch frameworks?"* again. | Locked architectural choices live in `CONTEXT.md`—agents are banned from re-asking settled decisions. |
| Previous session crashes or runs out of tokens before summarizing. | `HANDOFF.md` stays <= 120 words and updates at every small milestone, backed up by `git status` recovery. |

---

## How the 5-File Memory Works

Instead of dumping giant 3,000-line chat logs into the next model's context window, `agent-continue` leaves a crisp desk note:

```text
your-project/
├── AGENTS.md      # House rules: read memory on start, update on milestone/exit, never re-ask locked choices
├── CLAUDE.md      # One-line sign pointing Claude Code to AGENTS.md
├── CONTEXT.md     # What this project is, stack, core loop, real progress, and WHY decisions were made
├── TASKS.md       # Clean doing / todo / done checklist (one actionable line per task)
└── HANDOFF.md     # Strictly <= 120 words (or <= 300 CJK chars): status, changed files, next step, blockers, bugs
```

Think of `HANDOFF.md` as a sticky note taped to the monitor when the night shift clocks out. Any fresh agent can read it + `CONTEXT.md` and immediately know what's half-finished without scanning the whole repo.

---

## Grab It in 10 Seconds

Zero npm dependencies. Just Node.js `>= 18` (and completely free & MIT-licensed for any personal or commercial workflow).

### Option A: One-Line Installer (Skill + Anti-Forget Hooks)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Option B: `skills` CLI (Skill Only, No Hooks)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Option C: Clone & Install Locally
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # or --no-hooks if you only want the /continue skill
```

---

## How I Actually Use It Every Day

### 1. Bootstrap any project (even mid-chaos)
Open a repo in your favorite agent and just say:
```text
/continue init
```
Or if you want Obsidian `docs/` vault sync turned on:
```text
/continue init --obsidian
```
The agent scans what actually exists in your repo (never inventing features—uncertainties get marked `[TBD]`), preserves any rules already inside `AGENTS.md`, and sets up the 5 files in your language.

*(Prefer doing it from the terminal? Run `node bin/cli.mjs init /path/to/repo --obsidian --lang en` or `--lang zh`.)*

### 2. Switching agents when quotas run out
Open the next tool in the same folder:

| Tool | What I Type | How It Works |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Auto-loads `AGENTS.md`, reads the handoff, checks `git status`, briefs you in <= 10 lines. |
| **Claude Code** | `/continue` | Reads `CLAUDE.md` → `AGENTS.md` + handoff files, picks right up. |
| **Codex** | `$continue` | (Or `/skills` → `continue`). Uses the exact same skill file via local link. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Auto-linked when detected on your machine during `install`. |
| **DeepSeek / Web Chat** | Paste the starter prompt | *"Read AGENTS.md, CONTEXT.md, HANDOFF.md, and TASKS.md, tell me the current status and next steps, then wait for confirmation."* |

---

## Bonus 1: Edit Agent Memory Inside Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Three pixel robots reading from the exact same glowing Obsidian notebook via golden threads" width="820" />
</div>

I didn't want to manage one set of notes for myself in Obsidian and another set of `.md` files for AI agents.

When you initialize a project with `--obsidian`, `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` live inside `docs/` (your Obsidian vault, with `docs/INDEX.md` as the front page) and are **physically linked** to the project root:
- **Windows (NTFS)**: Uses hardlinks (no Administrator prompt needed).
- **macOS / Linux**: Uses symlinks (`ln -s`).

Open `docs/` in Obsidian, tweak your `TASKS.md` checklist over coffee, hit save—every AI agent immediately sees your edits with zero sync scripts.

---

## Bonus 2: The Anti-Forget Guard Hook

<div align="center">
<img src="./assets/hook-guard.jpg" alt="A sneaky pixel robot trying to exit after coding gets gently caught by a hook-arm pointing back at the glowing checklist" width="820" />
</div>

Agents are polite—right up until they finish editing 12 files, say *"All done!"*, and completely forget to update `HANDOFF.md`.

So `agent-continue` ships with a tiny cross-platform `PostToolUse` + `Stop` guard (`hooks/handoff-guard.mjs`) for **Antigravity** and **Claude Code**:
- **Never bothers normal projects**: stays completely silent if the repo doesn't have `HANDOFF.md`.
- **Never triggers on pure Q&A**: reading files, chatting, or editing docs alone won't trigger it.
- **No infinite loops**: if code files were touched in that turn without updating `HANDOFF.md`, it gently taps the robot on the shoulder **once** (matching your `HANDOFF.md` language, EN or 中文), then steps aside.
- **Non-destructive**: backs up existing `hooks.json` / `settings.json` to `.handoff-guard.bak` before merging, and `node bin/cli.mjs uninstall` cleanly removes only its own hooks.

---

## Handy CLI Commands

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]   # checks skill links, hook JSON health, and Obsidian hardlink sync
```

Run tests:
```bash
npm test
```

---

If this saves you from explaining your codebase one more time at 2 AM, feel free to fork it, tweak the templates, or star the repo—and if you like retro-pixel Chinese folklore horror, check out the game that forced me to build it: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE) — built for solo builders and multi-agent explorers everywhere.
