"""12月 道具入荷のお知らせリール 1080x1920 / 約20秒（価格なし）。

使い方: python3 reel/make_december_tools_reel.py → reel/tokki_december_tools_reel.mp4
道具なのでピンク背景（「ピンク＝道具、ベージュ＝あんこ」で統一）。
"""
import math

from PIL import Image, ImageDraw, ImageFilter

from make_practice_reel import background_anko
from make_reel import (ANKO, ASSETS, PINK, ROOT, W, WHITE, background, brand, card,
                       ease_back, ease_out, font, paste, pill, render, text)

OUT = ROOT / "reel" / "tokki_december_tools_reel.mp4"
LABEL = "道具 入荷しました"
SILVER = (150, 150, 158)


def number_card(num, size=(420, 420), radius=40):
    """写真がない口金用：銀色の丸に番号を入れたカード（card() と同じ見た目の枠）。"""
    cw, ch = size
    pad = 60
    out = Image.new("RGBA", (cw + pad * 2, ch + pad * 2), (0, 0, 0, 0))
    shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (pad, pad + 16, pad + cw, pad + ch + 16), radius=radius, fill=(120, 60, 60, 70))
    out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((pad, pad, pad + cw, pad + ch), radius=radius, fill=WHITE + (255,))
    r = min(cw, ch) * 0.34
    cx, cy = pad + cw / 2, pad + ch / 2 - 20
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 214, 220, 255), outline=SILVER + (255,), width=6)
    d.text((cx, cy), num, font=font(int(r * 0.8), 800), fill=(60, 60, 66), anchor="mm")
    d.text((cx, pad + ch - 40), f"TIP {num}", font=font(34, 800), fill=(60, 60, 66), anchor="mm")
    return out


C101_102 = card(ASSETS / "wilton101_102.png", (640, 530), fit=True)
C103 = card(ASSETS / "wilton103.png", (900, 600))
C104 = card(ASSETS / "wilton104.png", (900, 600))
C123 = card(ASSETS / "wilton123.png", (900, 600), fit=True)
C124 = number_card("124")
C_COUPLER = card(ASSETS / "coupler.png", (620, 560), fit=True)
C_STAND_ROSES = card(ASSETS / "nail_stand_roses.png", (640, 640))
C_NAIL = card(ASSETS / "flower_nail.png", (300, 300), radius=30, fit=True)
C_CUBE = card(ASSETS / "nail_stand.png", (300, 300), radius=30, fit=True)
C_PAPER = card(ASSETS / "cutting_paper_5_8cm.png", (880, 490), fit=True)
C_SCRAPER = card(ASSETS / "scraper.png", (380, 380), radius=36, fit=True)
C_LIFTER = card(ASSETS / "flower_lifter.png", (380, 380), radius=36, fit=True)


def scene_hook(base, d, t):
    a1 = ease_out(t / 0.4)
    text(d, (W / 2, 680 - 40 * (1 - a1)), "品薄だった道具", 92, ANKO, alpha=a1, base=base)
    text(d, (W / 2, 810 - 40 * (1 - a1)), "入荷しました！", 92, ANKO, alpha=a1, base=base)
    a2 = ease_back((t - 0.7) / 0.45)
    if a2 > 0:
        pill(base, W / 2, 1050, 820 * min(1, a2), 180, PINK)
        if a2 > 0.6:
            text(d, (W / 2, 1050), "口金は6サイズに", 76, WHITE)
    a3 = ease_out((t - 1.3) / 0.4)
    if a3 > 0:
        text(d, (W / 2, 1230), "#101〜#104・#123・#124", 52, ANKO, alpha=a3, base=base)


def item_scene(tag, name, cards, line1, line2, cards_y=880):
    """cards: [(画像, 横位置, 縦位置のずれ, 倍率)]"""
    def scene(base, d, t):
        brand(base, d, LABEL)
        a = ease_out(t / 0.35)
        pill(base, W / 2, 330, 70 + 44 * len(tag), 80, PINK, alpha=a)
        text(d, (W / 2, 330), tag, 42, WHITE, alpha=a, base=base)
        text(d, (W / 2 + 50 * (1 - a), 460), name, 80, ANKO, alpha=a, base=base)
        for i, (img, x, dy, sc) in enumerate(cards):
            s = ease_back((t - 0.1 - i * 0.15) / 0.5)
            if s > 0:
                paste(base, img, x, cards_y + dy, scale=sc * (0.7 + 0.3 * s), alpha=min(1, s))
        a2 = ease_out((t - 0.5) / 0.35)
        if a2 > 0:
            text(d, (W / 2, 1350 + 30 * (1 - a2)), line1, 56, PINK, alpha=a2, base=base)
            text(d, (W / 2, 1445 + 30 * (1 - a2)), line2, 46, ANKO, bold=False, alpha=a2, base=base)
    return scene


C_ANKO = card(ASSETS / "chunseol_1kg.png", (560, 560), radius=40, fit=True)
OCHRE = (196, 122, 32)


def scene_anko(base, d, t):
    brand(base, d, "あんこも販売中")
    a = ease_back(t / 0.45)
    pill(base, W / 2, 400, 880 * min(1, max(a, 0)), 170, OCHRE)
    if a > 0.6:
        text(d, (W / 2, 400), "あんこも絶賛販売中！", 72, WHITE)
    s2 = ease_back((t - 0.2) / 0.5)
    if s2 > 0:
        paste(base, C_ANKO, W / 2, 820, scale=0.7 + 0.3 * s2, alpha=min(1, s2))
    a2 = ease_out((t - 0.6) / 0.35)
    if a2 > 0:
        text(d, (W / 2, 1200), "チュンソル 白あん", 64, ANKO, alpha=a2, base=base)
        text(d, (W / 2, 1300), "開封前は常温保管OK", 50, OCHRE, alpha=a2, base=base)
        text(d, (W / 2, 1400), "道具と一緒なら送料1回分", 46, ANKO, bold=False, alpha=a2, base=base)


def scene_cta(base, d, t):
    a = ease_back(t / 0.45)
    pill(base, W / 2, 520, 840 * min(1, max(a, 0)), 170, ANKO)
    if a > 0.6:
        text(d, (W / 2, 520), "数量限定", 80, WHITE)
    a1 = ease_out((t - 0.4) / 0.4)
    if a1 > 0:
        text(d, (W / 2, 690), "道具だけのご注文は", 56, ANKO, alpha=a1, base=base)
        text(d, (W / 2, 780), "送料お安くしています", 64, PINK, alpha=a1, base=base)
    a2 = ease_out((t - 0.8) / 0.4)
    if a2 > 0:
        text(d, (W / 2, 920), "TOKKIのBASEショップで販売中", 50, ANKO, alpha=a2, base=base)
    a3 = ease_back((t - 1.2) / 0.45)
    if a3 > 0:
        pulse = 1 + 0.03 * math.sin(t * 6)
        pill(base, W / 2, 1120, 900 * min(1, max(a3, 0)) * pulse, 200, PINK)
        if a3 > 0.6:
            text(d, (W / 2, 1090), "プロフィールのリンク", 58, WHITE)
            text(d, (W / 2, 1160), "からどうぞ", 58, WHITE)
    a4 = ease_out((t - 1.8) / 0.4)
    if a4 > 0:
        text(d, (W / 2, 1340), "「道具」とコメントでURLもお送りします", 42, ANKO, bold=False,
             alpha=a4, base=base)


SCENES = [
    (2.4, scene_hook),
    (2.2, item_scene("小花に", "Wilton #101・#102", [(C101_102, W / 2, 0, 1.0)],
                     "いちばん小さい花びら口金", "小花・つぼみ・飾りの花に")),
    (2.2, item_scene("定番", "Wilton #103・#104", [(C103, W / 2, -150, 0.52), (C104, W / 2, 230, 0.52)],
                     "いちばん使う花びら口金", "バラ・カーネーションに")),
    (2.2, item_scene("大輪に", "Wilton #123・#124", [(C123, W / 2, -170, 0.6), (C124, W / 2, 230, 0.62)],
                     "大きな花びら口金", "大輪のバラ・ピオニーに")),
    (2.2, item_scene("口金交換", "カップラー（小）", [(C_COUPLER, W / 2, 0, 0.95)],
                     "袋はそのまま、口金だけ交換", "5個セットで色ごとに使える")),
    (2.6, item_scene("あると便利", "フラワーネイル台", [(C_STAND_ROSES, W / 2 - 110, -20, 0.88),
                                              (C_NAIL, 830, -200, 0.62), (C_CUBE, 830, 190, 0.62)],
                     "絞った花をネイルごと立てておける", "続けてたくさん絞れる")),
    (2.2, item_scene("5cm・8cm", "カッティングペーパー", [(C_PAPER, W / 2, 0, 0.98)],
                     "ネイルに敷いて、花をそのまま移せる", "小さい花は5cm、大きい花は8cm")),
    (2.2, item_scene("下準備・仕上げ", "スクレーパー・リフター",
                     [(C_SCRAPER, 300, 0, 0.92), (C_LIFTER, 780, 0, 0.92)],
                     "あんこを練る／花を崩さず移す", "あると作業がぐっとラクに")),
    (2.4, scene_anko),
    (3.6, scene_cta),
]

# あんこの場面だけベージュ背景
_ANKO_START = sum(dur for dur, _ in SCENES[:-2])
_ANKO_END = _ANKO_START + SCENES[-2][0]


def bg(g):
    return background_anko(g) if _ANKO_START <= g < _ANKO_END else background(g)

if __name__ == "__main__":
    render(SCENES, OUT, bg_fn=bg)
