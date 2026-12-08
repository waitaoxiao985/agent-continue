<div align="center">

# agent-continue

**AI 코딩 에이전트를 바꿔 탈 때마다 프로젝트를 처음부터 다시 설명하지 않게 해주는 바통 터치 도구.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="늦은 밤 책상 위에서 작은 픽셀 로봇들이 빛나는 인수인계 바통을 주고받는 일러스트" width="820" />

</div>

---

## 왜 만들었나요? (짧은 제작기)

저는 1인 인디 크리에이터입니다. 레트로 픽셀 감성의 공포 게임 [**《행복리 404》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)를 만들면서, 저는 아이디어와 방향을 제시하고 실제 코딩은 여러 AI 에이전트에게 번갈아 맡기고 있습니다.

그런데 늘 같은 문제에 부딪혔습니다.

에이전트마다 할당량도 다르고 잘하는 분야도 다릅니다. 3D 씬을 고치다 Claude Code 한도가 바닥나면 Codex나 Antigravity, DeepSeek으로 넘어가야 하는데, 새 창을 열 때마다 새 에이전트가 아주 해맑게 묻곤 했죠.

> "안녕하세요! 이 프로젝트가 무엇인지, 어떤 기술 스택을 쓰는지, 지금 어디까지 진행됐는지 알려주시겠어요?"

새벽 2시에 커밋 안 된 파일이 20개나 쌓여 있는데, 처음부터 프로젝트 배경과 결정 이유를 50번째 설명하다 보면 코딩보다 말로 설명하는 게 더 지칩니다.

그래서 제 게임 개발을 위해 만들었던 5개의 메모 규칙을 **외부 의존성 0개, MIT 라이선스로 누구나 무조건 쓸 수 있는 `/continue` 키트**로 다듬어 공개했습니다.

---

## 45초 프로모션 영상 미리보기

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45초 소개 영상 미리보기: 할당량 0%, /continue 인수인계, Obsidian 동기화, 가드 훅" width="760" />
</a>

**[1080p60 풀 영상 보기 / 다운로드 (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[중국어판 1080p60 (中文配音)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## 사용 전 vs 사용 후

<div align="center">
<img src="./assets/before-after.jpg" alt="왼쪽: 배터리 0%로 지친 로봇과 엉킨 실타래 앞에서 당황한 새 로봇. 오른쪽: 깔끔한 메모를 넘겨받고 미소 지으며 일하는 로봇들과 커피를 마시는 개발자" width="820" />
</div>

| `agent-continue` 없을 때 | `/continue` 있을 때 |
| :--- | :--- |
| 한도 초과 → 다른 툴 열기 → 폴더 구조·기술 스택·의사결정 이유를 10분간 복붙. | 새 창에서 `/continue`(또는 `$continue`) 입력 → 작은 파일 4개와 `git status`를 읽고 2분 내 작업 재개. |
| 이미 내린 결정을 새 에이전트가 잊고 "프레임워크 바꿀까요?" 다시 질문. | 확정된 결정과 이유를 `CONTEXT.md`에 고정해 재질문 원천 차단. |
| 이전 세션이 요약도 못 남기고 끊겨버림. | `HANDOFF.md`를 120단어(한중일 ~300자) 이내로 유지해 작은 단계마다 기록 + `git status`로 자동 복구. |

---

## 핵심은 딱 5개의 작은 파일

수천 줄의 대화 로그를 통째로 넣는 대신, 교대 근무자가 모니터에 붙여두는 짧은 포스트잇처럼 5개 파일만 관리합니다.

```text
your-project/
├── AGENTS.md      # 공통 규칙: 시작 시 기억 읽기, 작업/종료 시 갱신, 확정 사항 재질문 금지
├── CLAUDE.md      # Claude Code용 1줄 안내 (See AGENTS.md.)
├── CONTEXT.md     # 프로젝트 소개, 스택, 핵심 구조, 현재 진행도, 주요 결정과 이유
├── TASKS.md       # doing / todo / done 3단계 할 일 목록 (한 줄에 한 작업)
└── HANDOFF.md     # 엄격한 120단어(약 300자) 이내 인수인계서: 상태 / 변경 파일 / 다음 단계 / 막힌 점 / 버그
```

---

## 10초 만에 설치하기 (Node.js >= 18, 의존성 0개)

MIT 라이선스로 개인/상업 프로젝트 모두 조건 없이 사용할 수 있습니다.

### 방법 A: 한 줄 설치 (전역 Skill + 누락 방지 훅)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### 방법 B: `skills` CLI (Skill만 설치)
```bash
npx skills add waitaoxiao985/agent-continue
```

### 방법 C: 로컬 클론 후 설치
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # 훅 없이 스킬만 원하면 --no-hooks
```

---

## 실전 사용법

### 1. 어떤 프로젝트든 바로 초기화
프로젝트를 열고 에이전트에게 입력:
```text
/continue init
```
Obsidian `docs/` 동기화도 함께 쓰려면:
```text
/continue init --obsidian
```
에이전트가 실제 저장소를 스캔해 사실만 기록하고(불확실한 부분은 `[TBD]` 표시), 기존 `AGENTS.md` 규칙은 유지한 채 사용자 언어로 5개 파일을 생성합니다.

*(터미널 템플릿 생성: `node bin/cli.mjs init /path/to/repo --obsidian --lang en` 또는 `--lang zh`)*

### 2. 한도 소진 후 다음 에이전트로 전환

| 에이전트 | 입력할 명령 | 동작 방식 |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | `AGENTS.md` + 기억 파일 + `git status` 확인 후 10줄 이내 요약 보고. |
| **Claude Code** | `/continue` | `CLAUDE.md` → `AGENTS.md` 순으로 읽고 바로 이어서 작업. |
| **Codex** | `$continue` | (또는 `/skills` → `continue`) 동일한 전역 스킬 파일 연동. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | 설치 시 기존 디렉터리가 감지되면 자동 연결. |
| **DeepSeek / 웹 챗** | 안내 문구 붙여넣기 | `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md`, `TASKS.md`를 먼저 읽고 현황과 다음 단계를 보고하도록 요청. |

---

## 보너스 1: Obsidian에서 노트를 고치면 에이전트 기억도 즉시 바뀝니다

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="책상 위 빛나는 Obsidian 노트에서 금빛 실로 연결된 3대의 픽셀 로봇이 같은 기억을 읽는 일러스트" width="820" />
</div>

Obsidian 노트와 AI용 `.md` 파일을 따로 관리하기 귀찮아서, `--obsidian` 옵션을 추가했습니다. `CONTEXT.md`, `TASKS.md`, `HANDOFF.md`를 `docs/` 볼트에 두고 루트와 물리적으로 연결합니다(Windows는 관리자 권한 없는 NTFS 하드링크, macOS/Linux는 심볼릭 링크).

Obsidian에서 `docs/`를 열고 커피 마시며 `TASKS.md`를 수정해 저장하면, 모든 에이전트가 즉시 최신 계획을 보게 됩니다.

---

## 보너스 2: 코드만 고치고 도망가는 걸 막는 가드 훅

<div align="center">
<img src="./assets/hook-guard.jpg" alt="코딩을 마치고 가방을 멘 채 살금살금 나가려는 로봇의 목도리를 기계 팔이 잡아당기며 체크리스트를 가리키는 유쾌한 픽셀 일러스트" width="820" />
</div>

AI들은 일을 끝내면 신나서 "모두 완료했습니다!"라고 말하고 `HANDOFF.md` 업데이트를 까먹기 일쑤입니다.

그래서 **Antigravity**와 **Claude Code**용 경량 `PostToolUse` + `Stop` 훅(`hooks/handoff-guard.mjs`)을 넣었습니다:
- **`HANDOFF.md`가 없는 일반 프로젝트는 건드리지 않습니다.**
- **단순 질문, 읽기, 문서 수정만 한 턴에서는 절대 작동하지 않습니다.**
- **무한 루프 없음**: 코드를 수정했는데 `HANDOFF.md`를 갱신하지 않았을 때만 종료 직전에 딱 한 번 알림(프로젝트 언어 자동 감지).
- **안전한 백업**: 기존 JSON 설정을 `.handoff-guard.bak`으로 백업하며 `node bin/cli.mjs uninstall`로 깔끔하게 제거됩니다.

---

## CLI 명령어

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

테스트 실행:
```bash
npm test
```

---

새벽마다 프로젝트 설명을 반복하는 수고를 덜어줄 수 있다면 좋겠습니다. 이 도구를 만들게 한 레트로 공포 게임 [**《행복리 404》(`scare_game`)**](https://github.com/waitaoxiao985/scare_game)도 구경해 보세요!

[MIT License](./LICENSE)
