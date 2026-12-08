<div align="center">

# agent-continue

**複数の AI エージェントを切り替えながら開発しても、毎回ゼロから説明し直さずに済む引き継ぎキット。**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="深夜のデスクで小さなピクセルロボットたちが光る引き継ぎバトンをリレーしているイラスト" width="820" />

</div>

---

## これを作ったきっかけ（ちょっとした実話）

私は個人のインディー開発者です。中華風レトロピクセルのルール系ホラーゲーム [**『幸福里 404』(scare_game)**](https://github.com/waitaoxiao985/scare_game) を作っているのですが、自分の役割はアイデアと方向性を出すこと。実際のコードは複数の AI エージェントにリレー形式で書いてもらっています。

ところが、ここでいつも同じ壁にぶつかりました。

ツールごとに利用枠（クォータ）も得意分野も違います。3D 周りの実装途中で Claude Code の制限が来て、Codex や Antigravity、DeepSeek に切り替える――すると、新しいエージェントは毎回まっさらな記憶でこう挨拶してきます。

> 「こんにちは！このプロジェクトの概要と技術スタック、今どこまで進んでいるか教えていただけますか？」

変更途中のファイルが 20 個以上ある深夜 2 時に、技術選定の理由まで毎回最初から説明し直すのは、自分でコードを書くより疲れます。

そこで自分のゲーム開発用に整えた「引き継ぎノート術」を、**依存ゼロ・MIT ライセンスで誰でも無条件に使える `/continue` キット**にまとめました。

---

## 45 秒プロモーション動画プレビュー

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45秒プロモ動画プレビュー：クォータ切れ、/continue 引き継ぎ、Obsidian 同期、ガードフック" width="760" />
</a>

**[1080p60 本編動画を視聴 / ダウンロード (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[中国語版 1080p60 (中文配音)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## 導入前と導入後の違い

<div align="center">
<img src="./assets/before-after.jpg" alt="左：バッテリー切れで座り込むロボットと毛糸玉の前で困惑する新ロボット。右：引き継ぎメモを渡されて笑顔で作業を始めるロボットとコーヒーを楽しむ開発者" width="820" />
</div>

| `agent-continue` なし | `/continue` あり |
| :--- | :--- |
| 制限到達 → 別ツールを開く → 毎回ディレクトリ構成や技術スタックをコピペして説明。 | 新しいチャットで `/continue`（または `$continue`）と打つだけ。4 つの小さなファイルと `git status` を読んで 2 分以内に再開。 |
| すでに決まった設計方針を新しい AI が忘れて「別エンジンに変えますか？」と聞き直す。 | 確定済みの決定事項は `CONTEXT.md` に固定。聞き直しをルールで禁止。 |
| 前回のセッションが要約する前に強制終了してしまう。 | `HANDOFF.md` を 120 語（日本語・中国語は約 300 文字）以内に保ち、節目のたびに自動更新＋`git status` で復旧。 |

---

## 仕組みは 5 つの小さなファイルだけ

数千行の会話ログを丸ごと渡す代わりに、モニターの端に貼る付箋のような最小限のメモだけをプロジェクトに置きます。

```text
your-project/
├── AGENTS.md      # 共通ルール：開始時に記憶を読む、節目・終了時に更新、決定事項を聞き直さない
├── CLAUDE.md      # Claude Code 用の 1 行ポインタ
├── CONTEXT.md     # プロジェクト概要、技術スタック、コア仕様、現在地、意思決定の理由
├── TASKS.md       # doing / todo / done の 3 列タスクリスト（1 行 1 タスク）
└── HANDOFF.md     # 厳守 120 語以内（約 300 字）：進捗 / 変更ファイル / 次の手 / 詰まり / 既知のバグ
```

---

## 10 秒でインストール（Node.js >= 18 のみ・外部依存ゼロ）

MIT ライセンスのため、個人・商用を問わず誰でも自由にダウンロードして使えます。

### 方法 A：ワンライナー（グローバル Skill + 書き忘れ防止フック）

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### 方法 B：`skills` CLI で Skill のみ導入
```bash
npx skills add waitaoxiao985/agent-continue
```

### 方法 C：クローンして手動導入
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # フック不要の場合は --no-hooks
```

---

## 普段の使い方

### 1. どんなプロジェクトでも即セットアップ
プロジェクトを開いてエージェントにこう送るだけです：
```text
/continue init
```
Obsidian の `docs/` 同期も使いたい場合は：
```text
/continue init --obsidian
```
エージェントが実際のリポジトリをスキャンし（推測や捏造は禁止、不明点は `[TBD]`）、既存の `AGENTS.md` を壊さずにあなたの言語で 5 つのファイルを作成します。

*(CLI からテンプレートを作りたい場合：`node bin/cli.mjs init /path/to/repo --obsidian --lang en` または `--lang zh`)*

### 2. クォータ切れで別エージェントへバトンタッチ

| 切り替え先 | 送るコマンド | 挙動 |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | `AGENTS.md` と引き継ぎファイル + `git status` を読み込み、10 行以内で状況を報告。 |
| **Claude Code** | `/continue` | `CLAUDE.md` → `AGENTS.md` を辿ってシームレスに作業再開。 |
| **Codex** | `$continue` | （または `/skills` → `continue`）同じグローバルスキルを参照。 |
| **Cursor / Windsurf / OpenClaw** | `/continue` | `install` 時に既存環境を検知して自動リンク。 |
| **DeepSeek / Web チャット** | 案内文を貼り付け | `AGENTS.md`・`CONTEXT.md`・`HANDOFF.md`・`TASKS.md` を先に読むよう指示。 |

---

## おまけ 1：Obsidian でメモを直せば、そのまま AI の記憶になる

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="机の上の光る Obsidian ノートから金の糸を通じて3体のロボットが同時に記憶を読むピクセルイラスト" width="820" />
</div>

人間用の Obsidian ノートと AI 用のファイルを二重管理するのは面倒なので、`--obsidian` を付けると `CONTEXT.md` / `TASKS.md` / `HANDOFF.md` を `docs/` 内に置き、プロジェクトルートと物理リンクします（Windows は権限不要の NTFS ハードリンク、macOS / Linux はシンボリックリンク）。

Obsidian で `docs/` を Vault として開き、`TASKS.md` を書き換えて保存すれば、すべてのエージェントが即座に最新の計画を読み込みます。

---

## おまけ 2：引き継ぎ忘れ防止ガードフック

<div align="center">
<img src="./assets/hook-guard.jpg" alt="コードを書いたあとこっそり帰ろうとするロボットの首根っこをフックアームが掴み、机のチェックリストを指差すコミカルなピクセルイラスト" width="820" />
</div>

AI は仕事を終えると満足して「完了しました！」と言い、`HANDOFF.md` の更新を忘れがちです。

そこで **Antigravity** と **Claude Code** 向けのクロスプラットフォーム `PostToolUse` + `Stop` フック（`hooks/handoff-guard.mjs`）を同梱しました：
- **`HANDOFF.md` がない普通のリポジトリには一切干渉しません。**
- **雑談やコード閲覧だけのターンでは誤作動しません。**
- **無限ループなし**：コードを編集したのに `HANDOFF.md` を更新せず終了しようとした時だけ、1 回だけ優しく促します（言語も自動判定）。
- **安全なバックアップ**：変更前に `.handoff-guard.bak` を作成し、`node bin/cli.mjs uninstall` で綺麗に元に戻せます。

---

## CLI コマンド一覧

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

テスト実行：
```bash
npm test
```

---

深夜の「前提説明ループ」から少しでも解放されたら嬉しいです。この仕組みを作るきっかけになった自作ホラーゲーム [**『幸福里 404』(scare_game)**](https://github.com/waitaoxiao985/scare_game) もぜひ覗いてみてください！

[MIT License](./LICENSE)
