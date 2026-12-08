# -*- coding: utf-8 -*-
"""Chinese copy for make_promo.py (loaded with --lang zh). Wording follows README.zh-CN.md."""


def build(w, amber, red):
    scenes = [
        dict(
            key="pain", kicker="01 // 痛点",
            title=["额度见底。", "“这个项目是做什么的？”"],
            sub="二十几个未提交文件，全得从头再解释一遍。",
            img="before-after.jpg", cam=(1.00, 1.07, (0.50, 0.50), (0.52, 0.50)),
            cap="别再当人肉复读机。",
            cap_sub="以前：花十分钟重新讲一遍   //   现在：敲一句 /continue",
            extra=[("没有 agent-continue", 90, 214, red), ("用了 /continue", w // 2 + 70, 214, amber)],
        ),
        dict(
            key="relay", kicker="02 // 安装 + 接力",
            title=["/continue", "拿过接力棒就开工"],
            sub="2 分钟读完 4 份小文件 + git status。",
            img="hero-relay.jpg", cam=(1.08, 1.00, (0.50, 0.50), (0.50, 0.50)),
            cap="5 张小纸条，一次交接。",
            cap_sub="AGENTS.md · CLAUDE.md · CONTEXT.md · TASKS.md · HANDOFF.md（<= 300 字）",
            extra=[],
        ),
        dict(
            key="sync", kicker="03 // OBSIDIAN 同步",
            title=["在 OBSIDIAN 里改", "AGENT 立刻读到"],
            sub="docs/ 和根目录绑定为同一份文件。零同步脚本。",
            img="obsidian-vault.jpg", cam=(1.02, 1.10, (0.50, 0.52), (0.53, 0.55)),
            cap="改笔记，就等于改 AGENT 的记忆。",
            cap_sub="Windows：NTFS 硬链接   //   macOS + Linux：软链接   //   Ctrl+S 即生效",
            extra=[],
        ),
        dict(
            key="guard", kicker="04 // 防遗忘守卫钩子",
            title=["“全部搞定啦！”", "HANDOFF 忘了写？"],
            sub="PostToolUse + Stop 守卫脚本，温柔提醒一次。",
            img="hook-guard.jpg", cam=(1.10, 1.01, (0.55, 0.50), (0.50, 0.50)),
            cap="想拍屁股走人？它拉住你补写一次。",
            cap_sub="没开交接的项目完全隐身   //   绝不死循环   //   装前自动备份",
            extra=[],
        ),
        dict(key="github", kicker="05 // 开源", img=None),
    ]
    vo = [
        (0.4, "额度见底，你换了个 Agent。新的那个又问：这个项目是做什么的？"),
        (9.4, "敲一句斜杠 continue，下一个 Agent 两分钟读完交接，直接拿过接力棒。"),
        (18.4, "打开 Obsidian 同步，在库里改笔记，就等于改 Agent 的记忆。"),
        (27.4, "守卫钩子专治改完代码拍屁股走人，温柔提醒你补写一次。"),
        (36.4, "agent-continue，零依赖、MIT 协议。GitHub 上见。"),
    ]
    hud = "MIT  ·  零依赖  ·  NODE >= 18"
    end = dict(
        title="agent-continue",
        url="github.com/waitaoxiao985/agent-continue",
        npx="npx skills add waitaoxiao985/agent-continue",
        badges="MIT   ·   零依赖   ·   NODE >= 18",
        cta="// 帮你省下一次“前情提要”，就给个 Star",
    )
    return scenes, vo, hud, end, "zh-CN-YunxiNeural"
