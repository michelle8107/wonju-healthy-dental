# ep25 build.py -> ep26 build.py (새해 인사). 한글 블록만 교체한다.
import re
src = open(r"D:/OneDrive/Claude_Dental Clinic/assets/geonchi_shorts/ep25_build/build.py", encoding="utf-8").read()
src = src.replace("ep25_v1.mp4", "ep26_v1.mp4")
a = src.index("# 구간(초)")
b = src.index("def assert_glyphs")
new = '''# 구간(초): s1 클립 5 / s1 정지 4.6 / s3 클립 5 / 이후 정지컷들 / 로고 3.6
S1, ST1, S3, LOGO = 5.0, 4.6, 5.0, 3.6
STILLS = [("sta", "s3", 2.0, 4.9), ("stb", "s3", 3.0, 2.5), ("stc", "s3", 4.9, 4.5)]
T_LOGO = S1 + ST1 + S3 + sum(x[3] for x in STILLS)
TOTAL = round(T_LOGO + LOGO, 3)

NARR = [("n1.wav", 0.40, 5.05, 1.0, 0.3),
        ("n2.wav", 0.40, 4.72, 1.0, 5.2),
        ("n3.wav", 0.00, 4.55, 1.0, 9.75),
        ("n4.wav", 0.40, 5.08, 1.0, 14.55),
        ("n5.wav", 0.42, 2.80, 1.0, 19.5),
        ("n6.wav", 0.40, 4.65, 1.0, 22.1)]
def tt(k, x):
    f, a, b, tempo, at = NARR[k]
    return round(at + (x - a) / tempo, 2)
CAPS = [("새해 복 많이 받으세요!", tt(0, 0.48), tt(0, 2.40)),
        ("건치가 인사드려요", tt(0, 3.21), tt(0, 5.0)),
        ("올해도 원주 분들의\\n건강한 미소를 응원할게요", tt(1, 0.44), tt(1, 4.2)),
        ("구강 관리부터 입가 주름 관리,\\n임플란트까지", tt(2, 0.05), tt(2, 4.5)),
        ("궁금한 점은 진찰 후\\n내 상태에 맞춰 상담해 드려요", tt(3, 0.43), tt(3, 5.05)),
        ("원주에선, 건강한치과!", tt(4, 0.45), tt(4, 2.79)),
        ("올해도 건치와 함께\\n건강한 미소 지켜요", tt(5, 0.44), tt(5, 4.62))]
END_CAP = ("원주에선 건강한치과\\n구강관리, 입가 주름관리, 임플란트", T_LOGO + 0.2, TOTAL - 0.2)
TITLE = ("새해 인사", 0.0, 1.0)
CHIME_AT = T_LOGO + 0.2

'''
src = src[:a] + new + src[b:]
open(r"D:/OneDrive/Claude_Dental Clinic/assets/geonchi_shorts/ep26_build/build.py", "w", encoding="utf-8").write(src)
print("ok")
