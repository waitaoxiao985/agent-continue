<div align="center">

# agent-continue

**把项目交给多个 AI 接力开发时，别再每次换工具都从头当“人肉复读机”了。**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="深夜台灯下，几个像素小机器人围绕工作台传递发光交接卷轴" width="820" />

</div>

---

## 这套东西是怎么折腾出来的

我是一个独立游戏开发者——更准确地说，我在做一款复古 3D 像素风中式民俗规则怪谈恐怖游戏 [**《幸福里 404：夜间抄表守则》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)。平时我只负责出点子、定玩法和把关效果，具体写代码全靠一群 AI Agent 接力干活。

用着用着，很快撞上了特别崩溃的现实：

每个 Agent 的额度、长处和收费都不一样。写着写着 Claude Code 额度见底了；切去 Codex 写一段核心逻辑；再去 Antigravity 调 3D 渲染；有时候还想用 DeepSeek 改点文案。可每次刚打开新窗口，新来的 Agent 永远像刚失忆一样热情地问我：

> “你好！请问这个项目是做什么的？用了什么技术栈？我们现在做到哪一步了？”

改到一半的项目、工作区里挂着的二十几个未提交文件、之前拍板定过为什么不换引擎……全得从头再解释一遍。次数多了，真的比自己写代码还累。

于是我给自己攒了一套“小纸条交接协议”，又把它做成了一个 **零依赖、MIT 协议、所有人都能无条件拿去用的 `/continue` 工具包** —— 这就是 `agent-continue`。

---

## 45 秒宣传片预览（含中英文配音原片）

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45秒宣传片预览：额度归零痛点、/continue 接力、Obsidian 同步与守卫钩子" width="760" />
</a>

**[观看 / 下载 1080p60 中文原片（中文配音）](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · **[English 1080p60 原片（英文配音）](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## 用不用它，体感差多少？

<div align="center">
<img src="./assets/before-after.jpg" alt="左边：旧机器人电量归零趴窝，新机器人面对乱毛线团满头问号；右边：递交一张亮晶晶的交接便签后，新机器人秒懂开工，开发者端着咖啡歇着" width="820" />
</div>

| 以前硬着头皮切 Agent | 现在用 `/continue` 接力 |
| :--- | :--- |
| 额度耗尽 → 换个工具 → 花十分钟重新贴目录、讲技术栈、解释“为什么不用 Unity”。 | 新窗口敲一句 `/continue`（或 `$continue`），2 分钟内读完 4 份小文件 + `git status`，直接拿过接力棒开工。 |
| 新 Agent 经常好心办坏事，上来又问一遍早已否定掉的方案。 | 已拍板决策和原因都钉在 `CONTEXT.md` 里，明文禁止重复发问。 |
| 上个对话突然卡死或断电，根本没来得及写总结。 | `HANDOFF.md` 严格控制在 300 字以内、每个小阶段就顺手落盘，外加 `git status` 自动核对兜底。 |

---

## 秘密其实就这 5 张“小纸条”

我不喜欢把几千行聊天记录一股脑塞给新模型（既费 Token 又容易走神）。我只让它们在项目里维护 5 份极轻的文本：

```text
你的项目/
├── AGENTS.md      # 通用家规：开场先读记忆、做完小阶段顺手更新、不准重复问已定方案
├── CLAUDE.md      # 给 Claude Code 看的单行路标（"规则详见 AGENTS.md。"）
├── CONTEXT.md     # 项目是啥、技术栈、核心玩法/流程、做到哪了、关键决策和为什么这么定
├── TASKS.md       # doing / todo / done 三栏清单，每条一行写清下一步具体动作
└── HANDOFF.md     # 严格 <= 300 字交接单：进度 / 改动文件 / 下一步 / 卡点与失败尝试 / 已知 Bug
```

可以把 `HANDOFF.md` 想象成夜班同事下班前贴在显示器边框上的一张便签纸——接班的人不用翻完整个仓库，扫一眼便签和背景板就能接着往下拧螺丝。

---

## 10 秒装好（零依赖，只需 Node.js >= 18）

完全开源、MIT 协议，不需要装任何 npm 第三方库，个人项目或商业项目都能直接用。

### 方式一：一行命令全自动装好（全局 Skill + 防忘写钩子）

**Windows (PowerShell)：**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### 方式二：用 `skills` CLI 只装 `/continue` 技能（不动钩子）
```bash
npx skills add waitaoxiao985/agent-continue
```

### 方式三：克隆到本地安装
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # 如果只想要技能不要自动钩子，改成 --no-hooks
```

---

## 日常怎么用最顺手

### 1. 给任何一个现有/新项目开荒
在任意项目里打开一个 Agent，直接发：
```text
/continue init
```
如果你也用 Obsidian 管理笔记，加个参数就行：
```text
/continue init --obsidian
```
Agent 会先老老实实扫描你的代码现状（不编造，拿不准的标 `[待确认]`），自动保留你原本写在 `AGENTS.md` 里的规范，然后顺着你的语言把 5 份小文件铺好。

> 更喜欢在命令行一次性生成？也可以直接跑：`node bin/cli.mjs init 你的项目路径 --obsidian --lang zh`（英文项目改 `--lang en`）。

### 2. 额度用完了，换下一个 Agent 接着干
在同一个项目目录下打开新工具：

| 你切到了谁 | 第一句话发什么 | 背后发生了什么 |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | 自动读 `AGENTS.md` → `CONTEXT.md` → `HANDOFF.md` → `TASKS.md` + `git status`，10 行内汇报完直接干。 |
| **Claude Code** | `/continue` | 顺着 `CLAUDE.md` 读 `AGENTS.md` 和交接三件套，无缝接盘。 |
| **Codex** | `$continue` | （或者 `/skills` 选 `continue`），指向同一份全局技能文件。 |
| **Cursor / Windsurf / OpenClaw** | `/continue` | 安装时只要检测到本机目录就会自动接上。 |
| **DeepSeek / 网页端** | 粘贴这句即可 | `先按 AGENTS.md 读取 CONTEXT.md、HANDOFF.md 和 TASKS.md，告诉我当前进度和下一步计划再动手。` |

---

## 彩蛋 1：在 Obsidian 里改笔记，就等于改 Agent 的记忆

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="三个像素小机器人通过金色丝线同时读取桌面上那本发光的紫色 Obsidian 笔记本" width="820" />
</div>

我平时喜欢在 Obsidian 里梳理待办和想法，实在懒得维护两份笔记。

所以加了 `--obsidian` 选项后，`CONTEXT.md`、`TASKS.md`、`HANDOFF.md` 会放在项目 `docs/` 目录里（外加一张 `docs/INDEX.md` 总索引），再和根目录**直接绑定为同一份文件**：
- **Windows**：用 NTFS 硬链接（不需要管理员权限）。
- **macOS / Linux**：用软链接（`ln -s`）。

打开 Obsidian 把项目里的 `docs/` 当作 Vault，一边喝咖啡一边删改 `TASKS.md`，按一下 `Ctrl+S`——所有 AI Agent 下一步读到的就已经是你刚改好的最新记忆了。

---

## 彩蛋 2：专治“改完代码拍屁股走人”的守卫钩子

<div align="center">
<img src="./assets/hook-guard.jpg" alt="一只刚敲完代码背着小书包想偷偷溜走的像素机器人，被机械钩子温柔地拎住围巾，另一只小手指向桌上标着红感叹号的交接清单" width="820" />
</div>

AI 什么都好，就是经常干完活热情地说一句“全部搞定啦！”，然后把 `HANDOFF.md` 忘得一干二净。

所以我在套装里顺手写了一个跨平台的 `PostToolUse` + `Stop` 守卫脚本（`hooks/handoff-guard.mjs`），支持 **Antigravity** 和 **Claude Code**：
- **只管开了交接的项目**：仓库里没有 `HANDOFF.md` 时完全隐身，绝对不打扰你平时其他项目。
- **纯聊天不瞎拦**：问问题、读代码、或者只改了任务文档本身，都不会触发提醒。
- **温柔提醒一次、绝不死循环**：只有当这一轮真的改了项目代码、却忘了更新 `HANDOFF.md` 时，结束前才会拉住它补写一次（自动识别你项目用的是中文还是英文），补完立刻放行。
- **安全可后悔**：安装前会自动把原有 `hooks.json` / `settings.json` 备份成 `.handoff-guard.bak`，执行 `node bin/cli.mjs uninstall` 会干干净净拆掉自己的配置，绝不动你的其他设置。

---

## 常用命令行工具箱

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]   # 一键体检：检查 Skill 链接、钩子 JSON 和 Obsidian 硬链接是否同步
```

本地跑自动化测试：
```bash
npm test
```

---

如果这个小工具正好也帮你省下了深夜里一次又一次的“前情提要”，欢迎 Star、Fork 或按自己习惯随便改造；如果你也喜欢中式复古像素风规则怪谈恐怖游戏，欢迎顺路看看把它“逼”出来的源头作品：[**《幸福里 404：夜间抄表守则》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)。

[MIT License](./LICENSE) — 献给所有一个人带着一群 AI 折腾项目的独立开发者。
