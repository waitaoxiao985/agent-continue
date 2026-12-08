# Project Agent Rules

> Universal instructions for all AI agents (Claude Code, Codex, Antigravity, Cursor, DeepSeek, etc.).

## 0. Cross-Agent Handoff Rules
1. **Read First**: At the start of every session, read `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` (check `docs/` if absent at root).
2. **Update on Milestones & Exit**: After finishing an independent feature/fix or before ending a code-editing session, update `HANDOFF.md` (strictly <= 120 words, 5 items only) and `TASKS.md` in-place without waiting to be asked.
3. **Communication**: Reply in the user's language. Never re-ask decisions already locked in `CONTEXT.md`.
4. **Preserve Links**: Edit `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` in-place (avoid delete-and-recreate) so `docs/` links stay intact.
