#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_promo.py - render the agent-continue 45 s promo, 100 % locally.

    python promo/make_promo.py                    # full render -> promo.mp4
    python promo/make_promo.py --stills 1.5,5,40  # dump PNG stills only (fast layout check)
    python promo/make_promo.py --range 0,9        # silent test clip -> promo/_build/test_0_9.mp4
    python promo/make_promo.py --vo               # same film + English edge-tts voice-over
    python promo/make_promo.py --lang zh          # Chinese cut -> promo_zh.mp4 (copy in promo/copy_zh.py)
    python promo/make_promo.py --reuse-video      # keep the rendered picture, redo audio + mux only

Pipeline
  1. Pillow + numpy draw every frame (1920x1080 @ 60 fps) and pipe rawvideo into libx264.
  2. numpy synthesises the beat track (80 BPM, 3 bars = 9 s per scene) -> WAV.
  3. ffmpeg muxes H.264 + AAC into promo.mp4.

Nothing is uploaded and no existing repo file is touched; only promo/ and promo.mp4 are added.
Needs: Pillow, numpy, ffmpeg on PATH (edge-tts only for --vo).
"""
import argparse
import multiprocessing as mp
import os
import shutil
import subprocess
import sys
import time
import wave

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

# ----------------------------------------------------------------------------- config
W, H, FPS = 1920, 1080, 60
DUR = 45.0
NFRAMES = int(round(DUR * FPS))
BPM = 80.0
BEAT = 60.0 / BPM          # 0.75 s
BAR = BEAT * 4.0           # 3.0 s
SCENE_LEN = BAR * 3.0      # 9.0 s  -> 5 scenes = 45 s
CARD_LEN = BAR             # 3.0 s title card, then 6.0 s image shot
SR = 44100

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE) if os.path.basename(HERE).lower() == "promo" else HERE
ASSETS = os.path.join(ROOT, "assets")
BUILD = os.path.join(HERE, "_build")
OUT_DEFAULT = os.path.join(ROOT, "promo.mp4")

BG = (9, 11, 15)
INK = (236, 240, 245)
DIM = (132, 142, 158)
AMBER = (245, 176, 65)     # f5b041
TEAL = (79, 209, 197)      # 4fd1c5
RED = (245, 101, 101)      # f56565

FONT_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
FONT_FILES = {
    "cond": ["impact.ttf", "ariblk.ttf", "arialbd.ttf"],
    "heavy": ["ariblk.ttf", "arialbd.ttf", "impact.ttf"],
    "mono": ["consolab.ttf", "consola.ttf", "courbd.ttf", "cour.ttf"],
    "cjk": ["msyhbd.ttc", "simhei.ttf", "msyh.ttc", "Deng.ttf"],
}
_fonts = {}

URL = "github.com/waitaoxiao985/agent-continue"

SCENES_EN = [
    dict(
        key="pain", kicker="01 // THE PAIN",
        title=["QUOTA: 0%.", "\u201cWHAT'S THIS PROJECT?\u201d"],
        sub="50th time. 2 AM. 20 uncommitted files.",
        img="before-after.jpg", cam=(1.00, 1.07, (0.50, 0.50), (0.52, 0.50)),
        cap="STOP BEING THE HUMAN CLIPBOARD.",
        cap_sub="Without: 10 minutes of re-explaining   //   With: type /continue",
        extra=[("WITHOUT agent-continue", 90, 214, RED), ("WITH /continue", W // 2 + 70, 214, AMBER)],
    ),
    dict(
        key="relay", kicker="02 // INSTALL + RELAY",
        title=["/continue", "PICK UP THE BATON"],
        sub="The next agent is briefed in under 2 minutes.",
        img="hero-relay.jpg", cam=(1.08, 1.00, (0.50, 0.50), (0.50, 0.50)),
        cap="5 TINY FILES. ONE HANDOFF.",
        cap_sub="AGENTS.md \u00b7 CLAUDE.md \u00b7 CONTEXT.md \u00b7 TASKS.md \u00b7 HANDOFF.md (<= 120 words)",
        extra=[],
    ),
    dict(
        key="sync", kicker="03 // OBSIDIAN SYNC",
        title=["EDIT IN OBSIDIAN.", "AGENTS SEE IT INSTANTLY."],
        sub="docs/ is hardlinked to the repo. Zero sync scripts.",
        img="obsidian-vault.jpg", cam=(1.02, 1.10, (0.50, 0.52), (0.53, 0.55)),
        cap="YOUR VAULT IS THE SOURCE OF TRUTH.",
        cap_sub="Windows: hardlinks   //   macOS + Linux: symlinks   //   no sync scripts",
        extra=[],
    ),
    dict(
        key="guard", kicker="04 // ANTI-FORGET GUARD",
        title=["\u201cALL DONE!\u201d", "HANDOFF NOT UPDATED?"],
        sub="PostToolUse + Stop guard hook. One gentle tap.",
        img="hook-guard.jpg", cam=(1.10, 1.01, (0.55, 0.50), (0.50, 0.50)),
        cap="IT TAPS THE ROBOT ON THE SHOULDER. ONCE.",
        cap_sub="Silent on normal projects   //   no infinite loops   //   non-destructive",
        extra=[],
    ),
    dict(key="github", kicker="05 // OPEN SOURCE", img=None),
]
IMG_ORDER = ["before-after.jpg", "hero-relay.jpg", "obsidian-vault.jpg", "hook-guard.jpg"]
CUTS = [3.0, 9.0, 12.0, 18.0, 21.0, 27.0, 30.0, 36.0]   # card->shot and scene cuts

VO_EN = [
    (0.4, "Quota hits zero. You switch agents. And the new one asks what the project is. Again."),
    (9.4, "Type slash continue. The next agent reads the handoff and picks up the baton."),
    (18.4, "Turn on Obsidian sync, and edit your agent's memory right inside your vault."),
    (27.4, "The guard hook taps the robot when it forgets to update the handoff."),
    (36.4, "agent-continue. Zero dependencies, MIT licensed. Grab it on GitHub."),
]

HUD_EN = "MIT  \u00b7  ZERO-DEP  \u00b7  NODE >= 18"
END_EN = dict(title="agent-continue", url=URL, npx="npx skills add waitaoxiao985/agent-continue",
              badges="MIT   \u00b7   ZERO DEPENDENCIES   \u00b7   NODE >= 18",
              cta="// star it if it saves your 2 AM")
VOICE_EN = "en-US-AndrewNeural"

LANG = "en"
SCENES, VO_LINES, HUD_TXT, END_TXT, VOICE_TXT = SCENES_EN, VO_EN, HUD_EN, END_EN, VOICE_EN


def _load_copy(lang):
    if lang == "en":
        return SCENES_EN, VO_EN, HUD_EN, END_EN, VOICE_EN
    import copy_zh
    return copy_zh.build(W, AMBER, RED)


def set_lang(lang):
    global LANG, SCENES, VO_LINES, HUD_TXT, END_TXT, VOICE_TXT
    if lang not in ("en", "zh"):
        raise SystemExit("unknown --lang %r (use en or zh)" % lang)
    LANG = lang
    SCENES, VO_LINES, HUD_TXT, END_TXT, VOICE_TXT = _load_copy(lang)

A = {}   # per-process asset cache


# ----------------------------------------------------------------------------- helpers
def clamp01(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def ease_out(x):
    x = clamp01(x)
    return 1.0 - (1.0 - x) ** 3


def font(kind, size):
    key = (kind, int(size))
    if key not in _fonts:
        path = None
        for name in FONT_FILES[kind]:
            p = os.path.join(FONT_DIR, name)
            if os.path.exists(p):
                path = p
                break
        if path is None:
            raise SystemExit("no usable font found for '%s' in %s" % (kind, FONT_DIR))
        _fonts[key] = ImageFont.truetype(path, int(size))
    return _fonts[key]


def _runs(text, kind):
    """Split text into (run, font kind): ASCII keeps `kind`, CJK falls back to the CJK face."""
    out, cur, cur_cjk = [], "", None
    for ch in text:
        c = ord(ch) > 0x2E80
        if cur and c != cur_cjk:
            out.append((cur, "cjk" if cur_cjk else kind))
            cur = ""
        cur += ch
        cur_cjk = c
    if cur:
        out.append((cur, "cjk" if cur_cjk else kind))
    return out


def text_width(text, kind, size):
    return sum(font(k, size).getlength(r) for r, k in _runs(text, kind))


def fit_size(text, kind, max_w, size):
    while size > 20 and text_width(text, kind, size) > max_w:
        size -= 4
    return size


_LUTS = {}


def _lut(op):
    k = int(round(op * 64))
    if k not in _LUTS:
        f = k / 64.0
        _LUTS[k] = [min(255, int(i * f)) for i in range(256)]
    return _LUTS[k]


class Layer:
    """Pre-rendered RGBA sprite with a position; draw() pastes it with an opacity."""

    def __init__(self, rgba, x, y):
        self.rgb = rgba.convert("RGB")
        self.a = rgba.getchannel("A")
        self.x, self.y = int(round(x)), int(round(y))
        self.w, self.h = rgba.size

    def draw(self, base, op=1.0, dx=0, dy=0, clip_w=None, clip_h=None):
        if op <= 0.004:
            return
        mask = self.a if op >= 0.996 else self.a.point(_lut(op))
        cw = self.w if clip_w is None else max(0, min(self.w, int(clip_w)))
        ch = self.h if clip_h is None else max(0, min(self.h, int(clip_h)))
        if cw <= 0 or ch <= 0:
            return
        pos = (self.x + int(dx), self.y + int(dy))
        if cw != self.w or ch != self.h:
            base.paste(self.rgb.crop((0, 0, cw, ch)), pos, mask.crop((0, 0, cw, ch)))
        else:
            base.paste(self.rgb, pos, mask)


def text_layer(text, kind, size, fill, x, y, anchor="ls", max_w=None, glow=0, glow_color=None, split=0):
    """Render `text` once; (x, y) is the anchor point in frame coordinates.

    Mixed text is drawn run by run: ASCII keeps `kind`, CJK falls back to the CJK face.
    """
    if max_w:
        size = fit_size(text, kind, max_w, size)
    runs = _runs(text, kind)
    adv = [font(k, size).getlength(r) for r, k in runs]
    total = sum(adv)
    ax = {"l": 0.0, "m": -total / 2.0, "r": -total}[anchor[0]]
    boxes = [font(k, size).getbbox(r, anchor="ls") for r, k in runs]
    l = ax + boxes[0][0]
    r = ax + total - adv[-1] + boxes[-1][2]
    t = min(b[1] for b in boxes)
    b = max(b[3] for b in boxes)
    pad = int(glow * 3 + 6)
    img = Image.new("RGBA", (int(r - l) + pad * 2, int(b - t) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = pad - l + ax
    for (run, k), a in zip(runs, adv):
        d.text((cx, pad - t), run, font=font(k, size), fill=tuple(fill) + (255,), anchor="ls")
        cx += a
    if split:                                   # chromatic aberration: cheap "hardcore" edge
        rr, gg, bb, aa = img.split()
        img = Image.merge("RGBA", (ImageChops.offset(rr, split, 0), gg, ImageChops.offset(bb, -split, 0), aa))
    if glow:
        a = img.getchannel("A").filter(ImageFilter.GaussianBlur(glow))
        g = Image.new("RGBA", img.size, tuple(glow_color or fill) + (0,))
        g.putalpha(a.point(lambda v: int(v * 0.6)))
        img = Image.alpha_composite(g, img)
    lay = Layer(img, x - pad + l, y - pad + t)
    lay.pad, lay.size = pad, size
    return lay


def rect_layer(w, h, fill, x, y, alpha=255):
    img = Image.new("RGBA", (max(1, int(w)), max(1, int(h))), tuple(fill) + (alpha,))
    return Layer(img, x, y)


def reveal(layer, base, lt, t0, dur=0.32, slide=-40):
    p = ease_out((lt - t0) / dur)
    if p > 0:
        layer.draw(base, p, dx=slide * (1.0 - p))


def add_grain(img, sigma):
    rng = np.random.default_rng(11)
    arr = np.asarray(img).astype(np.float32)
    arr += rng.normal(0.0, sigma, (img.height, img.width, 1)).astype(np.float32)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def cover_resize(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    x0, y0 = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def kenburns(src, z, cx, cy):
    """Camera: show a z-scaled window of `src` centred on (cx, cy), sub-pixel smooth."""
    iw, ih = src.size
    base = max(W / iw, H / ih)
    vw, vh = W / (base * z), H / (base * z)
    x0 = min(max(cx * iw - vw / 2.0, 0.0), iw - vw)
    y0 = min(max(cy * ih - vh / 2.0, 0.0), ih - vh)
    return src.transform((W, H), Image.EXTENT, (x0, y0, x0 + vw, y0 + vh), Image.BICUBIC)


# ----------------------------------------------------------------------------- assets
def build_overlay(bottom=False, top=False):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = (xx - W / 2.0) / (W / 2.0), (yy - H / 2.0) / (H / 2.0)
    r = np.sqrt(dx * dx + dy * dy)
    a = np.clip((r - 0.62) / 0.80, 0, 1) ** 1.7 * 0.72                 # vignette
    if bottom:
        a = np.maximum(a, np.clip((yy - 600) / (H - 600.0), 0, 1) ** 1.2 * 0.92)
    if top:
        a = np.maximum(a, np.clip((240 - yy) / 240.0, 0, 1) ** 1.1 * 0.80)
    a[::3, :] = np.maximum(a[::3, :], 0.075)                           # scanlines
    alpha = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "L")
    return Layer(Image.merge("RGBA", (*Image.new("RGB", (W, H), (0, 0, 0)).split(), alpha)), 0, 0)


def build_card_bg():
    bw, bh = int(W * 1.14), int(H * 1.14)
    img = Image.new("RGB", (bw, bh), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, bw, 96):
        d.line([(x, 0), (x, bh)], fill=(18, 22, 29), width=2)
    for y in range(0, bh, 96):
        d.line([(0, y), (bw, y)], fill=(18, 22, 29), width=2)
    for cx, cy, rad, col, amt in ((0.14, 0.56, 640, AMBER, 0.20), (0.88, 0.18, 520, TEAL, 0.12)):
        m = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(m).ellipse([cx * bw - rad, cy * bh - rad, cx * bw + rad, cy * bh + rad], fill=int(255 * amt))
        m = m.filter(ImageFilter.GaussianBlur(230))
        img = Image.composite(Image.new("RGB", (bw, bh), col), img, m)
    return add_grain(img, 1.3)


def build_end_bg():
    bw, bh = int(W * 1.14), int(H * 1.14)
    tw, th = bw // 2, bh // 2
    img = Image.new("RGB", (bw, bh), BG)
    for k, name in enumerate(IMG_ORDER):
        im = cover_resize(Image.open(os.path.join(ASSETS, name)).convert("RGB"), tw, th)
        img.paste(im, ((k % 2) * tw, (k // 2) * th))
    img = img.filter(ImageFilter.GaussianBlur(3))
    img = Image.blend(Image.new("RGB", (bw, bh), BG), img, 0.34)
    m = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(m).rectangle([int(bw * 0.05), int(bh * 0.12), int(bw * 0.95), int(bh * 0.94)], fill=170)
    m = m.filter(ImageFilter.GaussianBlur(130))
    img = Image.composite(Image.new("RGB", (bw, bh), BG), img, m)
    return add_grain(img, 1.3)


def load_src(name):
    im = Image.open(os.path.join(ASSETS, name)).convert("RGB")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2.5, percent=55, threshold=3))


def build_assets():
    if A:
        return
    A["card_bg"] = build_card_bg()
    A["end_bg"] = build_end_bg()
    A["ov_card"] = build_overlay()
    A["ov_shot"] = build_overlay(bottom=True, top=True)
    A["hud_right"] = text_layer(HUD_TXT, "mono", 24, DIM, W - 70, 78, anchor="rs", glow=6, glow_color=(0, 0, 0))
    A["tag_dot"] = rect_layer(14, 14, AMBER, 70, 62)

    for sc in SCENES:
        k = "c_" + sc["key"]
        A[k + "_kick"] = text_layer(sc["kicker"], "mono", 34, TEAL, 170, 396)
        if sc["img"]:
            s = min(fit_size(sc["title"][0], "cond", 1620, 200), fit_size(sc["title"][1], "cond", 1620, 200))
            A[k + "_l1"] = text_layer(sc["title"][0], "cond", s, INK, 170, 580, split=2)
            A[k + "_l2"] = text_layer(sc["title"][1], "cond", s, AMBER, 170, 580 + s * 1.02, split=2)
            A[k + "_sub"] = text_layer(sc["sub"], "mono", 30, DIM, 170, 580 + s * 1.02 + 92)
            A[k + "_bar"] = rect_layer(12, 560, AMBER, 120, 330)

            k = "s_" + sc["key"]
            A[k + "_tag"] = text_layer(sc["kicker"], "mono", 26, INK, 96, 78, glow=6, glow_color=(0, 0, 0))
            A[k + "_cap"] = text_layer(sc["cap"], "cond", 96, INK, 70, 930, max_w=1680, glow=10, glow_color=(0, 0, 0))
            A[k + "_sub"] = text_layer(sc["cap_sub"], "mono", 28, AMBER, 70, 992)
            A[k + "_extra"] = []
            for t, x, y, c in sc["extra"]:          # label on a dark chip so it survives bright art
                tw = int(text_width(t, "mono", 30))
                A[k + "_extra"].append([rect_layer(tw + 40, 54, (0, 0, 0), x - 18, y - 38, alpha=170),
                                        rect_layer(5, 54, c, x - 18, y - 38),
                                        text_layer(t, "mono", 30, c, x, y)])
            A["src_" + sc["img"]] = load_src(sc["img"])

    A["e_kick"] = text_layer(SCENES[-1]["kicker"], "mono", 34, TEAL, 170, 300)
    A["e_title"] = text_layer(END_TXT["title"], "cond", 240, INK, 170, 520, max_w=1620, split=3)
    A["e_url"] = text_layer(END_TXT["url"], "mono", 58, AMBER, 170, 652, glow=14, glow_color=AMBER)
    A["e_url_adv"] = [font("mono", 58).getlength(END_TXT["url"][:i]) for i in range(len(END_TXT["url"]) + 1)]
    A["e_line"] = rect_layer(A["e_url_adv"][-1], 4, AMBER, 170, 678)
    A["e_npx"] = text_layer(END_TXT["npx"], "mono", 34, INK, 170, 764)
    A["e_badges"] = text_layer(END_TXT["badges"], "mono", 28, DIM, 170, 826)
    A["e_cta"] = text_layer(END_TXT["cta"], "mono", 30, TEAL, 170, 900)
    A["e_bar"] = rect_layer(12, 690, AMBER, 120, 236)


# ----------------------------------------------------------------------------- frames
def frame_card(sc, lt):
    fr = kenburns(A["card_bg"], 1.0 + 0.05 * lt / CARD_LEN, 0.5, 0.5)
    A["ov_card"].draw(fr)
    k = "c_" + sc["key"]
    bar = A[k + "_bar"]
    bar.draw(fr, 1.0, clip_h=bar.h * ease_out(lt / 0.45))
    reveal(A[k + "_kick"], fr, lt, 0.08, slide=-30)
    reveal(A[k + "_l1"], fr, lt, 0.20, slide=-60)
    reveal(A[k + "_l2"], fr, lt, 0.38, slide=-60)
    reveal(A[k + "_sub"], fr, lt, 0.70, slide=-30)
    return fr


def frame_shot(sc, lt):
    dur = SCENE_LEN - CARD_LEN
    p = lt / dur
    z0, z1, c0, c1 = sc["cam"]
    fr = kenburns(A["src_" + sc["img"]], z0 + (z1 - z0) * p, c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p)
    A["ov_shot"].draw(fr)
    k = "s_" + sc["key"]
    A["tag_dot"].draw(fr, ease_out(lt / 0.25))
    reveal(A[k + "_tag"], fr, lt, 0.05, slide=-20)
    for i, group in enumerate(A[k + "_extra"]):
        for lay in group:
            reveal(lay, fr, lt, 0.35 + 0.18 * i, slide=0)
    reveal(A[k + "_cap"], fr, lt, 0.22, slide=-50)
    reveal(A[k + "_sub"], fr, lt, 0.55, slide=-30)
    return fr


def frame_end(lt):
    fr = kenburns(A["end_bg"], 1.0 + 0.09 * lt / SCENE_LEN, 0.5, 0.5)
    A["ov_card"].draw(fr)
    bar = A["e_bar"]
    bar.draw(fr, 1.0, clip_h=bar.h * ease_out(lt / 0.6))
    reveal(A["e_kick"], fr, lt, 0.12, slide=-30)
    reveal(A["e_title"], fr, lt, 0.32, slide=-70)

    t0, cps = 1.0, 34.0
    n = int(max(0, min(len(END_TXT["url"]), (lt - t0) * cps)))
    lay = A["e_url"]
    if n > 0:
        lay.draw(fr, 1.0, clip_w=lay.pad + A["e_url_adv"][n] + 6)
    if lt > t0 - 0.35 and (n < len(END_TXT["url"]) or int(lt * 2.5) % 2 == 0):       # block cursor
        cx = lay.x + lay.pad + A["e_url_adv"][n] + 8
        ImageDraw.Draw(fr).rectangle([cx, 652 - 46, cx + 30, 652 + 8], fill=AMBER)

    A["e_line"].draw(fr, 1.0, clip_w=A["e_line"].w * ease_out((lt - 2.2) / 0.6))
    reveal(A["e_npx"], fr, lt, 2.7, slide=-30)
    reveal(A["e_badges"], fr, lt, 3.2, slide=-30)
    reveal(A["e_cta"], fr, lt, 4.2, slide=-30)
    return fr


def draw_hud(fr, t, sc, on_shot):
    if on_shot:
        pass
    d = ImageDraw.Draw(fr)
    y = H - 16
    d.rectangle([0, y, W, y + 6], fill=(26, 30, 38))
    d.rectangle([0, y, int(W * t / DUR), y + 6], fill=AMBER)
    for k in range(1, 5):
        x = int(W * k / 5)
        d.rectangle([x - 1, y - 6, x + 1, y + 6], fill=(70, 78, 92))
    d.text((W - 70, H - 40), "%02d:%02d / 00:45" % (int(t) // 60, int(t) % 60), font=font("mono", 22), fill=DIM, anchor="rs")
    A["hud_right"].draw(fr, 0.85)


def glitch(arr, t):
    d = min(abs(t - c) for c in CUTS)
    if d > 0.075:
        return arr
    rng = np.random.default_rng(int(t * 1000) + 5)
    k = int(round((1.0 - d / 0.075) * 16))
    out = arr.copy()
    out[:, :, 0] = np.roll(arr[:, :, 0], k, axis=1)
    out[:, :, 2] = np.roll(arr[:, :, 2], -k, axis=1)
    for _ in range(6):
        y0 = int(rng.integers(0, H - 120))
        hh = int(rng.integers(8, 110))
        out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], int(rng.integers(-160, 160)), axis=1)
    if d < 1.0 / FPS:
        out = np.minimum(out.astype(np.int16) + 34, 255).astype(np.uint8)
    return out


def render_frame(i):
    t = i / FPS
    si = min(int(t // SCENE_LEN), len(SCENES) - 1)
    lt = t - si * SCENE_LEN
    sc = SCENES[si]
    if sc["img"] is None:
        fr = frame_end(lt)
        on_shot = False
    elif lt < CARD_LEN:
        fr = frame_card(sc, lt)
        on_shot = False
    else:
        fr = frame_shot(sc, lt - CARD_LEN)
        on_shot = True
    draw_hud(fr, t, sc, on_shot)
    arr = np.asarray(fr)
    if t < 0.35:
        arr = (arr * (t / 0.35)).astype(np.uint8)
    elif t > DUR - 0.4:
        arr = (arr * max(0.0, (DUR - t) / 0.4)).astype(np.uint8)
    return glitch(arr, t).tobytes()


def _init(lang):
    set_lang(lang)
    build_assets()


# ----------------------------------------------------------------------------- audio
def bandnoise(m, lo, hi, rng):
    x = rng.standard_normal(m)
    X = np.fft.rfft(x)
    f = np.maximum(np.fft.rfftfreq(m, 1.0 / SR), 1.0)
    g = 1.0 / (1.0 + (lo / f) ** 4) / (1.0 + (f / hi) ** 4)
    y = np.fft.irfft(X * g, m)
    return y / (np.max(np.abs(y)) + 1e-9)


def synth_bgm(path):
    """Light lo-fi beat: 80 BPM, 15 bars. Bars 0/3/6/9/12 (the title cards) are sparse, then the beat drops."""
    rng = np.random.default_rng(20261208)
    n = int(round(DUR * SR))
    step = BEAT / 4.0
    kick_b, snare_b, hat_b, bass_b = (np.zeros(n) for _ in range(4))
    pad_b, fx_b = np.zeros((n, 2)), np.zeros((n, 2))

    def place(bus, sig, t0, gain=1.0, pan=0.5):
        i0 = int(round(t0 * SR))
        if i0 >= n or i0 < 0:
            return
        m = min(len(sig), n - i0)
        if bus.ndim == 1:
            bus[i0:i0 + m] += sig[:m] * gain
        elif sig.ndim == 1:
            bus[i0:i0 + m, 0] += sig[:m] * gain * (1.0 - pan) * 2.0
            bus[i0:i0 + m, 1] += sig[:m] * gain * pan * 2.0
        else:
            bus[i0:i0 + m] += sig[:m] * gain

    def kick():
        tt = np.arange(int(0.42 * SR)) / SR
        ph = 2 * np.pi * np.cumsum(44 + 110 * np.exp(-tt / 0.035)) / SR
        body = np.sin(ph) * np.exp(-tt / 0.13)
        click = rng.standard_normal(len(tt)) * np.exp(-tt / 0.0025) * 0.16
        return np.tanh((body + click) * 1.8)

    def snare():
        tt = np.arange(int(0.30 * SR)) / SR
        nz = bandnoise(len(tt), 900, 5200, rng) * np.exp(-tt / 0.07)
        tone = np.sin(2 * np.pi * 185 * tt) * np.exp(-tt / 0.05) * 0.5
        return np.tanh((nz * 0.9 + tone) * 1.4)

    def hat(open_=False):
        d = 0.24 if open_ else 0.06
        tt = np.arange(int(d * SR)) / SR
        return bandnoise(len(tt), 6500, 15000, rng) * np.exp(-tt / (0.09 if open_ else 0.018))

    def bass(freq, dur):
        tt = np.arange(int(dur * SR)) / SR
        env = np.minimum(tt / 0.01, 1.0) * np.exp(-tt / (dur * 0.55))
        s = np.sin(2 * np.pi * freq * tt) + 0.28 * np.sin(4 * np.pi * freq * tt) + 0.08 * np.sin(6 * np.pi * freq * tt)
        return np.tanh(s * env * 1.3)

    def pad(freqs, dur):
        tt = np.arange(int(dur * SR)) / SR
        env = np.minimum(tt / 0.6, 1.0) * np.minimum((dur - tt) / 0.5, 1.0)
        trem = 1.0 + 0.08 * np.sin(2 * np.pi * 0.33 * tt)
        L, R = np.zeros(len(tt)), np.zeros(len(tt))
        for f0 in freqs:
            for det, pan in ((-0.0035, 0.25), (0.0035, 0.75)):
                s = np.sin(2 * np.pi * f0 * (1 + det) * tt + rng.uniform(0, 6.283))
                L += s * (1 - pan)
                R += s * pan
        return np.stack([L * env * trem, R * env * trem], axis=1) / len(freqs)

    def whoosh(dur=0.9):
        m = int(dur * SR)
        tt = np.arange(m) / SR
        return bandnoise(m, 400, 9000, rng) * (tt / dur) ** 2.5

    def impact():
        tt = np.arange(int(0.5 * SR)) / SR
        sub = np.sin(2 * np.pi * (60 * np.exp(-tt / 0.08) + 38) * tt) * np.exp(-tt / 0.18)
        nz = bandnoise(len(tt), 2000, 12000, rng) * np.exp(-tt / 0.05) * 0.35
        return np.tanh(sub * 1.2) + nz

    chords = [(55.00, [110.00, 130.81, 164.81, 246.94]),      # Am
              (43.65, [87.31, 110.00, 130.81, 164.81]),        # F
              (49.00, [98.00, 123.47, 146.83, 196.00])]        # G
    sparse = {0, 3, 6, 9, 12}
    kick_times = []
    K, S, Hh = kick(), snare(), hat()
    for bar in range(15):
        t0 = bar * BAR
        root, tones = chords[bar % 3] if bar != 14 else chords[0]
        place(pad_b, pad(tones, BAR + 0.35), t0, 0.26)
        if bar in sparse:
            place(kick_b, K, t0, 0.95)
            kick_times.append(t0)
            place(bass_b, bass(root, 2.4), t0, 0.50)
            for s in (14, 15):
                place(snare_b, snare(), t0 + s * step, 0.30 + 0.12 * (s - 14))
            for s in range(8, 16, 2):
                place(hat_b, Hh, t0 + s * step, 0.10, 0.62)
        else:
            for s in (0, 7, 10):
                place(kick_b, K, t0 + s * step, 0.95)
                kick_times.append(t0 + s * step)
                place(bass_b, bass(root, 0.62), t0 + s * step, 0.55)
            place(bass_b, bass(root * 1.5, 0.28), t0 + 14 * step, 0.40)
            for s in (4, 12):
                place(snare_b, snare(), t0 + s * step, 0.46)
            for s in range(0, 16, 2):
                place(hat_b, Hh, t0 + s * step, 0.16 if s % 4 == 0 else 0.10, 0.62)
            place(hat_b, hat(True), t0 + 6 * step, 0.10, 0.62)
    for c in CUTS:
        place(fx_b, whoosh(), c - 0.9, 0.20)
        place(fx_b, impact(), c, 0.45)

    duck = np.ones(n)                                   # side-chain: pad + bass breathe around the kick
    m = int(0.35 * SR)
    shape = 1.0 - 0.55 * np.exp(-np.arange(m) / (0.09 * SR))
    for tk in kick_times:
        i0 = int(round(tk * SR))
        mm = min(m, n - i0)
        duck[i0:i0 + mm] = np.minimum(duck[i0:i0 + mm], shape[:mm])
    pad_b *= duck[:, None]
    bass_b *= duck

    mix = np.stack([kick_b + snare_b + bass_b + hat_b + fx_b[:, 0] + pad_b[:, 0],
                    kick_b + snare_b + bass_b + hat_b + fx_b[:, 1] + pad_b[:, 1]], axis=1)
    mix = np.tanh(mix * 0.85)
    mix *= 0.70 / (np.max(np.abs(mix)) + 1e-9)
    fi, fo = int(0.01 * SR), int(1.4 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write_wav(path, mix)


def write_wav(path, data):
    pcm = (np.clip(data, -1, 1) * 32767.0).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(pcm.shape[1] if pcm.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def read_wav(path):
    with wave.open(path, "rb") as w:
        ch = w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    return a.reshape(-1, ch) if ch > 1 else a


def tts_lines(voice, ffmpeg, ffprobe):
    exe = shutil.which("edge-tts")
    base = [exe] if exe else [sys.executable, "-m", "edge_tts"]
    out = []
    slot = SCENE_LEN - 0.8
    for i, (t0, text) in enumerate(VO_LINES):
        mp3, wav = os.path.join(BUILD, "vo_%d.mp3" % i), os.path.join(BUILD, "vo_%d.wav" % i)
        r = subprocess.run(base + ["--voice", voice, "--text", text, "--write-media", mp3],
                           capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(mp3) or os.path.getsize(mp3) < 2000:
            raise RuntimeError("edge-tts failed on line %d: %s" % (i, (r.stderr or r.stdout)[-300:]))
        dur = float(subprocess.check_output([ffprobe, "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", mp3]).decode().strip())
        af = ["aresample=%d" % SR]
        if dur > slot:
            af.append("atempo=%.4f" % min(2.0, dur / slot))
        subprocess.check_call([ffmpeg, "-y", "-loglevel", "error", "-i", mp3, "-af", ",".join(af),
                               "-ac", "1", "-c:a", "pcm_s16le", wav])
        out.append((t0, wav))
    return out


def mix_vo(bgm_path, vo, out_path):
    bgm = read_wav(bgm_path)
    n = len(bgm)
    mix, duck = bgm.copy(), np.ones(n)
    for t0, wav in vo:
        v = read_wav(wav)
        v = v / (np.max(np.abs(v)) + 1e-9) * 0.82
        i0 = int(t0 * SR)
        m = min(len(v), n - i0)
        mix[i0:i0 + m, 0] += v[:m]
        mix[i0:i0 + m, 1] += v[:m]
        duck[max(0, i0 - int(0.10 * SR)):min(n, i0 + m + int(0.20 * SR))] = 0.40
    k = int(0.09 * SR)
    duck = np.convolve(duck, np.ones(k) / k, mode="same")
    mix -= bgm * (1.0 - duck)[:, None]
    write_wav(out_path, np.tanh(mix * 1.05))


# ----------------------------------------------------------------------------- render
def render_video(path, ffmpeg, workers, f0=0, f1=NFRAMES, crf=18):
    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
           "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-profile:v", "high", "-level", "4.2",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
           "-an", path]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t_start = time.time()
    batch, done = 96, 0
    with mp.Pool(workers, initializer=_init, initargs=(LANG,)) as pool:
        for b0 in range(f0, f1, batch):
            frames = pool.map(render_frame, range(b0, min(b0 + batch, f1)), chunksize=4)
            for buf in frames:
                enc.stdin.write(buf)
            done += len(frames)
            el = time.time() - t_start
            print("  [video] %4d/%d frames  %5.1f fps  eta %3.0fs" % (done, f1 - f0, done / max(el, 1e-6),
                                                                     (f1 - f0 - done) / max(done / max(el, 1e-6), 1e-6)), flush=True)
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg video encode failed")


def main():
    ap = argparse.ArgumentParser(description="Render the agent-continue promo locally.")
    ap.add_argument("--lang", default="en", choices=["en", "zh"], help="copy language; zh loads promo/copy_zh.py")
    ap.add_argument("--out", default=None)
    ap.add_argument("--stills", default="", help="comma separated seconds; writes PNGs to promo/_build/stills")
    ap.add_argument("--range", default="", help="a,b seconds: render a silent test clip only")
    ap.add_argument("--vo", action="store_true", help="add an English edge-tts voice-over")
    ap.add_argument("--voice", default=None, help="edge-tts voice; default follows --lang")
    ap.add_argument("--workers", type=int, default=max(2, min(14, (os.cpu_count() or 4) - 2)))
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--reuse-video", action="store_true", help="reuse promo/_build/video.mp4, redo audio + mux only")
    a = ap.parse_args()
    set_lang(a.lang)
    if a.out is None:
        a.out = OUT_DEFAULT if a.lang == "en" else os.path.join(ROOT, "promo_%s.mp4" % a.lang)

    ffmpeg = shutil.which("ffmpeg") or os.environ.get("FFMPEG")
    ffprobe = shutil.which("ffprobe") or os.environ.get("FFPROBE")
    if not ffmpeg:
        raise SystemExit("ffmpeg not found on PATH")
    os.makedirs(BUILD, exist_ok=True)
    with open(os.path.join(BUILD, ".gitignore"), "w") as fh:
        fh.write("*\n")

    if a.stills:
        build_assets()
        sd = os.path.join(BUILD, "stills")
        os.makedirs(sd, exist_ok=True)
        for s in a.stills.split(","):
            t = float(s)
            buf = render_frame(int(round(t * FPS)))
            p = os.path.join(sd, "still_%05.2f.png" % t)
            Image.frombytes("RGB", (W, H), buf).save(p)
            print("still", p)
        return

    if a.range:
        t0, t1 = (float(x) for x in a.range.split(","))
        test = os.path.join(BUILD, "test_%g_%g.mp4" % (t0, t1))
        render_video(test, ffmpeg, a.workers, int(t0 * FPS), int(t1 * FPS), a.crf)
        print("test clip:", test)
        return

    video, bgm = os.path.join(BUILD, "video.mp4"), os.path.join(BUILD, "bgm.wav")
    print("ffmpeg :", ffmpeg)
    print("workers:", a.workers)
    if not (a.reuse_video and os.path.exists(video)):
        render_video(video, ffmpeg, a.workers, crf=a.crf)
    synth_bgm(bgm)
    audio = bgm
    if a.vo:
        try:
            audio = os.path.join(BUILD, "mix_vo.wav")
            mix_vo(bgm, tts_lines(a.voice or VOICE_TXT, ffmpeg, ffprobe), audio)
            print("voice-over: ok (%s)" % (a.voice or VOICE_TXT))
        except Exception as e:                                  # keep the film, just without VO
            print("voice-over skipped:", e)
            audio = bgm
    subprocess.check_call([ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", video, "-i", audio,
                           "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                           "-movflags", "+faststart", a.out])
    print("done:", a.out, "(%.1f MB)" % (os.path.getsize(a.out) / 1e6))


if __name__ == "__main__":
    main()
