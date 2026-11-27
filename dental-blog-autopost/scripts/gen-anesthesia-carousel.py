# -*- coding: utf-8 -*-
"""
"치과 마취, 왜 어떤 날은 잘 안 들까요?" 카드뉴스 (9장), 팔레트 wine
(gen-ppi-implant-carousel.py 레이아웃 재사용. 경쟁 병원 게시물은 주제 참고만: 성분명 사용, 수치 미사용, 구성 변경)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350

PALETTES = {
    "navy": {
        "BG": (10, 20, 40),          # #0A1428
        "CARD": (19, 36, 68),        # #132444
        "INK": (240, 244, 250),      # #F0F4FA
        "INK_SOFT": (163, 179, 209), # #A3B3D1
        "ACCENT": (122, 168, 255),   # #7AA8FF
    },
    "green": {
        "BG": (10, 31, 22),          # #0A1F16
        "CARD": (17, 45, 32),        # #112D20
        "INK": (240, 250, 244),      # #F0FAF4
        "INK_SOFT": (163, 201, 179), # #A3C9B3
        "ACCENT": (110, 217, 160),   # #6ED9A0
    },
    "wine": {
        "BG": (32, 12, 20),          # #200C14
        "CARD": (56, 22, 34),        # #381622
        "INK": (250, 241, 244),      # #FAF1F4
        "INK_SOFT": (206, 163, 179), # #CEA3B3
        "ACCENT": (232, 130, 160),   # #E882A0
    },
    "ochre": {
        "BG": (78, 48, 20),          # #4E3014 (톤업: 기존 #241608보다 밝게)
        "CARD": (124, 82, 40),       # #7C5228
        "INK": (255, 248, 238),      # #FFF8EE
        "INK_SOFT": (232, 201, 163), # #E8C9A3
        "ACCENT": (235, 178, 100),   # #EBB264
    },
}

PALETTE_NAME = "wine"
P = PALETTES[PALETTE_NAME]
BG = P["BG"]
CARD = P["CARD"]
INK = P["INK"]
INK_SOFT = P["INK_SOFT"]
ACCENT = P["ACCENT"]

FONT_PATH = "C:/Windows/Fonts/NotoSansKR-VF.ttf"

OUT_DIR = r"D:/OneDrive/Claude_Dental Clinic/assets/instagram_carousels/anesthesia_guide"
os.makedirs(OUT_DIR, exist_ok=True)


def font(size, weight="Regular"):
    f = ImageFont.truetype(FONT_PATH, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def text_w(d, text, f):
    bbox = d.textbbox((0, 0), text, font=f)
    return bbox[2] - bbox[0]


def wrap_text(d, text, f, max_width):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(d, trial, f) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_eyebrow(d, text, y=340, size=40):
    f = font(size, "Bold")
    tw = text_w(d, text, f)
    icon_w, gap = 14, 24
    total = icon_w + gap + tw
    x = (W - total) // 2
    d.rectangle([x, y, x + icon_w, y + size + 6], fill=ACCENT)
    d.text((x + icon_w + gap, y - 2), text, font=f, fill=ACCENT)


def draw_footer(d, page, total, show_name=True):
    if show_name:
        d.text((72, 1268), "원주 건강한치과 · 표경열 원장", font=font(28, "Regular"), fill=INK_SOFT)
    label = f"{page} / {total}"
    bbox = d.textbbox((0, 0), label, font=font(30, "Regular"))
    w = bbox[2] - bbox[0]
    d.text((1008 - w, 1264), label, font=font(30, "Regular"), fill=INK_SOFT)


def new_canvas():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def draw_title(d, lines, y, size, weight="Black", color=INK, line_gap=None):
    if line_gap is None:
        line_gap = int(size * 1.28)
    f = font(size, weight)
    for i, line in enumerate(lines):
        lw = text_w(d, line, f)
        x = (W - lw) // 2
        d.text((x, y + i * line_gap), line, font=f, fill=color)
    return y + len(lines) * line_gap


def draw_underline(d, y, w=150):
    x = (W - w) // 2
    d.rectangle([x, y, x + w, y + 10], fill=ACCENT)


ART_DIR = os.path.join(OUT_DIR, "art")


def paste_art(img, name, size, y, crop=None):
    """일러스트를 둥근 사각형으로 가운데 배치 (crop=(l,t,r,b) 비율)"""
    a = Image.open(os.path.join(ART_DIR, name)).convert("RGB")
    if crop:
        aw, ah = a.size
        a = a.crop((int(crop[0] * aw), int(crop[1] * ah), int(crop[2] * aw), int(crop[3] * ah)))
    a = a.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=40, fill=255)
    x = (W - size) // 2
    ImageDraw.Draw(img).rounded_rectangle([x - 6, y - 6, x + size + 6, y + size + 6], radius=46, fill=CARD)
    img.paste(a, (x, y), mask)


def slide_title(page, total, eyebrow, title_lines, sub=None, art=None):
    img, d = new_canvas()
    if art:
        paste_art(img, art, 500, 90)
        draw_eyebrow(d, eyebrow, y=680)
        bottom = draw_title(d, title_lines, y=770, size=76)
    else:
        draw_eyebrow(d, eyebrow, y=420)
        bottom = draw_title(d, title_lines, y=520, size=84)
    draw_underline(d, bottom + 24)
    if sub:
        sy = bottom + 66
        for line in sub:
            d.text((72, sy), line, font=font(34, "Regular"), fill=INK_SOFT)
            sy += 48
    draw_footer(d, page, total)
    return img


def slide_bullets(page, total, eyebrow, title_lines, bullets, note=None, art=None, crop=None, art_bottom=None):
    img, d = new_canvas()
    if art:
        paste_art(img, art, 250, 50, crop)
        draw_eyebrow(d, eyebrow, y=330, size=36)
        bottom = draw_title(d, title_lines, y=396, size=66)
    else:
        draw_eyebrow(d, eyebrow, y=340)
        bottom = draw_title(d, title_lines, y=420, size=74)
    draw_underline(d, bottom + 20)

    y = bottom + 66
    f = font(42, "Medium")
    max_w = W - 124 - 72
    for b in bullets:
        d.ellipse([72, y + 6, 100, y + 34], fill=ACCENT)
        lines = b if isinstance(b, list) else wrap_text(d, b, f, max_w)
        for li, line in enumerate(lines):
            d.text((124, y + li * 56), line, font=f, fill=INK)
        y += len(lines) * 56 + 30

    if art_bottom:
        paste_art(img, art_bottom, 250, min(y + 20, 1130 - 250))

    if note:
        ny = 1150
        for line in note:
            d.text((72, ny), line, font=font(30, "Regular"), fill=INK_SOFT)
            ny += 42

    draw_footer(d, page, total)
    return img


def slide_checklist_card(page, total, eyebrow, title_lines, card_title, card_sub=None, art=None):
    img, d = new_canvas()
    draw_eyebrow(d, eyebrow, y=300)
    bottom = draw_title(d, title_lines, y=380, size=66)
    draw_underline(d, bottom + 20)

    card_y = bottom + 80
    card_h = 340 if card_sub else 250
    d.rounded_rectangle([72, card_y, 1008, card_y + card_h], radius=32, fill=CARD)

    if art:
        paste_art(img, art, 230, 1000)

    cx, cy, r = 142, card_y + 84, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT)
    d.line([cx - 15, cy, cx - 4, cy + 14], fill=BG, width=8)
    d.line([cx - 4, cy + 14, cx + 17, cy - 14], fill=BG, width=8)

    tx = 200
    d.text((tx, card_y + 46), card_title, font=font(50, "Bold"), fill=INK)
    if card_sub:
        sy = card_y + 124
        for line in card_sub:
            d.text((tx, sy), line, font=font(36, "Regular"), fill=INK_SOFT)
            sy += 50

    draw_footer(d, page, total)
    return img


def slide_closing(page, total):
    img, d = new_canvas()
    draw_eyebrow(d, "마지막으로", y=380)
    bottom = draw_title(d, ["궁금한 점은", "언제든 문의해주세요"], y=460, size=74)
    draw_underline(d, bottom + 24)

    note_lines = [
        "이 콘텐츠는 일반적인 정보 제공을 목적으로 하며,",
        "개인의 구강 상태에 따라",
        "진료 계획과 관리 방법은 달라질 수 있습니다.",
    ]
    ny = bottom + 70
    for line in note_lines:
        d.text((72, ny), line, font=font(36, "Regular"), fill=INK_SOFT)
        ny += 50

    d.text((72, 1096), "원주 건강한치과", font=font(42, "Bold"), fill=ACCENT)
    d.text((72, 1152), "강원특별자치도 원주시 건강로 21, 2층 (반곡동)", font=font(30, "Regular"), fill=INK_SOFT)
    d.text((72, 1196), "TEL. 033-734-2275", font=font(30, "Regular"), fill=INK_SOFT)

    draw_footer(d, page, total, show_name=False)
    return img



TOTAL = 9
slides = []

slides.append(slide_title(
    1, TOTAL, "치과 마취 이야기",
    ["치과 마취,", "왜 어떤 날은", "잘 안 들까요?"],
    art="a1.png",
))

slides.append(slide_bullets(
    2, TOTAL, "먼저 알아볼까요",
    ["마취는 통증 신호를", "잠시 막아 주는 거예요"],
    [
        "치과 마취는 마취약이 신경 주변에 작용해 통증 신호 전달을 일시적으로 줄이는 방법입니다",
        "마취가 퍼지는 범위와 들어가는 정도는 치아 위치와 잇몸·뼈 상태에 따라 달라질 수 있어요",
        "같은 사람도 치아마다, 날마다 느낌이 다를 수 있습니다",
    ],
    art="a2.png",
))

slides.append(slide_bullets(
    3, TOTAL, "잘 안 들 때는",
    ["염증이 있는 치아는", "마취가 덜 들 수 있어요"],
    [
        "치아 주변에 염증이 심한 경우 마취가 충분히 듣지 않는 경우가 있다고 보고되어 있습니다",
        "염증의 정도, 신경이 지나가는 길, 마취약의 종류와 양, 조직 상태 등이 함께 영향을 주는 것으로 설명됩니다",
        "마취가 잘못됐다기보다 치아 상태의 영향일 수 있어요",
    ],
    art="a1.png",
))

slides.append(slide_bullets(
    4, TOTAL, "확인하는 방법",
    ["입술이 얼얼해도", "치아는 다를 수 있어요"],
    [
        "입술이나 볼의 감각이 둔해진 것과 치아 속 신경이 충분히 마취된 것은 같지 않을 수 있어요",
        "그래서 마취 후 잠시 기다리며 치아 반응을 확인하고 진료를 시작합니다",
        "치료 중에 느낌이 남아 있으면 바로 말씀해 주세요",
    ],
    art="a2.png",
))

slides.append(slide_bullets(
    5, TOTAL, "추가 마취는",
    ["필요하면 추가할 수", "있어요"],
    [
        "마취가 부족하다고 판단되면 부위나 방법을 바꿔 추가 마취를 할 수 있습니다",
        "어떤 방법을 쓸지는 치아와 염증 상태에 따라 의료진이 선택합니다",
        "추가 마취는 흔히 있는 정상적인 진행 과정이에요",
    ],
    art="a3.png",
))

slides.append(slide_bullets(
    6, TOTAL, "이렇게 해 주세요",
    ["아프면 참지 말고", "손을 들어 알려 주세요"],
    [
        "치료 중 느낌이 있으면 손을 들거나 말씀해 주시면 바로 멈추고 확인합니다",
        "참고 버티면 긴장이 커져 오히려 더 힘들게 느껴질 수 있어요",
        "치료가 무섭거나 불안하다면 미리 말씀해 주세요",
    ],
    art="a3.png",
))

slides.append(slide_bullets(
    7, TOTAL, "미리 알려 주세요",
    ["진료 전에", "이런 것을 알려 주세요"],
    [
        "이전 치과 마취에서 잘 안 들었거나 불편했던 경험",
        "복용 중인 약, 알레르기, 앓고 있는 질환",
        "임신이나 수유 여부",
        "진통제 복용 여부는 임의로 정하지 말고 진료 전에 문의해 주세요",
    ],
    art="a2.png",
))

slides.append(slide_bullets(
    8, TOTAL, "기억해주세요",
    ["아픈 치아는", "미루지 않는 게 좋아요"],
    [
        "통증이 있는데 그냥 두면 염증이 더 진행될 수 있어요",
        "치료 중 불편함과 마취의 어려움도 치아 상태에 따라 달라질 수 있습니다",
        "치아 상태에 따른 마취 방법은 진찰 후 개별적으로 안내드립니다",
    ],
    note=["참고: 치과 국소마취 실패 요인에 관한 리뷰 논문 (비가역적 치수염 등)"],
    art="a1.png",
))

slides.append(slide_closing(9, TOTAL))

for i, img in enumerate(slides, start=1):
    path = os.path.join(OUT_DIR, f"{i:02d}.png")
    img.save(path)
    print("saved", path)
