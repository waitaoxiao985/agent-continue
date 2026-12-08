<div align="center">

# agent-continue

**Chuyển gậy tiếp sức giữa các AI agent mà không cần giải thích lại dự án từ đầu lúc 2 giờ sáng.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Ba chú robot pixel art dễ thương đang chuyền cuộn giấy bàn giao phát sáng quanh bàn làm việc đêm khuya" width="820" />

</div>

---

## Vì sao mình làm công cụ này (một câu chuyện ngắn)

Mình là một nhà làm game indie độc lập. Khi làm tựa game kinh dị pixel cổ điển [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), mình chủ yếu lên ý tưởng và định hướng, còn đội ngũ AI agent luân phiên viết code.

Và mọi thứ cứ lặp lại một vòng luẩn quẩn:

Một agent hết hạn mức ngay giữa lúc refactor cảnh 3D. Model khác debug shader tốt hơn, model thứ ba viết test nhanh hơn. Thế là mình chuyển từ **Claude Code** sang **Codex**, **Antigravity**, hay **DeepSeek** — và agent mới luôn chào bằng sự mất trí nhớ hoàn toàn:

> *"Chào bạn! Bạn có thể cho mình biết dự án này làm gì, dùng tech stack nào và chúng ta đang làm tới đâu không?"*

Lần thứ 50. Lúc 2 giờ sáng. Với 20 file chưa commit nằm trong `git status`.

**Mình chán cảnh làm bộ nhớ tạm bằng cơm rồi.** Vậy nên mình đóng gói chính quy trình bàn giao của game thành `agent-continue`: một bộ công cụ nhỏ gọn, không phụ thuộc thư viện ngoài, giấy phép MIT cho mọi người tải về dùng miễn phí.

---

## Video Demo 45 Giây

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Xem trước 45 giây: hết quota, chuyển tiếp /continue, đồng bộ Obsidian và hook canh gác" width="760" />
</a>

**[Xem / Tải Video 1080p60 Đầy Đủ (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Bản tiếng Trung 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Trước và Sau khi dùng

<div align="center">
<img src="./assets/before-after.jpg" alt="Bên trái: robot cạn pin 0% và robot mới bối rối trước đống len rối. Bên phải: bàn giao tờ giấy vàng gọn gàng trong khi lập trình viên thư thái uống cà phê" width="820" />
</div>

| Không có `agent-continue` | Có `/continue` |
| :--- | :--- |
| Hết quota → mở công cụ khác → mất 10 phút copy-paste cấu trúc, stack và giải thích lại các quyết định cũ. | Gõ `/continue` (hoặc `$continue`) → agent mới đọc 4 file nhỏ + `git status` và bắt nhịp lại trong dưới 2 phút. |
| Agent mới hỏi lại những thứ đã chốt xong từ lâu. | Các quyết định đã chốt và lý do nằm cố định trong `CONTEXT.md`. |
| Phiên trước bị ngắt trước khi kịp tóm tắt. | `HANDOFF.md` giữ <= 120 từ và cập nhật sau mỗi chặng nhỏ, kèm phục hồi bằng `git status`. |

---

## Bộ nhớ 5 file gọn nhẹ

```text
du-an-cua-ban/
├── AGENTS.md      # Quy tắc chung: đọc bộ nhớ khi mở phiên, cập nhật khi xong chặng/thoát, không hỏi lại việc đã chốt
├── CLAUDE.md      # Chỉ dẫn 1 dòng cho Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Dự án là gì, tech stack, luồng cốt lõi, tiến độ thực tế và LÝ DO chọn giải pháp
├── TASKS.md       # Danh sách doing / todo / done (mỗi việc một dòng rõ bước tiếp theo)
└── HANDOFF.md     # Đúng <= 120 từ: tiến độ, file đã sửa, bước kế tiếp, điểm kẹt, lỗi đã biết
```

---

## Cài đặt trong 10 giây (0 phụ thuộc, Node.js >= 18)

### Cách A: Một dòng lệnh (Skill + Hook chống quên)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Cách B: `skills` CLI (chỉ cài Skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Cách C: Clone về máy
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # dùng --no-hooks nếu chỉ muốn cài skill
```

---

## Cách mình dùng hằng ngày

### 1. Khởi tạo cho bất kỳ dự án nào
Mở repo trong agent và gõ:
```text
/continue init
```
Nếu dùng thêm đồng bộ Obsidian (`docs/`):
```text
/continue init --obsidian
```
Agent sẽ quét đúng thực tế code (không bịa, chỗ nào chưa chắc đánh dấu `[TBD]`), giữ nguyên quy tắc `AGENTS.md` có sẵn và tạo bộ nhớ bằng ngôn ngữ của bạn.

*(Từ terminal: `node bin/cli.mjs init /duong-dan/du-an --obsidian --lang en` hoặc `--lang zh`)*

### 2. Đổi agent khi hết quota

| Agent | Lệnh nhập | Cách hoạt động |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Đọc `AGENTS.md`, bộ nhớ & `git status`, tóm tắt trong <= 10 dòng. |
| **Claude Code** | `/continue` | Đi theo `CLAUDE.md` → `AGENTS.md` và tiếp tục ngay. |
| **Codex** | `$continue` | (hoặc `/skills` → `continue`). Dùng chung skill cục bộ. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Tự liên kết nếu phát hiện khi cài đặt. |
| **DeepSeek / Chat Web** | Dán prompt mở đầu | Nhờ đọc trước `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md`, `TASKS.md`. |

---

## Điểm cộng 1: Sửa ghi chú trong Obsidian = sửa trí nhớ của Agent

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Ba chú robot pixel art cùng đọc chung một cuốn sổ Obsidian phát sáng qua những sợi chỉ vàng" width="820" />
</div>

Với `--obsidian`, `CONTEXT.md`, `TASKS.md` và `HANDOFF.md` nằm trong `docs/` (Obsidian vault kèm `docs/INDEX.md`) và được liên kết vật lý với thư mục gốc (NTFS hardlink trên Windows không cần quyền admin; symlink trên macOS/Linux). Lưu trong Obsidian là mọi agent thấy ngay lập tức.

---

## Điểm cộng 2: Hook canh gác chống quên

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Một chú robot định lén rời đi sau khi code xong bị cánh tay máy giữ nhẹ khăn quàng và chỉ lại vào bảng kiểm tra" width="820" />
</div>

Hook đa nền tảng `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) cho **Antigravity** và **Claude Code**:
- Hoàn toàn im lặng ở các repo không có `HANDOFF.md`.
- Không kích hoạt khi chỉ hỏi đáp hoặc đọc code.
- Chỉ nhắc **một lần duy nhất** (không lặp vô hạn) nếu có sửa code mà quên cập nhật `HANDOFF.md`.
- Tự sao lưu `.handoff-guard.bak` trước khi sửa JSON và gỡ sạch bằng `node bin/cli.mjs uninstall`.

---

## Các lệnh CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Chạy kiểm thử:
```bash
npm test
```

---

Nếu công cụ này giúp bạn đỡ phải giải thích lại codebase lúc 2 giờ sáng thêm một lần nào nữa, cứ tự nhiên dùng nhé! Và nếu thích game kinh dị dân gian pixel cổ điển, ghé xem tựa game đã thôi thúc mình tạo ra nó: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
