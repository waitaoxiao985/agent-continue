<div align="center">

# agent-continue

**مرّر عصا التتابع بين وكلاء البرمجة بالذكاء الاصطناعي دون إعادة شرح مشروعك من الصفر في الثانية صباحاً.**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="ثلاثة روبوتات بيكسل لطيفة تتبادل لفافة تسليم مضيئة على مكتب مطوّر في وقت متأخر من الليل" width="820" />

</div>

---

## لماذا بنيت هذه الأداة (قصة سريعة)

أنا مطور مستقل أعمل بمفردي. أثناء تطويري للعبة الرعب الصينية الكلاسيكية بفن البيكسل [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game)، أقدّم الأفكار والإيقاع والتصميم، بينما يتناوب فريق من وكلاء الذكاء الاصطناعي على كتابة الكود.

وهنا كانت تبدأ المعاناة كل ليلة:

ينتهي رصيد وكيل في منتصف إعادة هيكلة مشهد ثلاثي الأبعاد. نموذج آخر أفضل في تصحيح المظللات، وثالث أسرع في الاختبارات. فأنتقل من **Claude Code** إلى **Codex** أو **Antigravity** أو **DeepSeek** — ليبدأ الوكيل الجديد بفقدان ذاكرة كامل:

> *"مرحباً! هل يمكنك إخباري ما هذا المشروع، وما هي التقنيات المستخدمة، وأين وصلنا؟"*

للمرة الخمسين. في الساعة الثانية فجراً. ومع 20 ملفاً غير محفوظ في `git status`.

**سئمت من العمل كحافظة نصوص بشرية.** فحوّلت نظام التسليم الذي صنعته للعبتي إلى `agent-continue`: حزمة صغيرة بلا أي اعتماديات خارجية وبرخصة MIT مفتوحة للجميع دون شروط.

---

## عرض فيديو سريع (45 ثانية)

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="معاينة 45 ثانية: نفاد الرصيد، التبديل عبر /continue، مزامنة Obsidian وخطاف الحماية" width="760" />
</a>

**[مشاهدة / تحميل الفيديو الكامل 1080p60 (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[النسخة الصينية 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## قبل الاستخدام مقابل بعده

<div align="center">
<img src="./assets/before-after.jpg" alt="اليسار: روبوت نفدت بطاريته وآخر مرتبك أمام خيوط متشابكة. اليمين: تسليم منظم بملاحظة ذهبية ومطور يشرب قهوته بهدوء" width="820" />
</div>

| بدون `agent-continue` | مع `/continue` |
| :--- | :--- |
| نفاد الرصيد ← فتح أداة جديدة ← إضاعة 10 دقائق في لصق المسارات وشرح سبب اختيار التقنيات. | اكتب `/continue` (أو `$continue`) ← يقرأ الوكيل 4 ملفات صغيرة + `git status` ويكمل العمل في أقل من دقيقتين. |
| الوكيل الجديد يعيد طرح قرارات حُسمت سابقاً. | القرارات المغلقة وأسبابها محفوظة بوضوح داخل `CONTEXT.md`. |
| انقطاع الجلسة السابقة قبل كتابة ملخص. | يبقى `HANDOFF.md` أقل من 120 كلمة ويتحدث بعد كل خطوة، مدعوماً باسترجاع `git status`. |

---

## كيف تعمل ذاكرة الملفات الخمسة

```text
your-project/
├── AGENTS.md      # القواعد العامة: اقرأ الذاكرة عند البدء، حدّث عند الإنجاز/الخروج، لا تعد طرح ما حُسم
├── CLAUDE.md      # سطر توجيه واحد لـ Claude Code (See AGENTS.md.)
├── CONTEXT.md     # ما هو المشروع، التقنيات، آلية العمل، التقدم الفعلي ولماذا اتُخذت القرارات
├── TASKS.md       # قائمة مهام doing / todo / done (سطر واضح لكل مهمة)
└── HANDOFF.md     # <= 120 كلمة فقط: الحالة، الملفات المعدلة، الخطوة التالية، العوائق، الأخطاء المعروفة
```

---

## التثبيت في 10 ثوانٍ (بلا اعتماديات، يتطلب Node.js >= 18)

### الخيار أ: أمر واحد (المهارة + خطافات منع النسيان)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### الخيار ب: عبر `skills` CLI (المهارة فقط)
```bash
npx skills add waitaoxiao985/agent-continue
```

### الخيار ج: استنساخ وتثبيت محلي
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # أو --no-hooks للمهارة فقط
```

---

## طريقة الاستخدام اليومية

### 1. تهيئة أي مشروع
افتح المستودع في أي وكيل وأرسل:
```text
/continue init
```
ومع مزامنة Obsidian (`docs/`):
```text
/continue init --obsidian
```
يفحص الوكيل الحقائق الموجودة في المستودع (دون اختلاق، ويضع `[TBD]` عند الشك)، ويحافظ على قواعد `AGENTS.md` الحالية، وينشئ الملفات بلغتك.

*(أو من الطرفية: `node bin/cli.mjs init /path/to/repo --obsidian --lang en` أو `--lang zh`)*

### 2. التبديل بين الوكلاء

| الوكيل | ماذا تكتب | كيف يعمل |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | يقرأ `AGENTS.md` وملفات الذاكرة و`git status` ويلخص في <= 10 أسطر. |
| **Claude Code** | `/continue` | يتبع `CLAUDE.md` ← `AGENTS.md` ويكمل مباشرة. |
| **Codex** | `$continue` | (أو `/skills` ← `continue`). يستخدم نفس ملف المهارة. |
| **Cursor / Windsurf / OpenClaw** | `/continue` | يُربط تلقائياً عند وجوده أثناء التثبيت. |
| **DeepSeek / الدردشة عبر الويب** | ألصق المطالبة | اطلب منه قراءة `AGENTS.md` و`CONTEXT.md` و`HANDOFF.md` و`TASKS.md` أولاً. |

---

## ميزة 1: عدّل ذاكرة الوكيل من داخل Obsidian

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="ثلاثة روبوتات بيكسل تقرأ في وقت واحد من نفس دفتر Obsidian المضيء عبر خيوط ذهبية" width="820" />
</div>

مع `--obsidian`، توضع `CONTEXT.md` و`TASKS.md` و`HANDOFF.md` داخل `docs/` (خزنة Obsidian مع `docs/INDEX.md`) وتُربط فعلياً بجذر المشروع (روابط صلبة على Windows بدون صلاحيات مدير، وروابط رمزية على macOS/Linux). احفظ في Obsidian ليقرأها كل الوكلاء فوراً.

---

## ميزة 2: خطاف الحماية من النسيان

<div align="center">
<img src="./assets/hook-guard.jpg" alt="روبوت يحاول التسلل للخروج بعد إنهاء البرمجة بينما يمسكه ذراع آلي بلطف ويشير إلى قائمة المراجعة" width="820" />
</div>

خطاف `PostToolUse` + `Stop` (`hooks/handoff-guard.mjs`) لـ **Antigravity** و**Claude Code**:
- لا يتدخل إطلاقاً في المشاريع التي لا تحتوي على `HANDOFF.md`.
- لا يعمل في الأسئلة العادية أو قراءة الملفات فقط.
- يذكّر الوكيل **مرة واحدة فقط** (دون حلقات لا نهائية) إذا عدّل الكود دون تحديث `HANDOFF.md`.
- ينشئ نسخة احتياطية `.handoff-guard.bak` قبل التعديل، ويُزال بنظافة عبر `node bin/cli.mjs uninstall`.

---

## أوامر CLI

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

تشغيل الاختبارات:
```bash
npm test
```

---

إذا وفّر لك هذا المشروع عناء شرح الكود مرة أخرى في منتصف الليل، فهو لك بالكامل! وإذا كنت تحب ألعاب الرعب الكلاسيكية، ألقِ نظرة على اللعبة التي ألهمته: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
