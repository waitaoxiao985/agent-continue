<div align="center">

# agent-continue

**Reiche den Staffelstab zwischen deinen KI-Coding-Agenten weiter, ohne um 2 Uhr nachts dein Projekt wieder von vorn zu erklären.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Drei kleine Pixel-Art-Roboter geben an einem nächtlichen Schreibtisch eine leuchtende Übergabe-Schriftrolle weiter" width="820" />

</div>

---

## Warum ich das gebaut habe (eine kurze Geschichte)

Ich bin Solo-Indie-Entwickler. Bei der Arbeit an meinem Retro-Pixel-Horrorspiel [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game) bringe ich vor allem Ideen, Atmosphäre und Spieldesign ein – den eigentlichen Code schreibt ein rotierendes Team aus KI-Agenten.

Genau dabei ging es immer wieder schief:

Mitten im Refactoring einer 3D-Szene ist das Kontingent eines Agenten aufgebraucht. Ein anderes Modell debuggt Shader besser, ein drittes schreibt Tests schneller. Also wechsle ich von **Claude Code** zu **Codex**, **Antigravity** oder **DeepSeek** – und der neue Agent begrüßt mich mit völliger Amnesie:

> *„Hallo! Kannst du mir kurz erklären, was dieses Projekt macht, welchen Tech-Stack ihr nutzt und woran wir gerade arbeiten?“*

Zum fünfzigsten Mal. Um 2 Uhr nachts. Während 20 uncommittete Dateien in `git status` warten.

**Ich hatte keine Lust mehr, menschliche Zwischenablage zu spielen.** Also habe ich mein eigenes Übergabesystem in `agent-continue` verpackt: ein winziges, abhängigkeitsfreies MIT-Kit, das jeder in 10 Sekunden nutzen kann.

---

## 45-Sekunden-Video-Demo

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45s-Vorschau: 0% Kontingent, /continue-Übergabe, Obsidian-Sync und Stop-Wächter-Hook" width="760" />
</a>

**[Volles 1080p60-Video ansehen / laden (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Chinesische Version 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Vorher vs. Nachher

<div align="center">
<img src="./assets/before-after.jpg" alt="Links: Roboter bei 0% Akku und verwirrter neuer Roboter vor einem Wollknäuel. Rechts: saubere Notizübergabe bei einer Tasse Kaffee" width="820" />
</div>

| Ohne `agent-continue` | Mit `/continue` |
| :--- | :--- |
| Limit erreicht → anderes Tool öffnen → 10 Minuten lang Pfade, Stack und getroffene Entscheidungen reinkopieren. | `/continue` (oder `$continue`) eingeben → der neue Agent liest 4 winzige Dateien + `git status` und übernimmt in unter 2 Minuten. |
| Der neue Agent stellt längst entschiedene Architekturfragen erneut. | Festgelegte Entscheidungen & Gründe stehen fest in `CONTEXT.md`. |
| Vorherige Session bricht vor der Zusammenfassung ab. | `HANDOFF.md` bleibt <= 120 Wörter und wird nach jedem Meilenstein aktualisiert, abgesichert durch `git status`. |

---

## Das 5-Dateien-Gedächtnis

```text
dein-projekt/
├── AGENTS.md      # Hausregeln: Speicher zuerst lesen, bei Meilenstein/Ende aktualisieren, Entschiedenes nicht neu fragen
├── CLAUDE.md      # Einzeiliger Verweis für Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Projektüberblick, Tech-Stack, Kernlogik, realer Status & WARUM der Entscheidungen
├── TASKS.md       # Klare doing / todo / done Checkliste (eine Zeile pro Aufgabe)
└── HANDOFF.md     # Strikt <= 120 Wörter: Stand, geänderte Dateien, nächster Schritt, Blocker, bekannte Bugs
```

---

## In 10 Sekunden installiert (0 Abhängigkeiten, Node.js >= 18)

### Option A: Einzeiler (Skill + Anti-Vergessen-Hooks)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Option B: `skills` CLI (nur Skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Option C: Klonen & lokal installieren
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # oder --no-hooks nur für den Skill
```

---

## So nutze ich es im Alltag

### 1. Jedes Projekt initialisieren
Projekt im Agenten öffnen und senden:
```text
/continue init
```
Mit Obsidian-Sync (`docs/`):
```text
/continue init --obsidian
```
Der Agent scannt echte Fakten (erfindet nichts dazu, markiert Unklares mit `[TBD]`), erhält bestehende `AGENTS.md`-Regeln und legt alles in deiner Sprache an.

*(Per Terminal: `node bin/cli.mjs init /pfad/zum/projekt --obsidian --lang en` oder `--lang zh`)*

### 2. Agenten wechseln

| Tool | Eingabe | Ablauf |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Liest `AGENTS.md`, Speicherdateien & `git status`, fasst in <= 10 Zeilen zusammen. |
| **Claude Code** | `/continue` | Folgt `CLAUDE.md` → `AGENTS.md` und macht nahtlos weiter. |
| **Codex** | `$continue` | (oder `/skills` → `continue`). Nutzt denselben lokalen Skill. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Wird bei Installation automatisch verknüpft, falls vorhanden. |
| **DeepSeek / Web-Chat** | Prompt einfügen | Zuerst `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` & `TASKS.md` lesen lassen. |

---

## Bonus 1: Direkt in Obsidian bearbeiten

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Drei Pixel-Art-Roboter lesen über goldene Fäden gleichzeitig aus demselben leuchtenden Obsidian-Notizbuch" width="820" />
</div>

Mit `--obsidian` liegen `CONTEXT.md`, `TASKS.md` und `HANDOFF.md` in `docs/` (dein Obsidian-Vault samt `docs/INDEX.md`) und sind physisch mit dem Projekt-Root verknüpft (NTFS-Hardlinks unter Windows ohne Adminrechte; Symlinks unter macOS/Linux). In Obsidian speichern – alle Agenten sehen es sofort.

---

## Bonus 2: Der Anti-Vergessen-Wächter

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Ein kleiner Roboter will sich nach dem Programmieren davonschleichen und wird sanft von einem Greifarm zurück zur Checkliste geleitet" width="820" />
</div>

Der plattformübergreifende `PostToolUse` + `Stop` Hook (`hooks/handoff-guard.mjs`) für **Antigravity** und **Claude Code**:
- Bleibt in Projekten ohne `HANDOFF.md` komplett stumm.
- Löst bei reinem Chat oder Lesen niemals aus.
- Erinnert **einmalig** (keine Endlosschleife), wenn Code geändert wurde, ohne `HANDOFF.md` zu aktualisieren.
- Sichert bestehende Configs als `.handoff-guard.bak` und lässt sich per `node bin/cli.mjs uninstall` rückstandsfrei entfernen.

---

## CLI-Befehle

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Tests ausführen:
```bash
npm test
```

---

Wenn dir das eine weitere Erklärungsschleife um 2 Uhr nachts erspart, bedien dich gern! Und falls du chinesischen Retro-Pixel-Horror magst, schau dir mein Spiel an, das dieses Tool erzwungen hat: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
