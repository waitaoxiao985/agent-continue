<div align="center">

# agent-continue

**Estafet antar agen AI coding tanpa harus menjelaskan ulang proyekmu dari nol jam 2 pagi.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Tiga robot pixel art lucu saling mengoper gulungan handoff yang menyala di meja kerja tengah malam" width="820" />

</div>

---

## Cerita Singkat Kenapa Alat Ini Dibuat

Saya kreator indie solo. Saat membangun game horor piksel retro Tiongkok saya, [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), tugas saya terutama membawa ide dan arah game—sementara kru agen AI yang bergantian menulis kodenya.

Di situlah masalah klasik selalu muncul:

Kuota satu agen habis tepat di tengah refactor 3D. Model lain lebih jago debugging shader, yang ketiga lebih cepat untuk UI dan tes. Jadi saya pindah dari **Claude Code** ke **Codex**, **Antigravity**, atau **DeepSeek**—lalu agen baru itu menyapa dengan amnesia total:

> *"Halo! Bisa ceritakan proyek ini tentang apa, pakai tech stack apa, dan kita lagi ngerjain bagian mana?"*

Untuk ke-50 kalinya. Jam 2 pagi. Saat ada 20 file belum di-commit di `git status`.

**Saya capek jadi papan klip manusia.** Jadi sistem estafet yang saya pakai untuk game itu saya rapikan menjadi `agent-continue`—kit mungil, nol dependensi, berlisensi MIT yang bebas dipakai siapa saja tanpa syarat.

---

## Demo Video 45 Detik

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Pratinjau 45 detik: kuota 0%, estafet /continue, sinkronisasi Obsidian, dan hook penjaga" width="760" />
</a>

**[Tonton / Unduh Video 1080p60 Lengkap (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Versi Mandarin 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Sebelum vs. Sesudah

<div align="center">
<img src="./assets/before-after.jpg" alt="Kiri: robot kehabisan baterai 0% dan robot baru bingung melihat benang kusut. Kanan: operan catatan emas rapi sementara developer santai minum kopi" width="820" />
</div>

| Tanpa `agent-continue` | Dengan `/continue` |
| :--- | :--- |
| Kuota habis → buka alat lain → buang 10 menit copas path, tech stack, dan alasan desain. | Ketik `/continue` (atau `$continue`) → agen baru baca 4 file kecil + `git status`, langsung lanjut dalam < 2 menit. |
| Agen baru menanyakan ulang keputusan yang sudah dikunci. | Keputusan final dan alasannya tersimpan rapi di `CONTEXT.md`. |
| Sesi sebelumnya putus sebelum sempat merangkum. | `HANDOFF.md` dijaga <= 120 kata dan diperbarui tiap milestone, plus pemulihan lewat `git status`. |

---

## Memori 5 File yang Ringkas

```text
proyekmu/
├── AGENTS.md      # Aturan utama: baca memori saat mulai, perbarui saat selesai/milestone, jangan ulang tanya hal final
├── CLAUDE.md      # Penunjuk 1 baris untuk Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Ringkasan proyek, stack, alur inti, progres nyata, dan ALASAN keputusan
├── TASKS.md       # Daftar doing / todo / done (satu baris jelas per tugas)
└── HANDOFF.md     # Ketat <= 120 kata: status, file diubah, langkah berikutnya, kendala, bug
```

---

## Pasang dalam 10 Detik (0 Dependensi, Node.js >= 18)

### Opsi A: Satu Baris (Skill + Hook Anti-Lupa)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Opsi B: `skills` CLI (Skill Saja)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Opsi C: Clone & Install Lokal
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # pakai --no-hooks jika hanya ingin skill
```

---

## Cara Pakai Sehari-hari

### 1. Inisialisasi proyek apa saja
Buka repo di agen AI lalu kirim:
```text
/continue init
```
Atau sekalian sinkronisasi Obsidian (`docs/`):
```text
/continue init --obsidian
```
Agen memindai fakta repo (tidak mengarang; bagian belum pasti ditandai `[TBD]`), menjaga aturan lama `AGENTS.md`, dan menulis file dalam bahasamu.

*(Dari terminal: `node bin/cli.mjs init /path/proyek --obsidian --lang en` atau `--lang zh`)*

### 2. Pindah agen saat kuota habis

| Agen | Perintah | Cara Kerja |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Membaca `AGENTS.md`, file memori & `git status`, merangkum <= 10 baris. |
| **Claude Code** | `/continue` | Mengikuti `CLAUDE.md` → `AGENTS.md` lalu langsung lanjut. |
| **Codex** | `$continue` | (atau `/skills` → `continue`). Memakai skill lokal yang sama. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Terhubung otomatis saat instalasi jika terdeteksi. |
| **DeepSeek / Web Chat** | Tempel prompt | Minta membaca `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md`, dan `TASKS.md` dulu. |

---

## Bonus 1: Edit Memori Agen Langsung di Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Tiga robot pixel art membaca bersamaan dari buku catatan Obsidian bercahaya melalui benang emas" width="820" />
</div>

Dengan `--obsidian`, `CONTEXT.md`, `TASKS.md`, dan `HANDOFF.md` berada di `docs/` (vault Obsidian dengan `docs/INDEX.md`) dan tertaut fisik ke root proyek (NTFS hardlink di Windows tanpa admin; symlink di macOS/Linux). Simpan di Obsidian, semua agen langsung melihat perubahannya.

---

## Bonus 2: Hook Penjaga Anti-Lupa

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Robot yang mencoba menyelinap keluar setelah ngoding ditangkap lembut oleh lengan mekanik yang menunjuk kembali ke checklist" width="820" />
</div>

Hook lintas platform `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) untuk **Antigravity** dan **Claude Code**:
- Diam total di proyek tanpa `HANDOFF.md`.
- Tidak pernah mengganggu tanya jawab biasa atau pembacaan file.
- Mengingatkan **cukup sekali** (tanpa loop) jika kode diubah tetapi `HANDOFF.md` lupa diperbarui.
- Membuat cadangan `.handoff-guard.bak` dan bersih dilepas dengan `node bin/cli.mjs uninstall`.

---

## Perintah CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Jalankan tes:
```bash
npm test
```

---

Kalau alat ini menyelamatkanmu dari sesi menjelaskan ulang jam 2 pagi, silakan pakai sesuka hati! Dan kalau kamu suka horor piksel retro, mampir juga ke game yang memicu lahirnya alat ini: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
