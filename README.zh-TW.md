<div align="center">

# agent-continue

**讓多個 AI 接力開發同一個專案時，別再每次換工具都從頭當「人肉復讀機」。**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="深夜檯燈下，幾個像素小機器人圍繞工作台傳遞發光交接卷軸" width="820" />

</div>

---

## 這套工具是怎麼被逼出來的

我是一位獨立遊戲開發者——正在做一款復古 3D 像素風中式民俗規則怪談恐怖遊戲 [**《幸福里 404：夜間抄表守則》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)。平時我只負責出點子、定節奏和驗收手感，真正寫程式幾乎全靠一群 AI Agent 輪流接力。

用著用著，很快就撞上讓人崩潰的日常：

每個 Agent 的額度、收費和擅長領域都不一樣。寫到一半 Claude Code 額度見底了；切去 Codex 補核心邏輯；換到 Antigravity 調 3D 渲染；有時還得請 DeepSeek 順文案。但每次打開新對話視窗，新來的 Agent 永遠像剛失憶一樣熱情地問我：

> 「你好！請問這個專案是什麼？用了什麼技術棧？我們現在做到哪裡了？」

改到一半的結構、工作區裡二十幾個未提交的檔案、之前為什麼拍板不換引擎……每次都要從頭解釋一遍，真的比自己寫程式還累。

於是我把替自己遊戲整理的交接規範，打包成了一個**零依賴、MIT 授權、任何人都能無條件拿去用的 `/continue` 工具包** —— 這就是 `agent-continue`。

---

## 45 秒宣傳片預覽（含中英文配音原片）

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45秒宣傳片預覽：額度歸零痛點、/continue 接力、Obsidian 同步與守衛鉤子" width="760" />
</a>

**[觀看 / 下載 1080p60 中文原片（中文配音）](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · **[English 1080p60 原片（英文配音）](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## 有沒有用它，體感差多少？

<div align="center">
<img src="./assets/before-after.jpg" alt="左邊：舊機器人電量歸零趴窩，新機器人面對毛線團滿頭問號；右邊：遞交亮晶晶的交接便條後，新機器人秒懂開工，開發者悠閒喝咖啡" width="820" />
</div>

| 以前硬著頭皮換 Agent | 現在用 `/continue` 接力 |
| :--- | :--- |
| 額度歸零 → 開新工具 → 花十分鐘重貼目錄、講技術棧、解釋「為什麼不用 Unity」。 | 新視窗輸入 `/continue`（或 `$continue`），2 分鐘內讀完 4 份小檔案 + `git status` 直接接棒開工。 |
| 新 Agent 好心辦壞事，一上來又問早就淘汰的方案。 | 已拍板決策和原因都釘死在 `CONTEXT.md`，明文禁止重複發問。 |
| 上一段對話突然當機或額度燒乾，沒來得及總結。 | `HANDOFF.md` 嚴格壓在 300 字內、每個小階段順手更新，還有 `git status` 自動核對兜底。 |

---

## 秘密其實就這 5 張「小紙條」

我不想把幾千行聊天紀錄整坨塞進下一個模型的上下文（既燒 Token 又容易分心），只讓它們維護 5 份極輕的文件：

```text
你的專案/
├── AGENTS.md      # 通用家規：開場先讀記憶、做完階段順手更新、不准重複問已定案的事
├── CLAUDE.md      # 給 Claude Code 看的單行路標
├── CONTEXT.md     # 專案介紹、技術棧、核心玩法/流程、目前進度、關鍵決策與原因
├── TASKS.md       # doing / todo / done 三欄清單，每條寫清下一步具體動作
└── HANDOFF.md     # 嚴格 <= 300 字交接單：進度 / 改動檔案 / 下一步 / 卡點與失敗法 / 已知 Bug
```

把 `HANDOFF.md` 當成夜班同事下班前貼在螢幕邊的一張便利貼——接班的人不用翻完整個倉庫，掃一眼便條和背景板就能接著往下寫。

---

## 10 秒裝好（零依賴，只需 Node.js >= 18）

完全開源、MIT 授權，個人專案或商業工作流都能無條件直接用。

### 方式一：一行指令裝好（全域 Skill + 防忘寫守衛鉤子）

**Windows (PowerShell)：**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### 方式二：用 `skills` CLI 只裝 `/continue` 技能（不動鉤子）
```bash
npx skills add waitaoxiao985/agent-continue
```

### 方式三：Clone 到本機安裝
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # 若只要技能不要自動鉤子，改用 --no-hooks
```

---

## 平常怎麼用最順手

### 1. 替任何現有或新專案開荒
在任意專案打開 Agent 直接輸入：
```text
/continue init
```
如果你也用 Obsidian 管理筆記，加上參數即可：
```text
/continue init --obsidian
```
Agent 會先真實掃描程式碼現況（不編造，不確定標 `[待確認]`），自動保留原本 `AGENTS.md` 的規則，再依你的語言建好 5 份檔案。

> 偏好從終端機直接生成範本？可執行：`node bin/cli.mjs init 你的專案路徑 --obsidian --lang zh`（或 `--lang en`）。

### 2. 額度用完了，換下一個 Agent 接手
在同一個資料夾打開新工具：

| 切換對象 | 第一句發什麼 | 背後會做什麼 |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | 自動讀 `AGENTS.md` → `CONTEXT.md` → `HANDOFF.md` → `TASKS.md` + `git status`，10 行內簡報後開工。 |
| **Claude Code** | `/continue` | 沿著 `CLAUDE.md` 讀 `AGENTS.md` 與交接記憶，無縫接盤。 |
| **Codex** | `$continue` | （或 `/skills` 選 `continue`），與其他工具共用同一份全域技能。 |
| **Cursor / Windsurf / OpenClaw** | `/continue` | 安裝時偵測到目錄就會自動掛載連結。 |
| **DeepSeek / 網頁端** | 貼上提示句 | 讓它先讀 `AGENTS.md`、`CONTEXT.md`、`HANDOFF.md`、`TASKS.md` 並總結下一步再動手。 |

---

## 彩蛋 1：在 Obsidian 改筆記，就等於改 Agent 的記憶

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="三個像素小機器人透過金色絲線同時讀取桌面上發光的紫色 Obsidian 筆記本" width="820" />
</div>

我平時習慣在 Obsidian 裡梳理待辦與靈感，懶得同時維護兩份筆記。

開啟 `--obsidian` 後，`CONTEXT.md`、`TASKS.md`、`HANDOFF.md` 會放在專案 `docs/` 裡（附帶 `docs/INDEX.md` 總索引），並與根目錄**直接連結為同一份實體檔案**：
- **Windows**：NTFS 硬連結（免系統管理員權限）。
- **macOS / Linux**：符號連結（`ln -s`）。

用 Obsidian 打開 `docs/` 當作 Vault，邊喝咖啡邊調整 `TASKS.md` 並存檔，所有 AI Agent 下一秒讀到的就是最新記憶。

---

## 彩蛋 2：專治「寫完程式拍拍屁股走人」的守衛鉤子

<div align="center">
<img src="./assets/hook-guard.jpg" alt="一隻寫完程式背著小書包想偷溜的像素機器人，被機械臂輕輕拎住圍巾，指向桌上標著紅驚嘆號的清單" width="820" />
</div>

AI 常幹完活就開心地說「搞定了！」，然後把 `HANDOFF.md` 忘得一乾二淨。

所以套件裡附了跨平台的 `PostToolUse` + `Stop` 守衛腳本（`hooks/handoff-guard.mjs`），支援 **Antigravity** 與 **Claude Code**：
- **只管啟用交接的專案**：沒有 `HANDOFF.md` 的專案完全不干擾。
- **純聊天零誤觸**：單純提問、讀檔或只改記憶文件本身，絕不會攔截。
- **提醒一次、不死循環**：只有在該輪修改了專案程式碼卻忘記更新 `HANDOFF.md` 時，結束前才提醒一次（自動配合專案中英文）。
- **可逆備份**：安裝前自動備份原設定為 `.handoff-guard.bak`，跑 `node bin/cli.mjs uninstall` 即可無損拆掉。

---

## 常用 CLI 指令

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

跑自動化測試：
```bash
npm test
```

---

如果這個小工具也幫你省下深夜一次次「前情提要」的力氣，歡迎 Star 或 Fork；若你也喜歡復古中式民俗恐怖遊戲，歡迎看看催生出它的原作：[**《幸福里 404：夜間抄表守則》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)。

[MIT License](./LICENSE) — 獻給每一位自己帶隊指揮 AI 開發的創作者。
