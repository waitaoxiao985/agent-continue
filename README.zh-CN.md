# agent-continue（跨 Agent 无缝接力套件）

[English](./README.md) | [简体中文](./README.zh-CN.md)

**告别每次换 AI Agent 都要从头解释项目背景的痛苦。**

`agent-continue` 是一套零第三方依赖、MIT 协议开源的跨 Agent 交接工作流与 `/continue` 全局技能，适配 **Antigravity、Claude Code、Codex、Cursor、Windsurf、OpenClaw、DeepSeek**，内置标准记忆协议、Obsidian `docs/` 双向同步，以及可选的防忘写 `Stop` 守卫钩子。

---

## 解决什么问题

当你因为额度、限流或模型特长在不同 Agent 之间切换时，新 Agent 完全不知道做到哪了。`agent-continue` 用 5 份精简文件 + 1 个 `/continue` 命令让任何新 Agent 在 2 分钟内无缝接手：

1. **`AGENTS.md`** — 通用铁律（开场必读记忆、阶段/结束必更新、全程同语种、不重复问已定事项）。
2. **`CLAUDE.md`** — 给 Claude Code 的单行入口（`规则详见 AGENTS.md。`）。
3. **`CONTEXT.md`** — 项目定位、技术栈、核心玩法/流程、当前真实进度、已拍板决策及原因。
4. **`TASKS.md`** — `doing` / `todo` / `done` 三栏待办清单，每条写清下一步动作。
5. **`HANDOFF.md`** — 严格 **≤ 300 字**的交接单，只写 5 项：做到哪了、改了哪些文件、下一步做什么、卡点与失败尝试、已知 Bug。

可选 **Obsidian Vault 同步**：把 `CONTEXT.md`、`TASKS.md`、`HANDOFF.md` 通过硬链接（Windows NTFS，无需管理员权限）或软链接（macOS/Linux）与 `docs/` 绑定，在 Obsidian 里改笔记就等于改 Agent 的记忆。

---

## 一键安装（零依赖，需 Node.js >= 18）

### 方式一：一行命令安装（全局 Skill + 防忘写钩子）

**Windows (PowerShell)：**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

> 若只想装 `/continue` 技能、不想配置系统钩子，可下载后执行 `node bin/cli.mjs install --no-hooks`。

### 方式二：`skills` CLI（仅装 Skill）
```bash
npx skills add waitaoxiao985/agent-continue
```

### 方式三：克隆本地安装
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks
```

---

## 各 Agent 调用方式

| Agent | 开场接力 | 保存交接 | 规则加载方式 |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `/continue` | 改代码后自动提醒（`Stop` 钩子）或 `/continue 交接` | 自动读取 `AGENTS.md` |
| **Claude Code** | `/continue` | 改代码后自动提醒（`Stop` 钩子）或 `/continue 交接` | `CLAUDE.md` -> `AGENTS.md` |
| **Codex** | `$continue` 或 `/skills` 选 `continue` | `/continue 交接` | 自动读取 `AGENTS.md` |
| **Cursor / Windsurf / OpenClaw** | `/continue` | `/continue 交接` | 读取 `AGENTS.md` |
| **DeepSeek / 网页端** | 发送：`先按 AGENTS.md 读取 CONTEXT.md、HANDOFF.md 和 TASKS.md，告诉我当前进度和下一步再动手。` | 结束前让其更新 `HANDOFF.md` 与 `TASKS.md` | 对话提示 |

---

## 给任意项目初始化交接体系

### 方法 A：直接在对话里让 Agent 自动扫描生成（推荐）
打开任意已有项目或新项目，发给 Agent：
```text
/continue init
```
若使用 Obsidian 打开 `docs/` 管理笔记，发：
```text
/continue init --obsidian
```
Agent 会先真实扫描项目现状（不编造，不确定标 `[待确认]`），再按你的语言生成完整记忆文件，且会自动保留原有 `AGENTS.md` 中的工程规范。

### 方法 B：命令行生成模板
```bash
# 中文模板 + Obsidian docs/ 硬/软链接同步
node bin/cli.mjs init /path/to/your-project --obsidian --lang zh

# 英文模板
node bin/cli.mjs init /path/to/your-project --obsidian --lang en
```

---

## 防忘写守卫钩子说明（`hooks/handoff-guard.mjs`）

安装器会自动把脚本复制到 `~/.agents/hooks/handoff-guard.mjs`，并安全合并进 Antigravity（`~/.gemini/config/hooks.json`）与 Claude Code（`~/.claude/settings.json`）：

- **绝不打扰普通项目**：只有当项目存在 `HANDOFF.md` 或 `docs/HANDOFF.md` 时才启用。
- **纯聊天零误触**：只提问、只读文件、只改 `TASKS.md`/`AGENTS.md` 等记忆文档都不会触发。
- **单次防死循环提醒**：当某轮改了代码文件却没更新 `HANDOFF.md` 时，`Stop` 会自动提醒一次（语言自动匹配项目 `HANDOFF.md` 中英文），绝不死循环。
- **安全可逆**：修改原 JSON 配置前自动备份 `.handoff-guard.bak`，执行 `node bin/cli.mjs uninstall` 会无损清理。

---

## 常用命令速查

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

运行本地单元测试：
```bash
npm test
```

## 开源协议

[MIT](./LICENSE) — 任何人均可无条件下载、修改并用于自己的项目与任意 Agent 工作流。
