# Starter Templates Reference

Use the matching language template when running `/continue init`. Keep `HANDOFF.md` strictly within **<= 300 CJK characters** or **<= 120 English words**.

---

## English Templates

### `CLAUDE.md`
```markdown
See AGENTS.md.
```

### `AGENTS.md` (Section 0 — prepend if file already exists)
```markdown
## 0. Cross-Agent Handoff Rules
1. **Start**: Read `CONTEXT.md`, `TASKS.md`, and `HANDOFF.md` first (check `docs/` if absent at root).
2. **Milestone & Exit**: After finishing a feature/fix or before ending a session, update `HANDOFF.md` (<= 120 words, 5 items only) and `TASKS.md` in-place.
3. **Communication**: Reply in the user's language. Never re-ask decisions already locked in `CONTEXT.md`.
4. **Link Safety**: Edit `CONTEXT.md`, `TASKS.md`, `HANDOFF.md` in-place to preserve hardlinks/symlinks with `docs/`.
```

### `HANDOFF.md`
```markdown
1. Status: <baseline + current uncommitted state>
2. Changed: <key files touched>
3. Next: <1-2 exact commands or edits>
4. Blockers/Failed: <none or what failed>
5. Known Bugs: <observed bugs or [TBD]>
```

### `TASKS.md`
```markdown
## doing
- [ ] <active task with exact next command/file>

## todo
- [ ] <queued task with concrete next step>

## done
- [x] <completed milestone>
```

---

## 中文模板

### `CLAUDE.md`
```markdown
规则详见 AGENTS.md。
```

### `AGENTS.md`（第 0 节 — 若文件已存在则插入顶部并保留原内容）
```markdown
## 0. 跨 Agent 交接与沟通铁律
1. **开场必读**：每次新会话先读 `CONTEXT.md`、`TASKS.md`、`HANDOFF.md`（根目录无则读 `docs/`）。
2. **阶段与收尾必更**：每完成一个独立功能/修复或结束本轮改动前，主动原地更新 `HANDOFF.md`（严格 ≤ 300 字，只写 5 项）与 `TASKS.md`。
3. **沟通铁律**：全程跟随用户语言沟通；不要重复询问 `CONTEXT.md` 已拍板定好的事。
4. **防分叉编辑**：原地修改三份记忆文件，避免删旧重建断开与 `docs/` 的链接。
```

### `HANDOFF.md`（严格 ≤ 300 字）
```markdown
1. 进度：<已提交基线 + 当前未提交改动状态>
2. 改动：<改了哪几个核心文件>
3. 下一步：<下一条具体命令或要改的地方>
4. 卡点与失败法：<无 / 试过失败的方法>
5. 已知 Bug：<已确认缺陷或 [待确认]>
```

### `TASKS.md`
```markdown
## doing
- [ ] <当前正在推进的任务 + 下一步具体动作>

## todo
- [ ] <后续待办 + 具体要做什么>

## done
- [x] <已完成里程碑>
```
