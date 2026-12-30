# -*- coding: utf-8 -*-
"""
"충치, 어디까지 진행됐을까요?" 충치(치아우식) 진행 단계 카드뉴스 (8장), 팔레트 navy
그리기 함수와 팔레트는 gen-floss-carousel.py 것을 그대로 가져다 쓴다.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "gen-floss-carousel.py"), encoding="utf-8").read()
src = src.split("TOTAL = 8")[0]
src = src.replace('PALETTE_NAME = "green"', 'PALETTE_NAME = "navy"').replace("floss_interdental_checklist", "cavity_stages_guide")
exec(src)

TOTAL = 8
slides = [
    slide_title(1, TOTAL, "충치 진행 단계",
                ["아프지 않아도", "충치가", "있을 수 있어요"]),
    slide_bullets(2, TOTAL, "충치란", ["치아 표면이", "서서히 녹는 질환"], [
        "입속 세균이 당을 분해하며 만든 산이 치아 표면을 녹입니다",
        "초기에는 증상이 거의 없는 경우가 많습니다",
        "진행 정도에 따라 치료 방법이 달라질 수 있습니다",
    ]),
    slide_checklist_card(3, TOTAL, "①  초기", ["법랑질에 머무는", "단계"],
                         "겉만 변한 상태",
                         ["흰 반점이나 옅은 갈색 변화가 보일 수 있어요", "상태에 따라 경과 관찰·불소 도포 등을 고려합니다"]),
    slide_checklist_card(4, TOTAL, "②  중기", ["상아질까지", "진행된 단계"],
                         "찬 것·단 것에 시림",
                         ["구멍이 생기고 시림이 나타날 수 있어요", "충전 치료를 고려할 수 있습니다"]),
    slide_checklist_card(5, TOTAL, "③  진행", ["치수(신경)까지", "번진 단계"],
                         "자발통·야간 통증",
                         ["가만히 있어도 욱신거릴 수 있어요", "신경 치료가 필요할 수 있습니다"]),
    slide_checklist_card(6, TOTAL, "④  심화", ["치아 뿌리", "주위로 번진 단계"],
                         "잇몸 부기·고름",
                         ["뿌리 끝 염증으로 이어질 수 있어요", "치아를 보존할 수 있는지 평가가 필요합니다"]),
    slide_bullets(7, TOTAL, "치과에서는", ["어떻게 확인할까요"], [
        "육안 검사와 탐침 검사로 표면 상태를 살핍니다",
        "치아 사이처럼 눈에 안 보이는 부위는 방사선(X-ray) 검사로 확인합니다",
        "초기에 발견할수록 치아를 덜 삭는 방법을 고려할 수 있습니다",
        "증상이 없어도 정기 검진으로 확인해 보세요",
    ]),
    slide_closing(8, TOTAL),
]

for i, img in enumerate(slides, start=1):
    path = os.path.join(OUT_DIR, f"{i:02d}.png")
    img.save(path)
    print("saved", path)
