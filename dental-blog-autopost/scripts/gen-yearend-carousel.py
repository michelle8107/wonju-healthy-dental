# -*- coding: utf-8 -*-
"""
"올해 가기 전, 입속 마무리 체크리스트" 연말 카드뉴스 (8장), 팔레트 green
그리기 함수와 팔레트는 gen-floss-carousel.py 것을 그대로 가져다 쓴다.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "gen-floss-carousel.py"), encoding="utf-8").read()
src = src.split("TOTAL = 8")[0]
src = src.replace("floss_interdental_checklist", "yearend_checkup_checklist")
exec(src)

TOTAL = 8
slides = [
    slide_title(1, TOTAL, "연말 입속 체크리스트",
                ["올해 가기 전,", "입속도 마무리", "해볼까요?"]),
    slide_bullets(2, TOTAL, "기본 개념", ["연말에 챙기면 좋은 이유"], [
        "연말에는 모임과 간식, 야식으로 식습관이 흐트러지기 쉽습니다",
        "치아와 잇몸 문제는 초기에 증상이 적은 경우가 많습니다",
        "한 해를 마무리하며 입속 상태를 점검해 보는 것도 방법입니다",
    ]),
    slide_checklist_card(3, TOTAL, "①  확인해주세요", ["올해 스케일링을", "받으셨나요?"],
                         "건강보험 스케일링",
                         ["만 19세 이상은 해마다 1회 적용되는 것으로", "알려져 있어요 (대상·조건은 치과에서 확인)"]),
    slide_checklist_card(4, TOTAL, "②  확인해주세요", ["양치할 때", "잇몸에서 피가 나나요?"],
                         "잇몸 상태",
                         ["붓거나 피가 나는 일이 반복되면", "치석이나 잇몸 염증과 관련될 수 있어요"]),
    slide_checklist_card(5, TOTAL, "③  확인해주세요", ["찬 음식이나 공기에", "시린 곳이 있나요?"],
                         "시림 증상",
                         ["원인이 여러 가지라서", "확인해 보는 것이 도움이 될 수 있어요"]),
    slide_checklist_card(6, TOTAL, "④  확인해주세요", ["치아 사이에", "음식물이 자주 끼나요?"],
                         "치아 사이 관리",
                         ["치실이나 치간칫솔로 닦아 주면", "도움이 될 수 있어요"]),
    slide_bullets(7, TOTAL, "새해 계획", ["정기 검진, 이렇게 시작해요"], [
        "6개월~1년 간격의 정기 검진은 문제를 일찍 발견하는 데 도움이 될 수 있습니다",
        "간격은 구강 상태에 따라 달라질 수 있습니다",
        "치료가 필요한지는 진찰 후 치과에서 상담해 보세요",
    ]),
    slide_closing(8, TOTAL),
]

for i, img in enumerate(slides, start=1):
    path = os.path.join(OUT_DIR, f"{i:02d}.png")
    img.save(path)
    print("saved", path)
