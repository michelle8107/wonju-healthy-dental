# 건치의 하루 16탄 - 입가 고민(스마일라인). 14탄 컷 재사용(0크레딧). s1 거울 클립 -> 정지컷 -> s3 설명 클립 -> 정지컷 -> 로고
# 대사는 Codex 의료광고 검토 반영: 안전성 단정 금지, 시림/잇몸 자극 명시, 검진 먼저.
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

W = os.path.dirname(os.path.abspath(__file__))
A = r"D:/OneDrive/Claude_Dental Clinic/assets/geonchi_shorts"
FONT = A + "/fonts/Jua-Regular.ttf"
OUT = W + "/ep16_v6.mp4"
SR = 24000
DISCLOSURE = "AI 캐릭터를 활용한 가상 상황, 일반적인 건강정보"

def run(args, timeout=300):
    p = subprocess.Popen(args)
    try:
        rc = p.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)])
        raise
    if rc:
        raise SystemExit(f"failed ({rc}): {args[:6]}")

def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", f], timeout=60).decode().strip())

# 구간: s1 클립 5.0 / s1 끝 정지컷 7.0 / s3 클립 5.0 / s3 끝 정지컷 7.5 / 로고 3.6
S1, ST1, S3, ST3, LOGO = 5.0, 6.0, 5.0, 7.5, 3.6
T_ST1 = S1; T_S3 = S1 + ST1; T_ST3 = T_S3 + S3; T_LOGO = T_ST3 + ST3
TOTAL = round(T_LOGO + LOGO, 3)

# (파일, trim a, trim b, tempo, 배치 시각)
NARR = [("n1b.wav", 0.15, 4.10, 1.1, 0.2),
        ("n2.wav", 0.45, 7.61, 1.1, 4.2),
        ("n3.wav", 0.25, 12.25, 1.1, 11.5)]
CAPS = [("요즘 입가 주위 주름 때문에\n고민이 많아요", 0.3, 3.9),
        ("입가 주름은 피부만의\n문제가 아니래요", 4.3, 7.5),
        ("근육, 치아가 받쳐 주는 구조와도\n관련이 있대요", 7.8, 10.7),
        ("그래서 치과에서는 구강 안쪽 상태까지\n함께 살펴보고 관리 방법을 안내해요", 11.6, 18.6),
        ("나에게 맞는 방법은\n상담으로 확인해 보세요", 18.9, 22.5)]
END_CAP = ("일반적인 건강정보이며\n개인차가 있습니다", T_LOGO + 0.2, TOTAL - 0.2)
TITLE = ("마리오네트", 0.0, 1.0)
CHIME_AT = T_LOGO + 0.2

def assert_glyphs():
    from fontTools.ttLib import TTFont
    cmap = set()
    for tbl in TTFont(FONT)["cmap"].tables:
        cmap |= set(tbl.cmap.keys())
    text = TITLE[0] + DISCLOSURE + END_CAP[0] + "".join(c[0] for c in CAPS)
    missing = sorted({ch for ch in text if ch != "\n" and ord(ch) not in cmap})
    if missing:
        raise SystemExit("Jua 폰트에 없는 글자: " + " ".join(f"{c!r}(U+{ord(c):04X})" for c in missing))
assert_glyphs()

enc = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18"]
vf = "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=24,setsar=1"

def bez(p0, c, p1, n=30):
    return [((1-t)**2*p0[0]+2*(1-t)*t*c[0]+t*t*p1[0], (1-t)**2*p0[1]+2*(1-t)*t*c[1]+t*t*p1[1])
            for t in [i/n for i in range(n+1)]]

def annotate(png, spec):
    # 정지컷 위에 주름 위치를 선으로 표시(+지시선+라벨). zoompan 전에 그려서 줌과 함께 움직인다.
    im = Image.open(png).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f = ImageFont.truetype(FONT, 36)
    for color, p0, c, p1 in spec["lines"]:
        pts = bez(p0, c, p1)
        d.line(pts, fill=(255, 255, 255, 150), width=14, joint="curve")
        d.line(pts, fill=color + (235,), width=8, joint="curve")
        for p in (pts[0], pts[-1]):
            d.ellipse([p[0]-4, p[1]-4, p[0]+4, p[1]+4], fill=color + (235,))
    for (label, color, tgt, pill) in spec["items"]:
        x0, y0 = pill
        bb = d.textbbox((0, 0), label, font=f)
        w, h = bb[2] - bb[0] + 44, 62
        edge = (x0 + w, y0 + h // 2) if tgt[0] > x0 + w else (x0, y0 + h // 2)
        d.line([edge, tgt], fill=color + (255,), width=4)
        d.ellipse([tgt[0] - 8, tgt[1] - 8, tgt[0] + 8, tgt[1] + 8], fill=(255, 255, 255, 255), outline=color + (255,), width=4)
        d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=31, fill=(255, 255, 255, 235), outline=color + (255,), width=4)
        d.text((x0 + 22 - bb[0], y0 + (h - (bb[3] - bb[1])) / 2 - bb[1]), label, font=f, fill=(40, 40, 40, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(png)

RED, BLUE = (222, 50, 50), (35, 105, 215)
ANN = {
    "st1": {"lines": [(RED, (332, 694), (300, 730), (284, 786)), (RED, (492, 684), (535, 715), (548, 770)),
                      (BLUE, (362, 790), (338, 838), (350, 892)), (BLUE, (446, 788), (464, 838), (468, 892))],
            "items": [("팔자주름", RED, (298, 735), (30, 640)),
                      ("마리오네트 주름", BLUE, (342, 850), (30, 860))]},
    "st3": {"lines": [(RED, (325, 642), (296, 676), (282, 736)), (RED, (485, 632), (528, 660), (540, 712)),
                      (BLUE, (442, 716), (460, 776), (464, 850))],
            "items": [("팔자주름", RED, (302, 682), (30, 580)),
                      ("마리오네트 주름", BLUE, (460, 790), (430, 872))]},
}

def still(src_clip, ss, name, secs):
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src_clip, "-frames:v", "1", "-vf",
         "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280", "-update", "1", f"{W}/{name}.png"])
    if name in ANN:
        annotate(f"{W}/{name}.png", ANN[name])
    n = int(round(secs * 24))
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/{name}.png", "-vf",
         f"scale=2880:5120:flags=lanczos,zoompan=z='1+0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
         f":d={n}:s=720x1280:fps=24,setsar=1", "-t", str(secs)] + enc + [f"{W}/{name}.mp4"])

run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/m1.mp4", "-t", str(S1), "-vf", vf, "-an"] + enc + [f"{W}/p0.mp4"])
still(f"{W}/m1.mp4", 4.9, "st1", ST1)
run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/m1.mp4", "-t", str(S3), "-vf", vf, "-an"] + enc + [f"{W}/p2.mp4"])
still(f"{W}/m1.mp4", 3.5, "st3", ST3)
nl = int(round(LOGO * 24))
run(["ffmpeg", "-v", "error", "-y", "-i", A + "/geonchihan_chikwa_logo.png", "-vf",
     f"scale=720:1280,setsar=1,loop={nl}:1:0,fps=24,fade=t=in:st=0:d=0.3", "-t", str(LOGO)] + enc + [f"{W}/p4.mp4"])
names = ["p0", "st1", "p2", "st3", "p4"]
with open(f"{W}/concat.txt", "w", encoding="utf-8") as fh:
    for nm in names:
        fh.write(f"file '{W}/{nm}.mp4'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/concat.txt"] + enc + [f"{W}/picture.mp4"])

def caption_png(text, path):
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lines = text.split("\n")
    size = 46
    font = ImageFont.truetype(FONT, size)
    while max(d.textbbox((0, 0), ln, font=font)[2] for ln in lines) > 660 and size > 30:
        size -= 2
        font = ImageFont.truetype(FONT, size)
    box_y, box_h = (978, 130) if len(lines) == 1 else (940, 185)
    d.rectangle([0, box_y, 720, box_y + box_h], fill=(0, 0, 0, int(255 * 0.55)))
    line_h = size + 14
    y0 = box_y + (box_h - (line_h * len(lines) - 14)) / 2
    for k, ln in enumerate(lines):
        bb = d.textbbox((0, 0), ln, font=font)
        d.text(((720 - (bb[2] - bb[0])) / 2 - bb[0], y0 + k * line_h - bb[1] + (size - (bb[3] - bb[1])) / 2),
               ln, font=font, fill="white")
    im.save(path)

def title_png(text, path):
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = 150
    font = ImageFont.truetype(FONT, size)
    while d.textbbox((0, 0), text, font=font, stroke_width=6)[2] > 660:
        size -= 6
        font = ImageFont.truetype(FONT, size)
    bb = d.textbbox((0, 0), text, font=font, stroke_width=6)
    d.text(((720 - (bb[2] - bb[0])) / 2 - bb[0], 350), text, font=font, fill="white",
           stroke_width=6, stroke_fill=(0, 0, 0, 179))
    im.save(path)

def disclosure_png(path):
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT, 26)
    bb = d.textbbox((0, 0), DISCLOSURE, font=font)
    d.text(((720 - (bb[2] - bb[0])) / 2 - bb[0], 1175), DISCLOSURE, font=font, fill="white",
           stroke_width=3, stroke_fill=(0, 0, 0, 200))
    im.save(path)

def endcap_png(text, path):
    # 흰 로고 배경 위: 어두운 글자
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lines = text.split("\n")
    size = 44
    font = ImageFont.truetype(FONT, size)
    while max(d.textbbox((0, 0), ln, font=font)[2] for ln in lines) > 660 and size > 30:
        size -= 2
        font = ImageFont.truetype(FONT, size)
    d.rectangle([0, 940, 720, 1125], fill=(0, 0, 0, int(255 * 0.55)))
    line_h = size + 14
    y0 = 940 + (185 - (line_h * len(lines) - 14)) / 2
    for k, ln in enumerate(lines):
        bb = d.textbbox((0, 0), ln, font=font)
        d.text(((720 - (bb[2] - bb[0])) / 2 - bb[0], y0 + k * line_h - bb[1] + (size - (bb[3] - bb[1])) / 2),
               ln, font=font, fill="white")
    im.save(path)

overlays = []
title_png(TITLE[0], f"{W}/title.png"); overlays.append((f"{W}/title.png", TITLE[1], TITLE[2]))
# 2026-10-21 사용자 결정: 상시 AI 표기 문구는 영상에서 제외 (의료인/실제 인물 없음). 캡션에 일반 건강정보 안내만 유지
for i, (t, s, e) in enumerate(CAPS):
    caption_png(t, f"{W}/cap{i}.png"); overlays.append((f"{W}/cap{i}.png", s, e))
endcap_png(END_CAP[0], f"{W}/endcap.png"); overlays.append((f"{W}/endcap.png", END_CAP[1], END_CAP[2]))

args = ["ffmpeg", "-v", "error", "-y", "-i", f"{W}/picture.mp4"]
for pth, _, _ in overlays:
    args += ["-i", pth]
chain, prev = [], "[0:v]"
for k, (_, s, e) in enumerate(overlays, start=1):
    chain.append(f"{prev}[{k}:v]overlay=0:0:enable='between(t,{round(s,2)},{round(e,2)})'[v{k}]")
    prev = f"[v{k}]"
run(args + ["-filter_complex", ";".join(chain), "-map", prev] + enc + [f"{W}/captioned.mp4"], timeout=900)

args = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", str(TOTAL), "-i", f"anullsrc=r={SR}:cl=mono"]
ins = [f"{W}/{f}" for f, *_ in NARR] + [A + "/cute_chime.wav"]
for f in ins:
    args += ["-i", f]
fl, labs = [], ["[0:a]"]
for k, (f, a, b, tempo, at) in enumerate(NARR, start=1):
    ms = int(at * 1000)
    fl.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={tempo},aformat=sample_rates={SR}:channel_layouts=mono,"
              f"adelay={ms}|{ms}[a{k}]")
    labs.append(f"[a{k}]")
k = len(NARR) + 1
ms = int(CHIME_AT * 1000)
fl.append(f"[{k}:a]aformat=sample_rates={SR}:channel_layouts=mono,volume=0.45,adelay={ms}|{ms}[a{k}]")
labs.append(f"[a{k}]")
fl.append("".join(labs) + f"amix=inputs={len(labs)}:duration=first:normalize=0,atrim=0:{TOTAL}[aout]")
run(args + ["-filter_complex", ";".join(fl), "-map", "[aout]", "-c:a", "pcm_s16le", f"{W}/mix.wav"])
run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/captioned.mp4", "-i", f"{W}/mix.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", OUT])
print("done", OUT, dur(OUT), "total", TOTAL, "chime end", round(CHIME_AT + dur(A + "/cute_chime.wav"), 2))
