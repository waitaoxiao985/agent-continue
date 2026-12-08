<div align="center">

# agent-continue

**Passez le relais entre vos agents IA sans réexpliquer votre projet à 2 heures du matin.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="Trois petits robots en pixel art se passant un parchemin lumineux comme témoin de relais sur un bureau nocturne" width="820" />

</div>

---

## Pourquoi j'ai créé cet outil (la petite histoire)

Je suis créateur indépendant. En développant mon jeu d'horreur rétro en pixel art [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game), j'apporte surtout les idées et la direction, tandis qu'une équipe tournante d'agents IA écrit le code.

Le problème arrivait toujours au pire moment :

Le quota de Claude Code tombe à zéro en plein milieu d'un refactoring 3D. Un autre modèle débogue mieux les shaders, un troisième est plus rapide pour les tests. Alors je basculais vers **Codex**, **Antigravity** ou **DeepSeek**… et le nouvel agent m'accueillait avec une amnésie totale :

> *« Bonjour ! Pouvez-vous m'expliquer ce qu'est ce projet, quelle stack il utilise et où nous en sommes ? »*

Pour la 50e fois. À 2 heures du matin. Avec 20 fichiers non commités dans `git status`.

**J'en ai eu marre de jouer au presse-papiers humain.** J'ai donc transformé mon système de passation en `agent-continue` : un kit minuscule, sans aucune dépendance et sous licence MIT que tout le monde peut installer en 10 secondes.

---

## Démo vidéo (45 secondes)

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="Aperçu vidéo de 45s : quota à 0%, passation /continue, synchro Obsidian et hook garde-fou" width="760" />
</a>

**[Voir / Télécharger la vidéo 1080p60 (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[Version chinoise 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## Avant vs. Après

<div align="center">
<img src="./assets/before-after.jpg" alt="À gauche : robot épuisé à 0% et nouvel arrivant perdu devant un nœud de laine. À droite : passage propre d'un mémo doré pendant que le développeur savoure son café" width="820" />
</div>

| Sans `agent-continue` | Avec `/continue` |
| :--- | :--- |
| Quota épuisé → ouvrir un autre outil → 10 minutes à recoller l'arborescence, la stack et les choix d'architecture. | Tapez `/continue` (ou `$continue`) → le nouvel agent lit 4 petits fichiers + `git status` et reprend en moins de 2 minutes. |
| Le nouvel agent repose des questions déjà tranchées. | Les décisions actées et leurs raisons sont verrouillées dans `CONTEXT.md`. |
| La session précédente plante avant d'avoir résumé son travail. | `HANDOFF.md` reste sous 120 mots, mis à jour à chaque étape + récupération via `git status`. |

---

## Une mémoire simple en 5 fichiers

```text
votre-projet/
├── AGENTS.md      # Règles communes : lire la mémoire au démarrage, mettre à jour à la fin, ne pas redemander l'acquis
├── CLAUDE.md      # Pointeur d'une ligne pour Claude Code (See AGENTS.md.)
├── CONTEXT.md     # Résumé du projet, stack, cœur du produit, avancement réel et POURQUOI des choix
├── TASKS.md       # Checklist doing / todo / done (une ligne actionnable par tâche)
└── HANDOFF.md     # Strictement <= 120 mots : état, fichiers modifiés, prochaine action, blocages, bugs connus
```

---

## Installation en 10 secondes (0 dépendance, Node.js >= 18)

### Option A : En une ligne (Skill + Hooks anti-oubli)

**Windows (PowerShell) :**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux :**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### Option B : CLI `skills` (Skill uniquement)
```bash
npx skills add waitaoxiao985/agent-continue
```

### Option C : Cloner et installer localement
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # ou --no-hooks pour installer seulement /continue
```

---

## Comment je l'utilise au quotidien

### 1. Initialiser n'importe quel projet
Ouvrez un dépôt dans votre agent et envoyez :
```text
/continue init
```
Avec synchronisation Obsidian (`docs/`) :
```text
/continue init --obsidian
```
L'agent inspecte le dépôt (sans rien inventer, en marquant `[TBD]` si incertain), préserve vos règles `AGENTS.md` existantes et génère les 5 fichiers dans votre langue.

*(Via le terminal : `node bin/cli.mjs init /chemin/projet --obsidian --lang en` ou `--lang zh`)*

### 2. Changer d'agent quand le quota tombe

| Agent | Commande | Fonctionnement |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | Lit `AGENTS.md`, les fichiers de mémoire et `git status`, puis résume en <= 10 lignes. |
| **Claude Code** | `/continue` | Suit `CLAUDE.md` → `AGENTS.md` et reprend immédiatement. |
| **Codex** | `$continue` | (ou `/skills` → `continue`). Partage le même skill local. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | Lié automatiquement lors de l'installation si présent. |
| **DeepSeek / Chat Web** | Coller le prompt | Demandez-lui de lire `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` et `TASKS.md` d'abord. |

---

## Bonus 1 : Modifier la mémoire depuis Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="Trois robots en pixel art lisant simultanément le même carnet Obsidian lumineux via des fils dorés" width="820" />
</div>

Avec `--obsidian`, `CONTEXT.md`, `TASKS.md` et `HANDOFF.md` vivent dans `docs/` (votre coffre Obsidian avec `docs/INDEX.md`) et sont liés physiquement à la racine (liens durs NTFS sous Windows sans droits admin ; liens symboliques sous macOS/Linux). Modifiez `TASKS.md` dans Obsidian, enregistrez, et tous vos agents voient la mise à jour instantanément.

---

## Bonus 2 : Le hook garde-fou anti-oubli

<div align="center">
<img src="./assets/hook-guard.jpg" alt="Un petit robot essayant de partir discrètement après avoir codé se fait rattraper doucement par un bras mécanique pointant vers la checklist" width="820" />
</div>

Les agents adorent dire *« C'est tout bon ! »* après avoir modifié 12 fichiers… tout en oubliant `HANDOFF.md`.

Le hook multiplateforme `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) pour **Antigravity** et **Claude Code** :
- Reste muet dans les projets sans `HANDOFF.md`.
- Ne se déclenche jamais sur de simples questions/réponses ou lectures.
- Rappelle une seule fois (sans boucle infinie) si du code a été modifié sans mise à jour de `HANDOFF.md`.
- Sauvegarde vos fichiers `.json` en `.handoff-guard.bak` avant modification et se retire proprement avec `node bin/cli.mjs uninstall`.

---

## Commandes CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

Lancer les tests :
```bash
npm test
```

---

Si cet outil vous évite de réexpliquer votre dépôt une fois de plus à 2h du matin, servez-vous librement ! Et si vous aimez le pixel art et le folklore horrifique chinois, jetez un œil au jeu à l'origine de ce projet : [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
