---
name: continue
description: >-
  Cross-agent seamless handoff and checkpoint recovery (/continue, $continue).
  Use when switching AI agents (Claude Code, Codex, Antigravity, Cursor, DeepSeek),
  resuming unfinished work, initializing project memory (/continue init), or saving
  a concise handoff before ending a session (/continue handoff, /continue 交接).
---

# Universal Agent Handoff (`/continue`)

Zero-fluff protocol to resume unfinished work across any AI coding agent in under 2 minutes without re-explaining your project.

> **Language Rule**: Always reply and write project memory files in the **user's language** (Chinese if the user writes Chinese; English if English, etc.).

## Mode Selection

- **`/continue` or `/continue <focus>`** (default) → Run **1. Resume Work**.
- **`/continue init` (or `/continue init --obsidian`)** → Run **2. Initialize Project Memory**.
- **`/continue handoff` / `/continue save` / `/continue 交接`** → Run **3. Save Handoff**.

---

## 1. Resume Work (Default)

1. **Read memory & rules in order** (do not blindly scan the whole repo):
   - Root `AGENTS.md` (or `CLAUDE.md` / `GEMINI.md`), then `CONTEXT.md`, `HANDOFF.md`, `TASKS.md`.
   - If missing at root, check `docs/CONTEXT.md`, `docs/HANDOFF.md`, `docs/TASKS.md`.
2. **Verify live workspace state**:
   - If inside a Git repo, run `git status -sb` and `git diff --stat` to verify `HANDOFF.md` against actual uncommitted work.
   - If `HANDOFF.md` is missing or stale (e.g., previous agent ran out of quota mid-turn), treat live `git status` + `TASKS.md` as ground truth and note any mismatch.
3. **Fallback for uninitialized repos**:
   - If neither `CONTEXT.md` nor `HANDOFF.md` exists, inspect `README.md`, project manifest (`package.json`, `pyproject.toml`, `Cargo.toml`, etc.), and `git log -n 5 --oneline`, summarize facts briefly, and ask if the user wants you to run `/continue init`.
4. **Deliver a crisp briefing (<= 10 lines)**:
   - **Current state**: baseline + uncommitted changes.
   - **Next 1–3 actions**: aligned with `HANDOFF.md`, `TASKS.md`, and any extra `<focus>` passed with `/continue`.
   - **Open `[TBD]` / `[待确认]` items**: ask only genuinely undecided things; **never re-ask architecture, stack, or rules already locked in `CONTEXT.md`**.
   - If the user already gave an explicit action in `/continue <focus>` and there are no blockers, start executing right away; otherwise confirm before editing.
5. **Milestone auto-save**:
   - After completing any independent feature/fix (or before ending a code-editing turn), update `HANDOFF.md` and `TASKS.md` **in-place** proactively.

---

## 2. Initialize Project Memory (`/continue init`)

1. **Scan facts first**: inspect repo layout, manifest, README, `git status -sb`, `git log -n 10 --oneline`, and recent test/build health if verifiable. Mark anything uncertain as `[TBD]` / `[待确认]`; never fabricate.
2. **Create core memory files** (following [references/templates.md](./references/templates.md)):
   - `AGENTS.md`: universal rules (read `CONTEXT.md` + `TASKS.md` + `HANDOFF.md` on start; update `HANDOFF.md` + `TASKS.md` on milestone/exit; match user's language; never re-ask locked decisions). **If `AGENTS.md` already exists, prepend Section 0 and preserve all existing project rules.**
   - `CLAUDE.md`: single-line pointer (`See AGENTS.md.` / `规则详见 AGENTS.md。`).
   - `CONTEXT.md`: project summary, tech stack, core workflow/gameplay, real current status, and locked decisions ("why").
   - `TASKS.md`: three sections (`doing` / `todo` / `done`), one actionable task per line.
   - `HANDOFF.md`: **strictly <= 300 CJK chars (or <= 120 English words)** covering only 5 items: where we are, files touched, next step, blockers & failed attempts, known bugs.
   - `HOW-TO-USE.md`: start, handoff, and agent-switching instructions.
3. **Optional Obsidian sync (`--obsidian` or existing `docs/` vault)**:
   - Place canonical `CONTEXT.md`, `TASKS.md`, `HANDOFF.md` inside `docs/` plus `docs/INDEX.md` as vault entry point.
   - Link root ↔ `docs/` without breaking Git or Obsidian:
     - **Windows (NTFS, no admin needed)**: `New-Item -ItemType HardLink -Path <file> -Target "docs\<file>"`
     - **macOS / Linux**: `ln -sf docs/<file> <file>`
   - Warn agents to edit **in-place** so hardlinks are not broken by delete-and-recreate writes.

---

## 3. Save Handoff (`/continue handoff` / `/continue 交接`)

1. **Edit `HANDOFF.md` in-place** (never delete/recreate; keep **<= 300 CJK chars or <= 120 EN words**):
   - 1) Where we are, 2) Files changed, 3) Next concrete step, 4) Blockers & failed attempts, 5) Known bugs.
2. **Edit `TASKS.md` in-place**: sync `doing` / `todo` / `done`.
3. **Verify**: check `git status -sb`; if `docs/` links exist and look diverged, check `fsutil hardlink list HANDOFF.md` (Windows) or `ls -l HANDOFF.md` (macOS/Linux). Confirm handoff is ready.
