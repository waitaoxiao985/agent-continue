# 多 Agent 无缝接力使用说明（HOW TO USE）

## 一、开始流程（新开会话）
- **Antigravity / Claude Code**：直接发 `/continue`
- **Codex**：发送 `$continue` 或 `/skills` 选择 `continue`
- **DeepSeek / 网页端**：发 `先按 AGENTS.md 读取 CONTEXT.md、HANDOFF.md 和 TASKS.md，告诉我当前进度和下一步再动手。`

## 二、自动保存与结束流程
- Agent 每完成一个阶段或在代码改动轮结束前会主动原地更新 `HANDOFF.md`（≤ 300 字）和 `TASKS.md`。
- 若已安装 `handoff-guard` 钩子（Antigravity / Claude Code），改过代码却忘写 `HANDOFF.md` 会在结束前自动催促补上，纯聊天不触发。
- 手动切换工具前，可发 `/continue 交接` 兜底确认。

## 三、接入 Obsidian（如开启 `docs/` 同步）
- 用 Obsidian 打开项目 `docs/` 目录作为 Vault。
- `CONTEXT.md`、`TASKS.md`、`HANDOFF.md` 已与根目录链接同步，在 Obsidian 修改即等于改 Agent 记忆。
