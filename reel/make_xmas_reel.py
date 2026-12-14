"""クリスマス向け：Wilton口金 即日発送＋チュンソル餡 リール 1080x1920 / 約20秒。

使い方: python3 reel/make_xmas_reel.py → reel/tokki_xmas_reel.mp4

視聴者（45〜64歳中心）向けのルール:
- 1コマ目から文字を出す（表紙になるため、最初の場面はフェードインしない）
- 一番小さい文字でも 54px 以上、1場面3秒以上
口金はピンク背景、あんこはベージュ水玉背景。
"""
import math

from make_practice_reel import background_anko
from make_reel import (ANKO, ASSETS, PINK, ROOT, W, WHITE, background, brand,
                       card, ease_back, ease_out, paste, pill, render, text)

OUT = ROOT / "reel" / "tokki_xmas_reel.mp4"
XMAS_RED = (196, 48, 58)
XMAS_GREEN = (46, 110, 70)
OCHRE = (196, 122, 32)

TIPS = [card(ASSETS / f"wilton{n}.png", (900, 600), fit=True) for n in (103, 104, 123, 124)]
CARD_1KG = card(ASSETS / "chunseol_1kg.png", (560, 560), radius=40, fit=True)


def scene_hook(base, d, t):
    # 表紙になる場面：1コマ目から全部見えている
    text(d, (W / 2, 560), "クリスマスデコに", 96, XMAS_GREEN)
    text(d, (W / 2, 700), "Wilton口金", 110, ANKO)
    pulse = 1 + 0.02 * math.sin(t * 5)
    pill(base, W / 2, 940, 860 * pulse, 200, XMAS_RED)
    text(d, (W / 2, 940), "即日発送できます！", 84, WHITE)
    text(d, (W / 2, 1150), "#103・#104・#123・#124", 64, ANKO)


def scene_tips(base, d, t):
    brand(base, d, "Wilton口金 在庫あり")
    a = ease_out(t / 0.4)
    text(d, (W / 2, 400), "在庫あります", 92, ANKO, alpha=a, base=base)
    pos = [(285, 720), (795, 720), (285, 1060), (795, 1060)]
    for i, (img, (x, y)) in enumerate(zip(TIPS, pos)):
        s = ease_back((t - 0.2 - i * 0.2) / 0.45)
        if s > 0:
            paste(base, img, x, y, scale=0.45 * (0.7 + 0.3 * s), alpha=min(1, s))
    a2 = ease_out((t - 1.2) / 0.4)
    if a2 > 0:
        text(d, (W / 2, 1360), "バラやお花のデコレーションに", 62, PINK, alpha=a2, base=base)


def scene_ship(base, d, t):
    brand(base, d, "Wilton口金 在庫あり")
    a = ease_out(t / 0.4)
    text(d, (W / 2, 620), "探している方が多い", 76, ANKO, alpha=a, base=base)
    text(d, (W / 2, 730), "Wilton口金", 92, ANKO, alpha=a, base=base)
    a2 = ease_back((t - 0.6) / 0.45)
    if a2 > 0:
        pill(base, W / 2, 960, 900 * min(1, a2), 200, XMAS_RED)
        if a2 > 0.6:
            text(d, (W / 2, 960), "TOKKIなら即日発送", 80, WHITE)
    a3 = ease_out((t - 1.3) / 0.4)
    if a3 > 0:
        text(d, (W / 2, 1170), "クリスマスに間に合います", 70, XMAS_GREEN, alpha=a3, base=base)


def scene_anko(base, d, t):
    brand(base, d, "チュンソル 白あん")
    a = ease_out(t / 0.4)
    text(d, (W / 2, 380), "チュンソル餡で", 84, ANKO, alpha=a, base=base)
    text(d, (W / 2, 500), "あんクリスマスケーキ", 92, XMAS_RED, alpha=a, base=base)
    text(d, (W / 2, 610), "に挑戦してみては？", 76, ANKO, alpha=a, base=base)
    s = ease_back((t - 0.4) / 0.5)
    if s > 0:
        paste(base, CARD_1KG, W / 2, 1000, scale=0.75 * (0.7 + 0.3 * s), alpha=min(1, s))
    a2 = ease_out((t - 1.1) / 0.4)
    if a2 > 0:
        pill(base, W / 2, 1360, 760, 130, OCHRE, alpha=a2)
        text(d, (W / 2, 1360), "開封前は常温保管OK", 62, WHITE, alpha=a2, base=base)


def scene_cta(base, d, t):
    a = ease_back(t / 0.45)
    pill(base, W / 2, 520, 940 * min(1, max(a, 0)), 260, XMAS_RED)
    if a > 0.6:
        text(d, (W / 2, 470), "コメントしてくださった方に", 60, WHITE)
        text(d, (W / 2, 570), "URLをお送りします", 66, WHITE)
    a2 = ease_out((t - 0.6) / 0.4)
    if a2 > 0:
        text(d, (W / 2, 780), "プロフィールのリンク", 64, ANKO, alpha=a2, base=base)
        text(d, (W / 2, 870), "からも買えます", 64, ANKO, alpha=a2, base=base)
    a3 = ease_back((t - 1.2) / 0.45)
    if a3 > 0:
        pulse = 1 + 0.03 * math.sin(t * 6)
        pill(base, W / 2, 1110, 940 * min(1, max(a3, 0)) * pulse, 240, XMAS_GREEN)
        if a3 > 0.6:
            text(d, (W / 2, 1065), "作っているお友だちにも", 62, WHITE)
            text(d, (W / 2, 1160), "教えてあげてね", 62, WHITE)


SCENES = [
    (3.4, scene_hook),
    (4.2, scene_tips),
    (3.2, scene_ship),
    (4.6, scene_anko),
    (4.0, scene_cta),
]

# あんこの場面だけベージュ背景
_ANKO_START = sum(dur for dur, _ in SCENES[:3])
_ANKO_END = _ANKO_START + SCENES[3][0]


def bg(g):
    return background_anko(g) if _ANKO_START <= g < _ANKO_END else background(g)


if __name__ == "__main__":
    render(SCENES, OUT, bg_fn=bg)
