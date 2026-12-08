# 多 Agent 协作规范（AGENTS）

> **所有 AI Agent（Claude Code / Codex / DeepSeek / Antigravity / Cursor 等）开工前必读。**

## 0. 跨 Agent 交接与沟通铁律
1. **开场必读**：每次新会话开始，先读 `CONTEXT.md`、`TASKS.md`、`HANDOFF.md`（若根目录不存在则读 `docs/` 下同名文件）。
2. **阶段与收尾必更**：每完成一个独立功能/修复或准备结束本轮代码改动时，主动顺手原地更新 `HANDOFF.md`（**严格 ≤ 300 字**，只写 5 项）与 `TASKS.md`（`doing` / `todo` / `done`），不要等用户催促。
3. **沟通铁律**：全程使用中文沟通；不要重复询问 `CONTEXT.md` 里已经拍板定好的事。
4. **防分叉编辑**：修改 `CONTEXT.md`、`TASKS.md`、`HANDOFF.md` 时请原地编辑（避免删旧重建破坏与 `docs/` 的硬链接/软链接）。
