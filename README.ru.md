<div align="center">

# agent-continue

**Передавайте эстафету между ИИ-агентами без необходимости заново объяснять свой проект в два часа ночи.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Три маленьких пиксельных робота передают светящийся свиток эстафеты за ночным столом разработчика" width="820" />

</div>

---

## Зачем я это сделал (короткая история)

Я соло-инди-разработчик. Пока делаю свою ретро-пиксельную хоррор-игру [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), я придумываю идеи, геймплей и атмосферу, а сам код по очереди пишет команда ИИ-агентов.

И каждый раз всё ломалось в одном и том же месте:

У одного агента кончается лимит прямо посреди рефакторинга 3D-сцены. Другая модель лучше отлаживает шейдеры, третья быстрее пишет тесты. Переключаешься с **Claude Code** на **Codex**, **Antigravity** или **DeepSeek** — и новый агент радостно здоровается с полной амнезией:

> *«Привет! Расскажи, что это за проект, какой тут стек и над чем мы сейчас работаем?»*

В пятидесятый раз. В два часа ночи. Когда в `git status` висит 20 незакоммиченных файлов.

**Мне надоело работать живым буфером обмена.** Поэтому я оформил свою систему передачи смены в `agent-continue` — крошечный пакет без зависимостей под лицензией MIT, который любой может скачать и поставить за 10 секунд.

---

## Видеодемо (45 секунд)

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Превью 45-секундного видео: ноль квоты, эстафета /continue, Obsidian и хук-сторож" width="760" />
</a>

**[Смотреть / Скачать 1080p60 (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Китайская версия 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## До и после

<div align="center">
<img src="./assets/before-after.jpg" alt="Слева: робот с 0% заряда и растерянный новичок перед спутанным клубком ниток. Справа: аккуратная передача заметки и спокойный разработчик с кофе" width="820" />
</div>

| Без `agent-continue` | С `/continue` |
| :--- | :--- |
| Кончился лимит → открываешь новый инструмент → 10 минут копипастишь структуру, стек и объясняешь, почему выбран именно этот движок. | Пишешь `/continue` (или `$continue`) → новый агент читает 4 крошечных файла + `git status` и входит в курс дела меньше чем за 2 минуты. |
| Новый агент снова спрашивает то, что давно решено. | Утверждённые решения и их причины зафиксированы в `CONTEXT.md`. |
| Предыдущая сессия упала до подведения итогов. | `HANDOFF.md` держится в пределах <= 120 слов и обновляется на каждом этапе, а `git status` страхует от потерь. |

---

## Память из 5 простых файлов

```text
ваш-проект/
├── AGENTS.md      # Общие правила: читать память при старте, обновлять при выходе/этапах, не переспрашивать закрытые решения
├── CLAUDE.md      # Однострочный указатель для Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Суть проекта, стек, механика, реальный прогресс и ПОЧЕМУ приняты ключевые решения
├── TASKS.md       # Список doing / todo / done (одна конкретная строка на задачу)
└── HANDOFF.md     # Строго <= 120 слов: где остановились, что меняли, следующий шаг, блокеры, баги
```

---

## Установка за 10 секунд (0 зависимостей, Node.js >= 18)

### Вариант A: Одной командой (Skill + защитные хуки)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Вариант B: Через `skills` CLI (только Skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Вариант C: Клонировать локально
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # или --no-hooks, если хуки не нужны
```

---

## Как я пользуюсь этим каждый день

### 1. Подключить любой проект
Откройте репозиторий в агенте и напишите:
```text
/continue init
```
Или сразу с синхронизацией Obsidian (`docs/`):
```text
/continue init --obsidian
```
Агент просканирует реальное состояние репозитория (без выдумок, спорное пометит `[TBD]`), сохранит ваши старые правила в `AGENTS.md` и создаст файлы на вашем языке.

*(Через терминал: `node bin/cli.mjs init /путь/к/проекту --obsidian --lang en` или `--lang zh`)*

### 2. Переход к следующему агенту

| Агент | Что вводить | Что происходит |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Читает `AGENTS.md`, файлы памяти и `git status`, кратко отчитывается (<= 10 строк). |
| **Claude Code** | `/continue` | Идёт по `CLAUDE.md` → `AGENTS.md` и сразу продолжает работу. |
| **Codex** | `$continue` | (или `/skills` → `continue`). Использует тот же глобальный skill. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Подключается автоматически, если найден на машине. |
| **DeepSeek / Веб-чат** | Вставить промпт | Попросить сначала прочесть `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` и `TASKS.md`. |

---

## Бонус 1: Редактируйте память прямо в Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Три пиксельных робота одновременно читают одну и ту же светящуюся тетрадь Obsidian по золотым нитям" width="820" />
</div>

С флагом `--obsidian` файлы `CONTEXT.md`, `TASKS.md` и `HANDOFF.md` лежат в `docs/` (ваше хранилище Obsidian с `docs/INDEX.md`) и физически связаны с корнем проекта (NTFS hardlink в Windows без прав администратора; symlink в macOS/Linux). Сохраняете заметку в Obsidian — и все агенты тут же видят обновление.

---

## Бонус 2: Хук-сторож против забывчивости

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Пиксельного робота, пытающегося уйти после написания кода, аккуратно ловит механическая рука и указывает на чек-лист" width="820" />
</div>

Кроссплатформенный `PostToolUse` + `Stop` хук (`hooks/handoff-guard.mjs`) для **Antigravity** и **Claude Code**:
- Не трогает обычные проекты без `HANDOFF.md`.
- Не срабатывает на обычные вопросы и чтение кода.
- Напоминает **ровно один раз** (без бесконечных циклов), если в этом ходе менялся код, но не обновился `HANDOFF.md`.
- Делает резервную копию `.handoff-guard.bak` и чисто удаляется командой `node bin/cli.mjs uninstall`.

---

## Команды CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Запуск тестов:
```bash
npm test
```

---

Если этот инструмент спасёт вас от очередного пересказа проекта в два часа ночи — буду рад! А если любите атмосферный китайский ретро-пиксель хоррор, загляните в игру, ради которой всё это и появилось: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
