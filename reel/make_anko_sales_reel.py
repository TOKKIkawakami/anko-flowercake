"""あんこ販売リール（年末年始向け）1080x1920 / 約17秒。

使い方: python3 reel/make_anko_sales_reel.py → reel/tokki_anko_newyear_reel.mp4

インサイト（視聴者の約77%が45〜64歳／最初の5秒で約半分が離脱／表紙が空白）を反映:
- 1コマ目から文字を出す（表紙になるため、最初の場面はフェードインしない）
- 一番小さい文字でも 54px 以上、1場面3秒以上
- 保管の話は必ず「開封前は」を付ける。他社名は出さない
"""
import math

from make_practice_reel import BG_ANKO, background_anko
from make_reel import (ANKO, ASSETS, ROOT, W, WHITE, brand, card, ease_back,
                       ease_out, paste, pill, render, text)

OUT = ROOT / "reel" / "tokki_anko_newyear_reel.mp4"
LABEL = "チュンソル 白あん"
OCHRE = (196, 122, 32)
GREEN = (98, 140, 40)
CARD_1KG = card(ASSETS / "chunseol_1kg.png", (620, 620), radius=40, fit=True)


def scene_hook(base, d, t):
    # 表紙になる場面：1コマ目から全部見えている状態にする
    text(d, (W / 2, 600), "年末年始のケーキ", 96, ANKO)
    text(d, (W / 2, 730), "あんフラワーで", 96, ANKO)
    text(d, (W / 2, 860), "作りませんか？", 96, ANKO)
    pulse = 1 + 0.02 * math.sin(t * 5)
    pill(base, W / 2, 1100, 820 * pulse, 190, OCHRE)
    text(d, (W / 2, 1100), "白あん、あります", 84, WHITE)
    text(d, (W / 2, 1300), "TOKKI", 60, ANKO)


def scene_product(base, d, t):
    brand(base, d, LABEL)
    a = ease_out(t / 0.4)
    text(d, (W / 2, 420), "韓国の白あん", 84, ANKO, alpha=a, base=base)
    text(d, (W / 2, 530), "チュンソル", 96, OCHRE, alpha=a, base=base)
    s = ease_back((t - 0.2) / 0.5)
    if s > 0:
        paste(base, CARD_1KG, W / 2, 960, scale=0.7 + 0.3 * s, alpha=min(1, s))
    a2 = ease_out((t - 0.8) / 0.4)
    if a2 > 0:
        text(d, (W / 2, 1380), "あんフラワーにおすすめ", 64, ANKO, alpha=a2, base=base)


def scene_merits(base, d, t):
    brand(base, d, LABEL)
    merits = [("開封前は", "常温で保管OK"), ("道具と一緒でも", "送料は1回分")]
    for i, (top, main) in enumerate(merits):
        ai = ease_back((t - 0.2 - i * 0.7) / 0.45)
        if ai <= 0:
            continue
        y = 640 + i * 480
        pill(base, W / 2, y, 940 * min(1, ai), 340, WHITE)
        if ai > 0.6:
            text(d, (180, y - 70), "✓", 80, GREEN)
            text(d, (W / 2 + 40, y - 70), top, 60, ANKO)
            text(d, (W / 2, y + 60), main, 88, OCHRE)


def scene_sizes(base, d, t):
    brand(base, d, LABEL)
    a = ease_out(t / 0.4)
    text(d, (W / 2, 420), "2つのサイズ", 88, ANKO, alpha=a, base=base)
    rows = [("1kg", "1,080円", "はじめての方に"), ("5kg", "4,860円", "お教室・たくさん作る方に")]
    for i, (kg, price, who) in enumerate(rows):
        ai = ease_back((t - 0.3 - i * 0.5) / 0.45)
        if ai <= 0:
            continue
        y = 720 + i * 380
        pill(base, W / 2, y, 940 * min(1, ai), 300, WHITE)
        if ai > 0.6:
            text(d, (230, y - 50), kg, 84, ANKO)
            text(d, (660, y - 50), price, 84, OCHRE)
            text(d, (W / 2, y + 70), who, 58, ANKO)
    a3 = ease_out((t - 1.4) / 0.4)
    if a3 > 0:
        text(d, (W / 2, 1360), "（税込・送料別）", 54, ANKO, bold=False, alpha=a3, base=base)


def scene_cta(base, d, t):
    a = ease_back(t / 0.45)
    pill(base, W / 2, 520, 900 * min(1, max(a, 0)), 260, OCHRE)
    if a > 0.6:
        text(d, (W / 2, 470), "「あんこ」とコメントで", 66, WHITE)
        text(d, (W / 2, 570), "URLをお送りします", 66, WHITE)
    a2 = ease_out((t - 0.6) / 0.4)
    if a2 > 0:
        text(d, (W / 2, 780), "プロフィールのリンク", 64, ANKO, alpha=a2, base=base)
        text(d, (W / 2, 870), "からも買えます", 64, ANKO, alpha=a2, base=base)
    a3 = ease_back((t - 1.2) / 0.45)
    if a3 > 0:
        pulse = 1 + 0.03 * math.sin(t * 6)
        pill(base, W / 2, 1110, 940 * min(1, max(a3, 0)) * pulse, 240, ANKO)
        if a3 > 0.6:
            text(d, (W / 2, 1065), "作っているお友だちにも", 62, WHITE)
            text(d, (W / 2, 1160), "教えてあげてね", 62, WHITE)


SCENES = [
    (3.2, scene_hook),
    (3.4, scene_product),
    (3.4, scene_merits),
    (3.4, scene_sizes),
    (3.8, scene_cta),
]

if __name__ == "__main__":
    render(SCENES, OUT, bg_fn=background_anko, fade_color=BG_ANKO)
