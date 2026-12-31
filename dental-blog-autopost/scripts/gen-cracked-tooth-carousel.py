# -*- coding: utf-8 -*-
"""
"씹을 때 찌릿, 금 간 치아일까요?" 치아 균열(균열치 증후군) 카드뉴스 (8장), 팔레트 wine
그리기 함수와 팔레트는 gen-floss-carousel.py 것을 그대로 가져다 쓴다.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "gen-floss-carousel.py"), encoding="utf-8").read()
src = src.split("TOTAL = 8")[0]
src = src.replace('PALETTE_NAME = "green"', 'PALETTE_NAME = "wine"').replace("floss_interdental_checklist", "cracked_tooth_guide")
exec(src)

TOTAL = 8


def closing(page, total):
    img, d = new_canvas()
    draw_eyebrow(d, "마지막으로", y=380)
    bottom = draw_title(d, ["씹을 때 불편하다면", "상담해 보세요"], y=460, size=74)
    draw_underline(d, bottom + 24)
    ny = bottom + 70
    for line in [
        "일찍 확인하면 치아를 지키는 데",
        "도움이 될 수 있어요.",
        "이 콘텐츠는 일반적인 건강정보이며,",
        "진단과 치료 방법은 개인마다 다를 수 있습니다.",
    ]:
        d.text((72, ny), line, font=font(36, "Regular"), fill=INK_SOFT)
        ny += 50
    d.text((72, 1096), "원주 건강한치과", font=font(42, "Bold"), fill=ACCENT)
    d.text((72, 1152), "강원특별자치도 원주시 건강로 21, 2층 (반곡동)", font=font(30, "Regular"), fill=INK_SOFT)
    d.text((72, 1196), "TEL. 033-734-2275", font=font(30, "Regular"), fill=INK_SOFT)
    draw_footer(d, page, total, show_name=False)
    return img


slides = [
    slide_title(1, TOTAL, "치아 균열",
                ["씹을 때 찌릿,", "치아에 금이", "갔을 수 있어요"]),
    slide_bullets(2, TOTAL, "균열치란", ["치아에 금이", "생긴 상태"], [
        "눈에 잘 보이지 않는 미세한 금이 생길 수 있습니다",
        "금의 깊이와 방향에 따라 증상이 다릅니다",
        "증상이 나타나는 경우를 균열치 증후군이라고 합니다",
    ]),
    slide_checklist_card(3, TOTAL, "①  확인해주세요", ["특정 부위로 씹을 때", "찌릿한가요?"],
                         "씹을 때의 통증",
                         ["씹었다가 힘을 뗄 때", "찌릿한 경우도 있어요"]),
    slide_checklist_card(4, TOTAL, "②  확인해주세요", ["찬 것에 유독", "시린 치아가 있나요?"],
                         "온도 자극 과민",
                         ["금을 따라 자극이 전해지면", "시릴 수 있어요"]),
    slide_bullets(5, TOTAL, "이런 경우라면", ["치아에 힘이", "많이 실려요"], [
        "얼음, 단단한 견과류, 게 껍데기를 자주 씹는 습관",
        "이갈이나 이를 악무는 습관",
        "충전물이 커서 남은 치질이 얇은 치아",
    ]),
    slide_bullets(6, TOTAL, "치과에서는", ["어떻게 확인할까요"], [
        "교합 검사: 도구를 물어 아픈 부위를 찾습니다",
        "투조 검사와 염색 검사로 금을 살핍니다",
        "치주탐침 검사로 뿌리 쪽 진행 여부를 살핍니다",
        "금은 방사선(X-ray)에 잘 보이지 않을 수 있습니다",
    ]),
    slide_bullets(7, TOTAL, "치료 방향", ["금의 깊이에 따라", "달라져요"], [
        "얕은 금은 경과를 관찰하기도 합니다",
        "치아를 감싸는 크라운 치료를 고려할 수 있습니다",
        "치수(신경)까지 번지면 신경 치료가 필요할 수 있습니다",
        "뿌리까지 갈라진 경우에는 발치를 고려하기도 합니다",
    ]),
    closing(8, TOTAL),
]

for i, img in enumerate(slides, start=1):
    path = os.path.join(OUT_DIR, f"{i:02d}.png")
    img.save(path)
    print("saved", path)
