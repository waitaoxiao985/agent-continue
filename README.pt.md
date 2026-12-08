<div align="center">

# agent-continue

**Passe o bastão entre seus agentes de IA sem ter que reexplicar o projeto inteiro às 2 da manhã.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Três pequenos robôs em pixel art passando um pergaminho brilhante como bastão de revezamento em uma mesa noturna" width="820" />

</div>

---

## Por que eu criei isso (uma história rápida)

Sou criador indie solo. Enquanto desenvolvo meu jogo de terror retrô em pixel art [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), eu cuido das ideias, do ritmo e da direção — e uma equipe rotativa de agentes de IA escreve o código.

E era exatamente aí que tudo desandava:

A cota de um agente zera bem no meio de uma refatoração 3D. Outro modelo é melhor em shaders; outro escreve testes mais rápido. Então eu trocava do **Claude Code** para o **Codex**, **Antigravity** ou **DeepSeek** — e o novo agente me recebia com amnésia total:

> *"Olá! Pode me contar o que é este projeto, qual stack ele usa e onde paramos?"*

Pela quinquagésima vez. Às 2 da manhã. Com 20 arquivos pendentes no `git status`.

**Cansei de ser um Ctrl+C humano.** Então transformei meu próprio sistema de passagem de turno no `agent-continue`: um kit minúsculo, sem dependências e sob licença MIT para qualquer pessoa baixar e usar à vontade.

---

## Demo em Vídeo (45 segundos)

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Prévia de 45s: cota zerada, /continue, sincronização Obsidian e hook guardião" width="760" />
</a>

**[Assistir / Baixar Vídeo 1080p60 (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Versão em chinês 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Antes vs. Depois

<div align="center">
<img src="./assets/before-after.jpg" alt="Esquerda: robô com bateria em 0% e outro robô confuso diante de um novelo emaranhado. Direita: entrega limpa de uma nota dourada e desenvolvedor tomando café tranquilo" width="820" />
</div>

| Sem `agent-continue` | Com `/continue` |
| :--- | :--- |
| Cota acabou → abre outro agente → perde 10 minutos colando caminhos, stack e explicando por que não usou outra engine. | Digita `/continue` (ou `$continue`) → o novo agente lê 4 arquivos minúsculos + `git status` e assume em menos de 2 minutos. |
| O novo agente pergunta de novo coisas que já estavam decididas. | Decisões travadas e o porquê ficam registrados no `CONTEXT.md`. |
| A sessão anterior trava antes de resumir o trabalho. | `HANDOFF.md` fica em <= 120 palavras e atualiza a cada marco, com recuperação via `git status`. |

---

## Como funciona a memória em 5 arquivos

```text
seu-projeto/
├── AGENTS.md      # Regras gerais: ler memória ao iniciar, atualizar ao concluir/sair, não repetir decisões fechadas
├── CLAUDE.md      # Atalho de 1 linha para o Claude Code (See AGENTS.md.)
├── CONTEXT.md     # O que é o projeto, stack, mecânica central, status real e o PORQUÊ das decisões
├── TASKS.md       # Checklist doing / todo / done (uma linha acionável por tarefa)
└── HANDOFF.md     # Estritamente <= 120 palavras: status, arquivos alterados, próximo passo, bloqueios, bugs
```

---

## Instale em 10 segundos (0 dependências, Node.js >= 18)

### Opção A: Comando único (Skill + Hooks anti-esquecimento)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Opção B: `skills` CLI (somente a Skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Opção C: Clonar e instalar
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # ou --no-hooks se preferir só a skill
```

---

## Como uso no dia a dia

### 1. Inicializar qualquer projeto
Abra o repositório no seu agente e mande:
```text
/continue init
```
Com sincronização para Obsidian (`docs/`):
```text
/continue init --obsidian
```
O agente analisa o repositório real (sem inventar nada, marcando dúvidas com `[TBD]`), preserva regras já existentes em `AGENTS.md` e cria os arquivos no seu idioma.

*(Pelo terminal: `node bin/cli.mjs init /caminho/projeto --obsidian --lang en` ou `--lang zh`)*

### 2. Trocar de agente quando a cota acabar

| Agente | O que digitar | Como funciona |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Lê `AGENTS.md`, memória e `git status`, resumindo em <= 10 linhas. |
| **Claude Code** | `/continue` | Lê `CLAUDE.md` → `AGENTS.md` e continua imediatamente. |
| **Codex** | `$continue` | (ou `/skills` → `continue`). Compartilha a mesma skill local. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Vinculado automaticamente se detectado na instalação. |
| **DeepSeek / Chat Web** | Cole o prompt inicial | Peça para ler `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` e `TASKS.md` antes de agir. |

---

## Bônus 1: Edite a memória direto no Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Três robôs em pixel art lendo simultaneamente do mesmo caderno brilhante do Obsidian por fios dourados" width="820" />
</div>

Com `--obsidian`, `CONTEXT.md`, `TASKS.md` e `HANDOFF.md` ficam em `docs/` (seu cofre Obsidian com `docs/INDEX.md`) e são vinculados fisicamente à raiz (hardlinks NTFS no Windows sem precisar de admin; symlinks no macOS/Linux). Salve no Obsidian e todos os agentes veem na hora.

---

## Bônus 2: Hook guardião anti-esquecimento

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Um robô tentando sair de fininho após programar é gentilmente segurado por um braço mecânico apontando para a checklist" width="820" />
</div>

O hook multiplataforma `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) para **Antigravity** e **Claude Code**:
- Fica invisível em projetos sem `HANDOFF.md`.
- Nunca dispara em conversas comuns ou leituras.
- Lembra **apenas uma vez** (sem loop infinito) se houver edição de código sem atualização em `HANDOFF.md`.
- Faz backup `.handoff-guard.bak` antes de editar suas configs JSON e remove tudo limpo com `node bin/cli.mjs uninstall`.

---

## Comandos da CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Rodar testes:
```bash
npm test
```

---

Se isso evitar que você reexplique seu código mais uma vez de madrugada, aproveite! E se você curte terror folclórico chinês em pixel art, dê uma olhada no jogo que motivou tudo isso: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
