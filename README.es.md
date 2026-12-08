<div align="center">

# agent-continue

**Pasa el testigo entre tus agentes de IA sin volver a explicar tu proyecto desde cero a las 2 de la madrugada.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Tres pequeños robots pixel art pasándose un pergamino brillante como testigo en un escritorio nocturno" width="820" />

</div>

---

## Por qué construí esto (una breve historia)

Soy creador independiente. Mientras desarrollo mi juego de terror retro en pixel art [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), yo me encargo principalmente de las ideas y el diseño, y un equipo rotativo de agentes de IA escribe el código.

Y ahí era donde todo se rompía.

Un agente agota su cuota justo a mitad de un refactor 3D. Otro modelo depura mejor los shaders, y otro es más rápido para UI o tests. Así que cambiaba de **Claude Code** a **Codex**, **Antigravity** o **DeepSeek**, y el nuevo agente me saludaba con una amnesia total:

> *«¡Hola! ¿Me cuentas qué hace este proyecto, qué stack usa y en qué estábamos trabajando?»*

Por quincuagésima vez. A las 2 AM. Con 20 archivos sin hacer commit en `git status`.

**Me cansé de ser un portapapeles humano.** Así que empaqueté mi sistema de relevo en `agent-continue`: un kit diminuto, sin dependencias y con licencia MIT para que cualquiera lo use libremente en cualquier proyecto.

---

## Demo en video (45 segundos)

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Vista previa de 45s: cuota al 0%, relevo con /continue, sincronización con Obsidian y hook guardián" width="760" />
</a>

**[Ver / Descargar video 1080p60 completo (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Versión en chino 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Antes vs. Después

<div align="center">
<img src="./assets/before-after.jpg" alt="Izquierda: robot sin batería al 0% y nuevo robot confundido frente a un ovillo enredado. Derecha: entrega limpia de una nota dorada y desarrollador tomando café tranquilo" width="820" />
</div>

| Sin `agent-continue` | Con `/continue` |
| :--- | :--- |
| Se acaba la cuota → abres otro agente → pierdes 10 minutos pegando rutas, stack y por qué descartaste otra arquitectura. | Escribes `/continue` (o `$continue`) → el nuevo agente lee 4 archivos diminutos + `git status` y retoma el trabajo en menos de 2 minutos. |
| El nuevo agente vuelve a preguntar decisiones que ya estaban cerradas. | Las decisiones y sus motivos quedan bloqueados en `CONTEXT.md`. |
| La sesión anterior muere o se queda sin tokens antes de resumir. | `HANDOFF.md` se mantiene en <= 120 palabras y se actualiza en cada hito, respaldado por `git status`. |

---

## Cómo funciona la memoria de 5 archivos

En lugar de volcar historiales gigantes de chat, `agent-continue` deja una nota clara en el escritorio:

```text
tu-proyecto/
├── AGENTS.md      # Reglas universales: leer memoria al empezar, actualizar al avanzar/salir, no repetir dudas cerradas
├── CLAUDE.md      # Apuntador de 1 línea para Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Qué es el proyecto, stack, mecánica central, estado real y el PORQUÉ de las decisiones
├── TASKS.md       # Lista doing / todo / done (una línea accionable por tarea)
└── HANDOFF.md     # Estrictamente <= 120 palabras: estado, archivos tocados, siguiente paso, bloqueos y bugs
```

---

## Instalación en 10 segundos (cero dependencias, Node.js >= 18)

### Opción A: Instalador en una línea (Skill + Hooks anti-olvido)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Opción B: `skills` CLI (solo la skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Opción C: Clonar e instalar
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # usa --no-hooks si no quieres configurar hooks
```

---

## Cómo lo uso cada día

### 1. Inicializar cualquier proyecto
Abre cualquier repositorio en tu agente y escribe:
```text
/continue init
```
Si usas Obsidian con la carpeta `docs/`:
```text
/continue init --obsidian
```
El agente inspecciona el repo real (sin inventar datos; marca dudas con `[TBD]`), respeta reglas previas en `AGENTS.md` y genera los archivos en tu idioma.

*(Desde terminal: `node bin/cli.mjs init /ruta/al/proyecto --obsidian --lang en` o `--lang zh`)*

### 2. Cambiar de agente cuando se acaba el límite

| Agente | Qué escribir | Qué ocurre |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Lee `AGENTS.md`, archivos de memoria y `git status`; resume en <= 10 líneas. |
| **Claude Code** | `/continue` | Lee `CLAUDE.md` → `AGENTS.md` y retoma al instante. |
| **Codex** | `$continue` | (o `/skills` → `continue`). Comparte la misma skill local. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Enlazado automáticamente si existen en tu equipo. |
| **DeepSeek / Chat Web** | Pega el prompt inicial | Pídele leer `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` y `TASKS.md` antes de actuar. |

---

## Extra 1: Edita la memoria en Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Tres robots pixel art leyendo simultáneamente el mismo cuaderno brillante de Obsidian mediante hilos dorados" width="820" />
</div>

Con `--obsidian`, `CONTEXT.md`, `TASKS.md` y `HANDOFF.md` viven en `docs/` (tu bóveda de Obsidian con `docs/INDEX.md`) y se vinculan físicamente a la raíz del proyecto (hardlinks NTFS en Windows sin permisos de administrador; symlinks en macOS/Linux). Editas `TASKS.md` en Obsidian, guardas y todos los agentes ven el cambio al instante.

---

## Extra 2: El hook guardián anti-olvido

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Un robot pixel art intentando escabullirse tras programar es atrapado suavemente por un brazo mecánico que señala la lista de verificación" width="820" />
</div>

Los agentes suelen decir *«¡Todo listo!»* tras tocar 12 archivos y olvidarse de actualizar `HANDOFF.md`.

El hook multiplataforma `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) para **Antigravity** y **Claude Code**:
- No hace nada en repos sin `HANDOFF.md`.
- No molesta en charlas o lecturas sin ediciones de código.
- Si editaste código en ese turno sin actualizar `HANDOFF.md`, recuerda al agente **una sola vez** (sin bucles infinitos).
- Crea copia de seguridad `.handoff-guard.bak` antes de tocar tu configuración JSON y se limpia por completo con `node bin/cli.mjs uninstall`.

---

## Comandos CLI útiles

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Ejecutar tests:
```bash
npm test
```

---

Si esto te ahorra volver a explicar tu código a medianoche, ¡disfrútalo! Y si te gusta el terror folk chino en pixel art, échale un vistazo al juego que me llevó a crearlo: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
