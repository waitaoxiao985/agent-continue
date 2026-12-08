<div align="center">

# agent-continue

**रात के 2 बजे अपना पूरा प्रोजेक्ट दोबारा समझाए बिना, एक AI एजेंट से दूसरे एजेंट को काम आसानी से सौंपें।**

[![CI](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/waitaoxiao985/agent-continue/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-f5b041.svg)
![Node >= 18](https://img.shields.io/badge/Node-%3E%3D18-4fd1c5.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-f56565.svg)

[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [العربية](./README.ar.md) · [हिन्दी](./README.hi.md) · [Bahasa Indonesia](./README.id.md) · [Tiếng Việt](./README.vi.md)

<br />

<img src="./assets/hero-relay.jpg" alt="देर रात डेस्क पर तीन छोटे पिक्सेल रोबोट चमकते हुए हैंडऑफ़ स्क्रॉल की रिले दौड़ करते हुए" width="820" />

</div>

---

## मैंने इसे क्यों बनाया (एक छोटी सी कहानी)

मैं एक सोलो इंडी क्रिएटर हूँ। जब मैं अपना रेट्रो-पिक्सेल हॉरर गेम [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game) बना रहा था, तब मेरा काम आइडिया और डिज़ाइन देना था और असली कोड बारी-बारी से अलग-अलग AI एजेंट्स लिख रहे थे।

और यहीं से असली सिरदर्द शुरू हुआ:

3D सीन ठीक करते-करते एक एजेंट का कोटा खत्म हो जाता। शेडर्स के लिए दूसरा मॉडल बेहतर होता, और टेस्ट लिखने के लिए तीसरा तेज़। इसलिए मैं **Claude Code** से **Codex**, **Antigravity**, या **DeepSeek** पर स्विच करता — और नया एजेंट हर बार पूरी तरह याददाश्त खोकर पूछता:

> *"नमस्ते! कृपया बताएँ कि यह प्रोजेक्ट क्या है, इसमें कौन-सा टेक स्टैक है, और हम अभी किस पर काम कर रहे हैं?"*

50वीं बार। रात के 2 बजे। जब `git status` में 20 अधूरी फाइलें पड़ी हों।

**मैं इंसान के बजाय कॉपी-पेस्ट मशीन बनकर थक गया था।** इसलिए मैंने अपने गेम के हैंडऑफ़ सिस्टम को `agent-continue` में बदल दिया — एक हल्का, शून्य-निर्भरता (zero-dependency), MIT-लाइसेंस वाला टूलकिट जिसे कोई भी बिना किसी शर्त के 10 सेकंड में इस्तेमाल कर सकता है।

---

## 45-सेकंड वीडियो डेमो

<div align="center">
<a href="https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0">
  <img src="./assets/promo-preview.gif" alt="45 सेकंड प्रीव्यू: कोटा 0%, /continue हैंडऑफ़, Obsidian सिंक और गार्ड हुक" width="760" />
</a>

**[पूरा 1080p60 वीडियो देखें / डाउनलोड करें (English)](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4)** · **[चीनी संस्करण 1080p60](https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4)** · [Release `v1.0.0`](https://github.com/waitaoxiao985/agent-continue/releases/tag/v1.0.0)
</div>

---

## पहले बनाम अब

<div align="center">
<img src="./assets/before-after.jpg" alt="बाएँ: 0% बैटरी वाला थका रोबोट और उलझे धागे देखकर हैरान नया रोबोट। दाएँ: सुनहरा नोट पाकर खुशी से काम करता नया रोबोट और कॉफ़ी पीता डेवलपर" width="820" />
</div>

| `agent-continue` के बिना | `/continue` के साथ |
| :--- | :--- |
| कोटा खत्म → नया टूल खोलो → 10 मिनट तक फोल्डर, स्टैक और पुराने फैसले समझाते रहो। | बस `/continue` (या `$continue`) टाइप करें → नया एजेंट 4 छोटी फाइलें + `git status` पढ़कर 2 मिनट में काम शुरू कर देता है। |
| नया एजेंट तय हो चुके फैसले दोबारा पूछता है। | पक्के किए गए फैसले और उनकी वजह `CONTEXT.md` में लॉक रहती है। |
| पिछला सेशन समरी लिखे बिना ही बंद हो जाता है। | `HANDOFF.md` <= 120 शब्दों में रहता है और हर छोटे पड़ाव पर अपडेट होता है + `git status` से रिकवरी। |

---

## 5-फाइल मेमोरी कैसे काम करती है

```text
your-project/
├── AGENTS.md      # नियम: शुरू में मेमोरी पढ़ें, काम/अंत में अपडेट करें, तय बातें दोबारा न पूछें
├── CLAUDE.md      # Claude Code के लिए 1-लाइन का संकेतक (See AGENTS.md.)
├── CONTEXT.md     # प्रोजेक्ट क्या है, स्टैक, मुख्य फ्लो, असली प्रगति और निर्णयों का कारण
├── TASKS.md       # doing / todo / done चेकलिस्ट (हर काम एक साफ लाइन में)
└── HANDOFF.md     # सख्त <= 120 शब्द: स्थिति, बदली फाइलें, अगला कदम, रुकावटें, ज्ञात बग
```

---

## 10 सेकंड में इंस्टॉल करें (0 डिपेंडेंसी, Node.js >= 18)

### विकल्प A: एक-लाइन इंस्टॉलर (Skill + भूलने से बचाने वाला हुक)

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1 | iex
```

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh | bash
```

### विकल्प B: `skills` CLI (केवल Skill)
```bash
npx skills add waitaoxiao985/agent-continue
```

### विकल्प C: क्लोन करके इंस्टॉल करें
```bash
git clone https://github.com/waitaoxiao985/agent-continue.git
cd agent-continue
node bin/cli.mjs install --with-hooks   # केवल skill के लिए --no-hooks उपयोग करें
```

---

## रोज़ाना उपयोग का तरीका

### 1. किसी भी प्रोजेक्ट को शुरू करें
अपने एजेंट में प्रोजेक्ट खोलकर लिखें:
```text
/continue init
```
Obsidian `docs/` सिंक के साथ:
```text
/continue init --obsidian
```
एजेंट असली कोडबेस स्कैन करेगा (कुछ मनगढ़ंत नहीं जोड़ेगा, अनिश्चित बातों पर `[TBD]` लिखेगा), पुराने `AGENTS.md` नियमों को बचाए रखेगा और आपकी भाषा में फाइलें बना देगा।

*(टर्मिनल से: `node bin/cli.mjs init /path/to/repo --obsidian --lang en` या `--lang zh`)*

### 2. कोटा खत्म होने पर एजेंट बदलें

| एजेंट | क्या लिखें | कैसे काम करता है |
| :--- | :--- | :--- |
| **Antigravity** | `/continue` | `AGENTS.md`, मेमोरी फाइलें और `git status` पढ़कर <= 10 लाइनों में सार बताता है। |
| **Claude Code** | `/continue` | `CLAUDE.md` → `AGENTS.md` पढ़कर तुरंत आगे काम बढ़ाता है। |
| **Codex** | `$continue` | (या `/skills` → `continue`)। वही लोकल स्किल इस्तेमाल करता है। |
| **Cursor / Windsurf / OpenClaw** | `/continue` | इंस्टॉल करते समय मौजूद होने पर अपने-आप जुड़ जाता है। |
| **DeepSeek / वेब चैट** | प्रॉम्प्ट पेस्ट करें | पहले `AGENTS.md`, `CONTEXT.md`, `HANDOFF.md` और `TASKS.md` पढ़ने को कहें। |

---

## बोनस 1: Obsidian में नोट बदलें = एजेंट की याददाश्त बदलें

<div align="center">
<img src="./assets/obsidian-vault.jpg" alt="सुनहरे धागों से एक ही चमकती Obsidian नोटबुक से एक साथ पढ़ते तीन पिक्सेल रोबोट" width="820" />
</div>

`--obsidian` के साथ `CONTEXT.md`, `TASKS.md`, और `HANDOFF.md` आपकी `docs/` वॉल्ट में रहते हैं (`docs/INDEX.md` के साथ) और रूट से फिज़िकली लिंक रहते हैं (Windows पर बिना एडमिन के NTFS हार्डलिंक; macOS/Linux पर सिमलिंक)। Obsidian में सेव करें और हर एजेंट तुरंत नया प्लान देखेगा।

---

## बोनस 2: भूलने से रोकने वाला गार्ड हुक

<div align="center">
<img src="./assets/hook-guard.jpg" alt="कोड लिखकर चुपचाप बाहर निकलने की कोशिश करते रोबोट को मैकेनिकल हुक-आर्म रोककर चेकलिस्ट की ओर इशारा करता हुआ" width="820" />
</div>

**Antigravity** और **Claude Code** के लिए क्रॉस-प्लेटफ़ॉर्म `PostToolUse` + `Stop` हुक (`hooks/handoff-guard.mjs`):
- बिना `HANDOFF.md` वाले सामान्य प्रोजेक्ट्स को बिल्कुल नहीं छेड़ता।
- सामान्य बातचीत या सिर्फ पढ़ने पर कभी ट्रिगर नहीं होता।
- अगर कोड बदला गया पर `HANDOFF.md` अपडेट नहीं हुआ, तो **सिर्फ एक बार** याद दिलाता है (कोई अनंत लूप नहीं)।
- बदलाव से पहले `.handoff-guard.bak` बैकअप बनाता है और `node bin/cli.mjs uninstall` से साफ हट जाता है।

---

## CLI कमांड्स

```bash
node bin/cli.mjs install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
node bin/cli.mjs uninstall
node bin/cli.mjs init [dir] [--obsidian] [--lang en|zh] [--force]
node bin/cli.mjs doctor [dir]
```

टेस्ट चलाएँ:
```bash
npm test
```

---

अगर यह टूल रात 2 बजे आपको फिर से प्रोजेक्ट समझाने से बचा ले, तो बेझिझक इस्तेमाल करें! और अगर आपको रेट्रो-पिक्सेल हॉरर गेम पसंद हैं, तो उस गेम को भी देखें जिसने इसे बनवाया: [**Xingfuli 404 (`scare_game`)**](https://github.com/waitaoxiao985/scare_game).

[MIT License](./LICENSE)
