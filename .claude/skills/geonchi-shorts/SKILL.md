---
name: geonchi-shorts
description: Produce a new episode of the "건치의 하루" (토순이) vertical short-form video series for 원주 건강한치과 — character-consistent bunny mascot, Higgsfield video generation, 토순이 voice narration, synced Jua-font captions, SFX, and logo outro. Use when the user asks for a new 건치/토순이 episode, "N탄", or a similar short-form dental clinic mascot video.
---

# 건치의 하루 (토순이) Shorts — Production Skill

Vertical (9:16) short-form video series starring a cute white bunny mascot for 원주 건강한치과.
Each episode is ~14-16s: a relatable dental-anxiety/procrastination beat, a comedic reversal, a
reassurance line, and a branded logo outro.

**Naming (corrected 2026-08-28): the character's name in any user-facing text — captions, blog
posts, Instagram captions, anything a reader sees — is 건치, never 토순이.** "토순이" was this
assistant's own placeholder nickname from early sessions, not something the user ever approved;
it survives only as internal asset filenames/voice names below (`tosuni_reference.jpg`, the
Higgsfield voice literally named "토순이-2") because renaming those isn't worth the churn — don't
let that leak into anything a reader sees.

Reusable assets live in `assets/geonchi_shorts/`:
- `tosuni_reference.jpg` — clean, caption-free reference image of the bunny character (for video-gen character consistency)
- `fonts/Jua-Regular.ttf` — the caption font (Google Fonts "Jua")
- `geonchihan_chikwa_logo.png` — clean bright frame of the 건강한치과 logo card (for the outro)
- `cute_chime.wav` — synthesized cheerful chime for when the logo appears

Past episodes: `output/shorts_yeyak_miruji_final_v3.mp4` (1탄 - 예약 미루기),
`output/geonchi2_scaling.mp4` (2탄 - 스케일링 예약 vs 실제),
`output/건치의하루 3편.mp4` (3탄 - 양치할 때 vs 안 할 때 치아 비교 — actual filename on disk,
not `geonchi3_yangchi.mp4` as previously logged here. Made 8/28, before the title-card feature
below existed, so it originally published to Instagram with no title card. 2026-08-31: caught by
the user after publish, retrofitted by overlaying a "양치" title PNG (same PIL method as below)
onto the existing final mux with `enable='between(t,0,13.3)'` — cut off just before the logo
fade-to-black at 13.5s — then re-published as a new Reel. The old untitled Reel was left live on
Instagram (deleting a published post wasn't confirmed) and the old file kept as
`건치의하루 3편_제목없음_구버전.mp4` for reference. Episodes 4탄/5탄 below already had the title
card baked in from generation, so this was a one-off backfill, not a pipeline gap.),
`output/geonchi4_saranghi.mp4` (4탄 - 사랑니 발치 공포 vs 실제, 18.9s — longer than the usual
14-16s since this one needed a 4-line narration; logo card was extended to 5.8s to hold the last
two lines + chime without cramming. 2026-08-30 fix: scene 2 originally showed a rotary
drill/handpiece, which is wrong for an extraction scene — user caught it via annotated screenshot.
Regenerated just that scene with an explicit "extraction forceps, NOT a drill/handpiece" prompt,
re-trimmed to the same 4.125s, rebuilt the concat/captions/mux with identical timings since only
the visual changed. Lesson: double-check that AI-generated medical/dental tools in a scene prompt
actually match the procedure being depicted — a generic "dental tool" prompt can render a drill by
default even in a scene explicitly about extraction). `output/geonchi5_new_semester.mp4` (5탄 -
새 학기 아이 치아검진 체크리스트, from content-calendar D19, 17.5s. Scene 2 first draft came back
as a hyper-realistic macro mouth-interior shot — cute but off-brand and mildly disturbing;
regenerated with an explicit "keep the bunny's whole cute face in frame, medium shot, not
photorealistic" prompt instead of describing the mouth interior, which fixed it. Also: this
session's `drawtext` filter segfaults unconditionally on this machine regardless of fontconfig
setup (see Captions section below) — worked around by rendering captions/title as PIL PNG overlays
instead of drawtext; that workaround is now the default approach, don't retry drawtext first).
`output/건치의 하루6편-시린이.mp4` (6탄 - 아이스크림 먹다 시린이 습격, D5, 최종 21.1s. Title
card "시린이" — 2026-09-03 사용자 피드백으로 노출 시간을 씬 전체(0-12.5s)에서 **첫 1초만**으로
수정(`enable='between(t,0,1.0)'`). Scene1 행복하게 아이스크림 한 입 → Scene2 갑자기 얼어붙은
충격 표정("찌릿!") → Scene3 진정하고 공감 멘트("시린이, 나만 그런 거 아니었어요") → 로고
아웃트로 위에 원인 안내("잇몸이 내려갔거나, 법랑질이 약해졌거나, 충치 때문일 수도 있대요") +
CTA("심할 땐 꼭 확인받아보세요") 2줄, 마지막에 친 SFX. 로고 카드를 8.6s까지 늘려 두 줄 다
얹었다 — 대사가 늘어나면 로고 카드 길이를 그만큼 늘리는 패턴은 4탄에서 확립된 것과 동일.
제작 중 캐릭터/씬 자체는 이슈 없이 한 번에 깔끔하게 나왔고, 두 차례 사용자 피드백(타이틀
노출 시간, 원인 정보 추가)으로 로고 아웃트로만 반복 수정.)
`output/건치의 하루7편-추석간식.mp4` (7탄 - 추석 간식(송편·약과) 먹고 3초 관리법, D10, 2026-09-10
제작, 20.9s. Title "추석 간식" 첫 1초만. Scene1 달밤 한옥 창가에서 송편 먹고 행복 → Scene2 씹다가
얼어붙음("앗! 이에 끈적하게 달라붙었어요!", boing SFX를 freeze 순간에) → Scene3 물 한 모금 머금고
볼 부풀려 가글 → 엄지척("3초면 끝이에요") → 로고 위 "그리고 양치는 꼭 잊지 마세요!" + "명절에 다시
볼 사람, 저장해두세요!" + 차임. **Scene2 첫 테이크는 배경이 낮 + 대나무 찜기 딤섬으로 튀어서
1·3과 연속성이 깨졌다** — "Nighttime ... full moon through lattice window ... half-moon songpyeon
... No bamboo steamer, no dumplings"로 배경을 씬마다 명시하고 금지 요소를 적어 재생성해서 해결.
명절/지역색 있는 음식은 모델이 중국풍으로 새기 쉬우니 처음부터 부정 프롬프트를 넣을 것.
빌드 스크립트 + 원본 씬/내레이션은 `assets/geonchi_shorts/ep7_build/`에 보관.
**v2 (같은 날, 사용자 피드백 "유익한 정보를 전달해줬음 좋겠어"):** "영상은 그대로, 나레이션이랑 캡션만
수정" 지시. 설명 대사가 들어갈 자리가 없어서 **앞 씬 마지막 프레임을 슬로우 줌 정지컷(zoompan,
4배 업스케일 후 z 1→1.08)으로 늘려** 시간을 확보했다 — 새 씬을 만들지 않고 길이를 늘리는 표준 방법으로
쓸 것. 구성: 끈적 → (걱정 정지컷) "끈적한 간식은 이에 오래 붙어 있어서, 충치균이 좋아하는 당분도 오래
남아요" → 가글 팁 → (엄지척 정지컷) "자기 전엔 꼭 양치하고 자세요!" → 로고 위 "자꾸 같은 자리에
끼나요? 충치나 때운 곳의 틈, 벗겨진 실란트(치아 홈 코팅) 때문일 수도 있어요" → "추석 지나면 치과
검진도 한 번 받아보세요!" + 차임. 33.3s. "저장" CTA 대사는 뺐다(인스타 캡션으로 옮길 것).
사용자가 말한 "법랑질"은 음식 끼임의 원인으로는 부정확해서(시린이 쪽 원인, 6탄에서 이미 다룸) 빼고,
"코팅"은 실란트로 정확히 살렸다. 2줄 자막(`\n`) 지원 포함 `build2.py`로 재빌드 가능. v1은
`output/건치의 하루7편-추석간식_v1.mp4`로 보관. (사용자 지시 전에 새 씬 3개 — 거울/선생님/잠옷 양치 —
를 이미 생성 제출해 크레딧 ~100 소모됐지만 미사용.))
`output/건치의 하루8편-연휴치통.mp4` (8탄 - 추석 연휴에 갑자기 이가 아플 때, custom(사용자가 "추석이랑
관련된 것" → 4개 후보 중 선택), 2026-09-13 제작, 41.4s. Title "연휴 치통" 첫 1초. Scene1 달밤 한옥
기지개 → Scene2 얼어붙었다 볼 잡고 울먹(찌릿 zap SFX, numpy 합성 — build.py `make_zap`) → 울먹 정지컷에
"연휴라 치과도 쉬는데 어떡하죠? / 당황하지 말고 이렇게 해보세요" → Scene3 수건 감싼 냉찜질 → 엄지척
("볼 바깥 찬 찜질, 아픈 쪽으로 씹지 않기") → 엄지척 정지컷 "진통제는 설명서대로, 약을 잇몸에 직접 대지
않기" → **Scene2 볼 잡는 구간 재사용 + 정지컷**으로 "얼굴이 붓거나 열이 나면 129·119에서 문 연 병원 안내"
→ 로고 위 "원주 건강한치과는 9월 24일(목)~27일(일) 휴진 / 28일(월)부터 정상 진료" + 차임. 휴진 일정은
사용자 확인값(추측 금지 규칙은 dental-blog-autopost 참고). 3컷 모두 첫 테이크 사용(~100 크레딧).
**알려진 흠: 씬1·2 접시의 떡이 주름 잡힌 만두/군만두처럼 나왔다** — "half-moon songpyeon" + "no
dumplings"를 넣었는데도 그랬다. 다음에 송편을 화면에 둘 땐 "smooth, pleat-free, pastel-colored
songpyeon on pine needles"처럼 모양을 더 구체적으로 적을 것. **Jua 폰트에 가운뎃점 "·" 글리프가
없어서 두부(□)로 렌더됨** — 자막엔 "·" 대신 "나/또는/," 사용. 빌드: `assets/geonchi_shorts/ep8_build/build.py`.)

Content-calendar concepts to draw from live in `output/geonchi-content-calendar.html` (formats
A/B/C, 4-week plan). Track which concepts have been used so future episodes don't repeat one.
Used so far: D1(1탄 예약미루기), D12(2탄 스케일링), 3탄(양치비교, custom), 4탄(사랑니, custom),
D19(5탄 새학기검진), D5(6탄 아이스크림 시린이), D10(7탄 추석간식), 8탄(연휴 치통 응급대처, custom),
D15(9탄 가족 치통). Still unused: D3, D8,
D17, D22, D24 (치료 전후 비교라 의료광고법상 그대로는 불가 — 쓰려면 비포/애프터 빼고 재구성),
D26, D27 (D27 "사랑니는 무조건 빼야 한다?" now overlaps with 4탄 + the 2026-09-02 blog post on
the same myth — deprioritize or reframe if picked later).

`output/건치의 하루9편-가족치통.mp4` (9탄 - 가족이 "이가 좀 아픈 것 같아"라고 할 때, 캘린더 D15
공감 리액션 + 통증-상태 비례 아님 정보, 2026-09-19 제작, 40.5s. Title "가족 치통" 첫 1초.
Scene1 소파에서 밝게 통화 → Scene2 웃음이 굳고 귀 쫑긋(저주파 lub-dub thump SFX) → 걱정 정지컷
→ Scene3 손가락 들고 설명("치아는 아픈 정도랑 실제 상태가 꼭 비례하지 않아요 / 초기 충치는 거의
안 아프고, 신경까지 간 뒤엔 오히려 통증이 잠깐 사라지기도 해요") → s2 재사용 + 정지컷으로 신호 3가지
(가만히 있어도 욱신 / 밤에 더 아픔 / 씹을 때 아픔) → s3 미소 구간 재사용 "가족이 '좀 아프다'고 말할 땐,
이미 며칠 참은 거예요" → 로고 위 추석 휴진 안내 + 차임. 3컷 모두 첫 테이크 사용(~100 크레딧).
**씬2의 표정이 굳는 순간이 원본 3.35s로 늦어서 2.75s부터 잘라** 내레이션 직후(4.65s)에 오도록 맞췄다 —
반전 컷은 원본 어디서 터지는지 프레임으로 먼저 확인하고 in-point를 정할 것.
**Jua 폰트에 단따옴표 ' '(U+2018/2019)가 없어 두부(□)로 렌더됐다** (8탄의 가운뎃점 '·'와 같은 계열 문제).
쌍따옴표 " "(U+201C/201D)는 있으니 그걸 쓸 것. 이제 `build.py`의 `assert_glyphs()`가 빌드 전에
타이틀·자막 전체를 cmap과 대조해서 막으니, 새 에피소드는 그 함수를 그대로 가져갈 것.
빌드: `assets/geonchi_shorts/ep9_build/build.py`.)

`output/건치의 하루10편-공휴일진료.mp4` (10탄 - 퇴근하면 닫혀 있고 점심엔 붐비고 → 10월 공휴일 정상진료 발견,
사용자 기획, 2026-09-28 제작, 39.8s. Title "공휴일 진료" 첫 1초(타이틀이 길면 `title_png`이 자동 축소). s1 야근 중 볼 잡음 →
s2 밤길 달려가 닫힌 유리문 → s3 점심시간 꽉 찬 대기실 → s4 소파 폰 시무룩(정지컷) → 눈 반짝 "엇!"(ding SFX) → 점프.
점프 정지컷 위에 PIL로 그린 **"10월 진료 안내" 카드**(`ep10_build/card.py`, 화면 텍스트는 AI 생성 대신 오버레이로)를
띄우고 내레이션. 로고 위 10/14~18 세미나 휴진 안내. 4컷 모두 첫 테이크(~130 크레딧). 일정은 사용자 확인값:
10/3(토)·10/5(월, 대체공휴일)·10/9(금) 정상진료, 10/14(수)~10/18(일) 휴진.
빌드 `ep10_build/build.py` — **정지컷을 `-loop 1`+zoompan 대신 이미지 1장 + `zoompan d=n` + `-t`로 바꿨고, 모든
ffmpeg 호출에 timeout + taskkill /T** (전역 CLAUDE.md 규칙). 새 에피소드는 ep9가 아니라 이 스크립트를 복사할 것.
사용자 피드백으로 로고 위에 "학회 세미나로 쉬어요" + "공부를 쉬지 않는 건강한치과예요!" 추가(44.4s).
**게시 완료 (2026-09-29):** 릴스 https://www.instagram.com/reel/Dd1hUxNkqgU/ (Media ID 18038151938837178),
블로그 https://healthydentalwonju.blogspot.com/2026/09/10-10.html (`dental-blog-autopost/scripts/geonchi10-post.html`, 캡처 `blog/ep10_01~05.jpg`).
다음 게시는 캐러셀 차례(대기: ochre 임플란트 시술 후 관리).)

**Publish status update (2026-09-10):** 사용자 확인 — "시린이까지 올렸어". 6탄도 게시 완료,
1탄-6탄 전부 나감. 7탄(추석간식)도 같은 날 제작 → v2 수정 → **게시 완료** (사용자 지시로 캐러셀보다
먼저): 릴스 https://www.instagram.com/reel/DdGgkjwCaBQ/ (Media ID 18487336861100410), 블로그
https://healthydentalwonju.blogspot.com/2026/09/7-3.html (`dental-blog-autopost/scripts/geonchi7-post.html`).
**8탄(연휴치통) 게시 완료 (2026-09-14):** 릴스 https://www.instagram.com/reel/DdQAR67kVgz/ (Media ID 17945083011313522), 블로그 https://healthydentalwonju.blogspot.com/2026/09/8.html (`dental-blog-autopost/scripts/geonchi8-post.html`, 캡처 `blog/ep8_01~05.jpg`).
**9탄(가족치통) 게시 완료 (2026-09-19):** 릴스 https://www.instagram.com/reel/DdeR11Sio0A/ (Media ID 18383766148235579), 블로그 https://healthydentalwonju.blogspot.com/2026/09/9.html (`dental-blog-autopost/scripts/geonchi9-post.html`, 캡처 `blog/ep9_01~05.jpg`). 다음 에피소드는 10탄(미제작).

**정정 (2026-09-29 확인):** 블로그 연계 글은 1·4·5·7·8·9·10탄만 있다 — **2탄·3탄은 Blogger에도 네이버에도
연계 글이 없다**(아래 "1탄-5탄 ... Blogger" 문장은 틀렸다). 공개 피드에서 `<video src=...mp4>`로 확인함.

**2탄 문구 수정 (2026-09-29, 사용자 지시 — `dental-blog-autopost` 스킬의 "태그·표현 규칙" 참고):** 원본 2탄에
"어라? 하나도 안 아프네?" / "스케일링, 사실 하나도 안 아파요!"가 대사·자막으로 들어 있었다(효과 단정).
`assets/geonchi_shorts/ep2_fix/fix.py`로 수정본 `output/geonchi2_scaling_v2_개인차.mp4`(17.2s) 생성 —
8.6s 이후 옛 자막 상자 영역(y=978, h=130)만 흐림 처리 + **같은 자리·같은 크기** 새 자막 상자("어라? 생각보다 괜찮네?",
"스케일링, 생각보다 훨씬 덜 불편해요!\n(개인차 있음)"), 새 TTS("…개인차는 있어요"), 대사가 길어 11.9s에 1.8s 정지컷.
(흐림 영역을 새 상자보다 크게 잡으면 흰 로고 배경에서 회색 테두리가 두 겹으로 보였다.)
**2026-10-02 사용자 결정: "2탄 관련된 건 잊어줘. 그냥 넘어가자"** — 수정본은 게시하지 않고 원본 릴스는 그대로 둔다.
2탄 재게시·블로그 글 작성을 다시 제안하지 말 것(사용자가 먼저 꺼낼 때만).

**Publish status (as of 2026-09-03):** 1탄-5탄 published to both Instagram Reels + Blogger
companion post. **6탄's Instagram Reel was published then manually deleted by the user the same
day** — a "하지마" arrived right as the Instagram publish call completed (too late to stop it;
Instagram publishing can't be undone via API), the user asked to hold 6탄 for next week instead,
and deleted the live Reel themselves via the app. No Blogger companion post was ever made for
6탄. **6탄 is effectively back to "제작 완료, 게시 예정"** — the finished file still exists at
`output/건치의 하루6편-시린이.mp4`, just re-publish it (Instagram + Blogger this time) when the
user says to, next week or whenever they ask. Don't re-publish it unprompted.

Also a general lesson from this session: **don't log something as "발행 완료" until the publish
call has actually been made and returned success** — the Notion report and this file's status
line were both written to say 6탄 was fully published before the Instagram publish script had
even been run, which was wrong at the time it was written.

## Voice

Higgsfield custom voice "토순이-2": `voice_type: element`, `voice_id: 6d821a21-c7ea-4883-88db-cb66c9df7417`.
Model `seed_audio`. Re-check `list_voices` if the id ever 404s (voices can be recreated).

Generate each line as a **separate** TTS call (not one giant paragraph) — this makes it possible
to time-align each line to its own scene/caption. Use `generate_audio_batch` for 2-12 lines at once.

TTS output ALWAYS has variable leading/trailing silence, sometimes 1-2s of it, and any "..."
in the prompt inserts a long dramatic pause (0.7-1.7s) — regenerate with fewer/no ellipses if a
line comes back far longer than its natural speech would need. Workflow per line:
1. `ffmpeg -i line.wav -af silencedetect=noise=-35dB:d=0.12 -f null -` → read the printed
   `silence_start`/`silence_end` pairs to find where real speech starts and ends.
2. `atrim=<start>:<end>,asetpts=PTS-STARTPTS` to cut the dead air.
3. `atempo=X` (typically 1.1-1.35) to fit the line into its scene's time budget without sounding
   too rushed or too slow. Never exceed ~1.4x or it starts sounding chipmunk-y.

## Video generation (new scenes)

Model: `seedance_2_5`, `mode: "omni_reference"` (required — plain `image` role errors with
"mode 't2v' does not accept reference media"), `medias: [{value: <uploaded_ref_media_id>,
role: "image_references"}]`, `aspect_ratio: "9:16"`, `generate_audio: false` (we add our own
narration/SFX). Cost ≈32.5 credits per 5s clip — check with `get_cost:true` before a batch if
unsure of current pricing. Use `generate_video_batch` to submit all scenes for an episode in
parallel (one `index` per scene), then `jobs_wait` — video jobs take 3-8+ minutes, so poll with
`ScheduleWakeup` (60-100s intervals) rather than blocking synchronously.

Upload the reference image fresh each session via `media_upload` → curl PUT → `media_confirm`
(media_ids don't persist across sessions/uploads). Use `assets/geonchi_shorts/tosuni_reference.jpg`.

Prompt pattern per scene: re-describe the character fully every time ("a cute fluffy white
bunny character with pink cheeks and a small blue toothbrush clip on its head") plus the
scene's specific action/setting/expression. Keep the art style phrase consistent across scenes
and across episodes: "cute 3D pixar-like render style". Generated clips come back ~5s each —
trim ~0.2-0.3s off the front (avoids a morphing/settling first frame) to the desired scene
length with `-ss <in> -t <dur>`.

## Structure template

1. **Setup** (~4s): the relatable everyday beat (booking confidently, ignoring a reminder, etc.)
2. **Turn** (~4-4.5s): the comedic reversal/anxiety beat — give this one slightly more time
3. **Payoff** (~4s, can split into 2 lines): relief + the reassurance message (this is the one
   line that should land near-verbatim from the content-calendar's suggested CTA/안심 멘트)
4. **Logo outro** (~3s): static `geonchihan_chikwa_logo.png`, held via
   `ffmpeg -loop 1 -i logo.png -t 3.0 -vf "fade=t=in:st=0:d=0.3,fps=24"` (NOT extracted from an
   old episode's fade — that region dips dark/gray mid-transition; a fresh static hold from the
   clean PNG avoids that). Chime SFX starts right as the outro begins or right after the last
   narration line ends, whichever is later, and must finish before the video's final ~0.3-0.5s.

Concatenate scenes with the ffmpeg concat demuxer (`-f concat -safe 0`, re-encode — don't stream
copy across differently-generated sources).

## Episode title overlay (added 2026-08-30)

Every episode also gets a short punchy title card text (not the series name "건치의 하루" —
a short 2-4 char label naming *that episode's* theme, e.g. "사랑니", "양치", "예약미루기 달인"),
Jua font, white fill with `borderw=6:bordercolor=black@0.7`, `fontsize=150`, horizontally
centered, `y=350`. Applies across all 3 story scenes but must be turned off during the logo
outro (`enable='between(t,0,<logo_start_time>)'`) — the white fill is only visible against the
black border on the live-action scenes; over the white logo card background it becomes an
illegible hollow outline.

## Captions

**Rendering method (2026-08-31): use PIL, not ffmpeg drawtext.** On this machine ffmpeg's
`drawtext` filter segfaults unconditionally — with or without a fontconfig config file, with any
font directory (even one containing only Jua-Regular.ttf), with `text_shaping=0`, with plain ASCII
text. It's a crash in this ffmpeg build's font/text-shaping stack, not a prompt or config mistake —
don't waste time re-diagnosing it. The working approach: for each caption/title, render a full
720x1280 transparent RGBA PNG in Python (`PIL.ImageDraw`, `ImageFont.truetype` on the Jua ttf
directly — no fontconfig involved) with the box + text already baked in, then composite each one
onto the picture-locked video via ffmpeg's `overlay` filter with its own
`enable='between(t,START,END)'` window (chain multiple `overlay` calls, one per caption/title).
`ImageFont.truetype(path, size)` + `draw.textbbox` for centering + `draw.text(..., stroke_width=,
stroke_fill=)` for the title's outline covers everything drawtext would have done.

Jua font (`assets/geonchi_shorts/fonts/Jua-Regular.ttf`), white text, semi-transparent black box
(`color=black@0.55`, NOT fully opaque — that reads as a harsh block; fully transparent-less
0.55 was confirmed as the right balance by the user). Box: `x=0:y=978:w=720:h=130` for one
line (`fontsize` 44-50, text `y=1018-1020`), taller (`h=185`, `y=940`) if a caption needs two
lines.

**Critical sync rule** (learned the hard way across 1탄/2탄 revisions): the caption's
`enable='between(t,START,END)'` window must match the *actual trimmed+tempo'd narration audio's*
start/end for that line — not the underlying video scene's boundaries. Compute audio timings
first, then set caption windows to those same numbers. Never leave a caption box visible with no
text in it (no orphan `drawbox` — every box must be paired 1:1 with the text it holds and the
same enable window), and never show a box+caption while a *different* line is being spoken.

If reusing/editing an EXISTING baked video that already has its own burned-in captions in a
different font/design that need removing: don't paint a flat opaque box over the whole caption
band (it's fine for a spot you'll cover with new text, but for a spot you want just *emptied*
— no caption, no box — instead crop that tight region, `boxblur` it heavily, and overlay it
back at the same coordinates. That erases the old text without leaving a visible rectangle.
Fresh Higgsfield-generated scenes don't have this problem — they have no baked captions to begin
with.

## SFX

Higgsfield's audio tool is TTS-only — it explicitly refuses music/SFX prompts. For crunch/chew,
heartbeat, chime, etc., synthesize directly:
- **Chime/cute stinger**: 2-3 short sine tones (e.g. 1046→1568→2093 Hz), each with a fast
  `afade=t=out` decay, layered with small `adelay` offsets via `amix`.
- **Crunch/crackle**: numpy — bandpass-filtered noise bursts (FFT mask to a frequency band,
  `irfft` back) with fast exponential decay envelopes, layered as several micro-clicks per
  "bite" plus a low sine thump underneath for body. Flat/simple repeated noise bursts sound
  fake and were rejected once already — favor irregular timing/amplitude (`rng.uniform`) over
  a metronomic pattern.
- **Heartbeat/tension**: paired low sine thumps (~70-90Hz, ~90ms, sharp decay) at irregular
  "lub-dub" intervals, optionally accelerating slightly across the scene.

Mix everything with one `anullsrc`-based base track + `adelay`/`amix`, matching the full video
duration, then mux onto the picture-locked video (`-map 0:v -map 1:a -c:v copy -c:a aac -shortest`).

## Process checklist for a new episode

1. Ask the user (briefly, via AskUserQuestion) which content-calendar concept to use if not
   specified — don't silently reuse a beat from a prior episode.
2. Upload `tosuni_reference.jpg`, write 3 scene prompts, submit `generate_video_batch`.
3. While waiting (schedule wakeups, don't block): draft the narration lines per scene.
4. Once video jobs land: download, trim, generate/trim/tempo the narration lines, synthesize SFX.
5. Concat scenes + fresh logo outro. Render captions (sync rule above). Mix audio. Mux final.
6. Extract a couple of verification frames at scene-transition and caption-transition timestamps
   before sending — this has caught a wrong logo frame and caption ghosting in past episodes.
7. Send the file with `SendUserFile`, and briefly log the new episode + concept used at the
   bottom of this file's "Past episodes" list so the next session doesn't repeat it.
8. **Standing rule (2026-08-28, Threads dropped same day): every finished episode also gets
   published**, not just handed to the user — Instagram Reels + a Blogger post, via the
   `dental-blog-autopost` skill (that skill owns the credentials, scripts, and the
   Instagram-hashtag rules — read it before publishing, don't improvise the caption style here).
   Threads was scoped in and then explicitly canceled by the user the same day (Meta app was
   created but OAuth/publishing was never finished) — don't resume it unless asked again.

`output` 없이 `assets/geonchi_shorts/ep11_build/ep11_v2.mp4` (11탄 - 내일은 한글날, 치과도 쉬겠죠? → 한글날 정상진료,
custom(사용자 선택 "한글날 정상진료 짧은 편"), 2026-10-08 제작, 17.2s). **새 영상 생성 0크레딧** — 10탄 `s4.mp4`(소파 시무룩 →
눈 반짝 → 점프)만 재사용하고 TTS 4줄만 새로 생성(`ep11_build/build.py`, 10탄 build.py 복사본). Title "한글날 진료" 첫 1초,
"10/9 (금) 한글날 정상진료" PIL 카드(진료시간은 카드에 안 넣음). **짧은 공지형 에피소드는 기존 씬 재사용이 가장 싸다.**
**사용자 지시: 휴진(10/14~18 세미나) 얘기는 넣지 말 것** — v1(`ep11_v1_휴진포함.mp4`)에는 로고 구간에 휴진 안내를 넣었다가
이미 게시된 뒤 사용자가 "휴진 얘기는 하지말고"라고 해서 v1 릴스를 사용자가 앱에서 삭제하고 v2로 재게시했다.
**게시 완료 (2026-10-08):** 릴스 https://www.instagram.com/reel/DeOfpQjjcIu/ (Media ID 18409754710093258),
블로그 https://healthydentalwonju.blogspot.com/2026/10/11.html (`dental-blog-autopost/scripts/geonchi11-post.html`, 캡처 `blog/ep11_01~04.jpg`).
블로그에 진료시간(10/9 10:00–19:00, 점심 13–14시 / 화·목 21시까지 / 토 10–14시)은 10탄 글에 이미 공개된 값을 재사용.
**교훈: 인스타 게시는 취소 불가이므로 "띄워줘/올려줘"를 받아도, 사용자가 아직 영상을 보지 않았다면(파일 경로를 알려주고
재생기로 열어준 뒤) 한 번 더 확인하고 올린다.** 이번엔 만든 영상을 보여주기 전에 올려버렸다.

**12탄(술자리 후 치아관리, 캘린더 D26) 게시 완료 (2026-10-10):** Media ID 18007011404785105. 21.7s, 빌드 `assets/geonchi_shorts/ep12_build/build.py`(캡션 `caption.txt`). s1 귀가·s3 양치 컷은 첫 테이크 사용. **s2(깨어나는 컷)는 seedance 3회 연속 failed(과금 없음) → s1 마지막 프레임 정지컷으로 대체**, "앗!" 대사 제외. 휴진·진료시간 언급 없음. 블로그 연계 글은 아직 없음. 다음 게시는 캐러셀(green).

**13탄(위장약 복용과 임플란트 Q&A) 게시 완료 (2026-10-13):** 릴스 https://www.instagram.com/reel/DeZyLFOj6Fs/ (Media ID 17960315379228006). 37.8s, 빌드 `assets/geonchi_shorts/ep13_build/build.py`, 캡션 `caption.txt`.
건치 질문 + "원장님" 답변 구조. 원장님은 **실제 사진을 빼고(사용자 지시) Typecast 남성 목소리(Jaehun) + "원장님" 이름표 + 자막**으로만 표현, 하단에 상시 "AI 캐릭터를 활용한 가상 상황, 일반적인 건강정보" 표기. 실제 인물 사진·AI 합성/보정은 쓰지 말 것(의료인 오인 소지).
컷 4개: s1·s2는 1차 failed → 부드러운 프롬프트로 재생성(과금 없음), 총 ~130 크레딧. 대사는 Codex 더블체크 반영(PPI 연관성 보고 ≠ 인과 확정, 임의 중단 금지). 인스타 사전심의 대상 여부는 병원 확인 필요(미확인). 휴진·진료시간 언급 없음.
다음 순서: 캐러셀(대기: green 치실·치간칫솔 `floss_interdental_checklist`, 제작 완료·미발행).


**14탄(치아 미백하면 약해진다? 팩트체크, 캘린더 D22) 게시 완료 (2026-10-24):** 릴스 https://www.instagram.com/reel/De3lhRMkxel/ (Media ID 18120742841000635). 상시 AI 표기 문구는 영상에서 뺌(사용자 결정, 의료인/실제 인물 없음), 캡션에 일반 건강정보 안내만.** 28s, 빌드 `assets/geonchi_shorts/ep14_build/build.py`, 캡션 `caption.txt`. 컷 2개(s1 거울, s3 엄지 설명) + 각 마지막 프레임 정지컷, 총 ~100 크레딧, 첫 테이크. Codex 검토 반영: 안전성 단정("정해진 방법이면 약해지지 않는다") 금지, 미백이 "표면 착색만"이라는 서술 금지(내부 색에도 작용), 시림/잇몸 자극 명시, 검진 먼저. 상시 AI 캐릭터 표기. 인스타 사전심의 대상 여부 미확인.
다음 순서: 캐러셀(차기 팔레트 wine, 주제 미정). 미사용 캘린더: D3, D8, D17, D24(전후비교라 재구성 필요), D27.


**15탄(스케일링 자주 하면 시려진다? 팩트체크, 캘린더 D17) 제작 완료·미게시 (2026-11-05):** `assets/geonchi_shorts/ep15_build/ep15_v1.mp4` (32.0s), 빌드 `ep15_build/build.py`, 캡션 `caption.txt`. 컷 2개(s1 걱정, s3 설명)+정지컷, ~65 크레딧, 첫 테이크. 대사: 스케일링이 이를 깎아서 시린 게 아님 / 치석 덮였던 부분 드러나며 일시적 시림 가능 / 치석 방치 시 잇몸 염증 악화 가능 / 만 19세 이상 연 1회 건강보험 / 시림 지속 시 검진. 사용자 확인 후 게시할 것(인스타 취소 불가). 주의: build.py는 fontTools 필요(`pip install fonttools`), `python -I`로 돌리면 못 찾음. 새 build.py를 heredoc로 생성하면 `\n`이 실제 줄바꿈으로 깨지니 Edit/Write 도구로 쓸 것.

**15탄 게시 완료 (2026-11-05):** 릴스 https://www.instagram.com/reel/DfWBnH4k63j/ (Media ID 17955727089282658), 블로그 `dental-blog-autopost/scripts/geonchi15-post.html`, 캡처 `blog/ep15/`. 사용자가 영상 재생 후 "건치 올려줘"로 승인. 다음 순서: 캐러셀(green 치실·치간칫솔 대기).


**19탄(겨울철 찬 공기 시림, custom) 제작 완료·미게시 (2026-12-09):** `assets/geonchi_shorts/ep19_build/ep19_v1.mp4` (28.6s), 빌드 `build.py`, 캡션 `caption.txt`. 컷 2개(s1 눈길 찌릿, s3 설명)+정지컷, ~65 크레딧, 첫 테이크. 사용자 재생 확인 후 게시할 것. 다음 캐러셀: green 치실·치간칫솔(제작 완료·미발행).


**20탄(임플란트 주위점막염·주위염 관리, custom) 제작 완료·미게시 (2026-12-09):** `assets/geonchi_shorts/ep20_build/ep20_v1.mp4` (46.0s), `build.py`, `caption.txt`. 사용자 요청 "의학적인 일반 상식으로" 반영해 점막염/주위염 구분·통증 적음·위험요인·치실·정기검진 포함. 컷 2개(소파/욕실)+정지컷, ~65 크레딧. 19탄(겨울 시림)과 둘 다 사용자 재생 확인 후 게시. 18탄과 주제 겹치지 않게 회복기 아닌 장기 관리로 구성.


**20탄 게시 완료 (2026-12-09):** 릴스 https://www.instagram.com/reel/DguBsvouy7q/ (Media ID 18134756963512862), 블로그 `dental-blog-autopost/scripts/geonchi20-post.html`, 캡처 `ep20_build/blog/`. 사용자 "임플란트 관리 건치 영상 올려줘"로 승인. 캐러셀(치실·치간칫솔 green) 먼저 12/9 발행 https://www.instagram.com/p/DguBhVVEimq/. 19탄(겨울 시림)은 제작 완료·미게시, 다음 순서는 캐러셀.


**19탄 게시 완료 (2026-12-11):** 릴스 https://www.instagram.com/reel/DgznNGcRr2v/ (Media ID 18067630376528141), 블로그 `dental-blog-autopost/scripts/geonchi19-post.html`, 캡처 `ep19_build/blog/`. 사용자 "19탄 올려줘"로 승인. 다음 게시는 캐러셀.

**21탄(양치해도 나는 입냄새, custom) 제작 완료·미게시 (2026-12-14):** `assets/geonchi_shorts/ep21_build/ep21_v1.mp4` (36.3s), `build.py`, `caption.txt`. 컷 2개(욕실 양치·설명)+정지컷, ~65 크레딧, 첫 테이크. 함께 만든 캐러셀: 이갈이·이 악물기(navy 8장) `assets/instagram_carousels/bruxism_checklist/` (`scripts/gen-bruxism-carousel.py`), 미발행. 둘 다 사용자 확인 후 게시.
2026-12-14 사용자 "입냄새 관련된걸로 해줘": 21탄 짝 캐러셀을 `assets/instagram_carousels/bad_breath_checklist/` (navy 8장, `scripts/gen-bad-breath-carousel.py`)로 다시 제작, 미발행. 이갈이 캐러셀은 다음 차례용으로 보관.
2026-12-14 발행: 입냄새 캐러셀 https://www.instagram.com/p/Dg6UP_FGBjJ/ (Media ID 18117046685227859), 치과지식 페이지 추가(커밋 22b70a7 푸시). 카카오 소식은 브라우저 연결 안 돼 미게시. 21탄 영상은 미게시(다음 게시 후보).

**21탄 게시 완료 (2026-12-15):** 릴스 Media ID 18380006836242237, 블로그 `scripts/geonchi21-post.html`, 캡처 `ep21_build/blog/`. 사용자 "건치영상 업로드 해줘"로 승인. 카카오 소식(영상·캐러셀)은 미게시. 다음 게시는 캐러셀(이갈이 대기).

**22탄(사랑니는 꼭 빼야 할까, custom, 학술적 톤) 제작 완료·미게시 (2026-12-17):** `assets/geonchi_shorts/ep22_build/ep22_v1.mp4` (38.9s), `build.py`, `caption.txt`. 컷 2개(소파/테이블)+정지컷, ~65 크레딧, 첫 테이크. 함께 만든 캐러셀: 잇몸 출혈 치은염·치주염(wine 8장) `assets/instagram_carousels/gum_bleeding_checklist/` (`scripts/gen-gum-bleeding-carousel.py`), 미발행. **2026-12-17 사용자 지시: "유익하고 의학적인 정보로", "좀 학식적인 것으로" — 용어·검사 방법 등 학술적 설명을 늘릴 것.** 미발행 캐러셀 대기: 이갈이(navy, bruxism_checklist), 잇몸 출혈(wine). 입냄새 캐러셀은 인스타 발행·카카오 미게시.
2026-12-17 발행: 잇몸 출혈 캐러셀(wine) https://www.instagram.com/p/DhCKpLgGIN6/ (Media ID 18164357941506634), 치과지식 페이지 추가(커밋 1c23e91 푸시). 카카오 소식 미게시. 다음 게시는 건치 22탄 영상(ep22_v1.mp4). 이갈이 캐러셀은 대기.

**22탄 게시 완료 (2026-12-18):** 릴스 https://www.instagram.com/reel/DhEowxFtoQK/ (Media ID 18176153887472798), 블로그 https://healthydentalwonju.blogspot.com/2026/12/22.html (`scripts/geonchi22-post.html`, 캡처 `ep22_build/blog/`). 사용자 "건치 올려줘"로 승인. 카카오 소식은 미게시(로그인 필요). 다음 게시는 캐러셀(이갈이 navy 대기).

**23탄(자는 동안 이갈이와 마우스피스, custom) 제작 완료·미게시 (2026-12-22):** `assets/geonchi_shorts/ep23_build/ep23_v1.mp4` (37.7s), `build.py`, `caption.txt`. 사용자가 인스타 릴스 https://www.instagram.com/reels/Dfr4kGTRa_D/ (의인화한 이빨들이 밤새 이갈이, 마우스피스로 진정되는 외부 영상)를 참고하라고 해서 같은 주제(수면 이갈이+구강 내 장치)로 건치 캐릭터·원본 장면으로 새로 제작(복제 아님). 컷 2개(수면/마우스피스 설명)+정지컷, ~65 크레딧. 함께 만든 캐러셀: 수면 이갈이·마우스피스(ochre 8장) `assets/instagram_carousels/bruxism_splint_checklist/` (`scripts/gen-bruxism-splint-carousel.py`), 미발행. 기존 navy `bruxism_checklist`와 주제가 겹쳐 대체함(발행 안 함). 게시 대기: 잇몸·입냄새 카카오 소식 미게시, 23탄 영상, ochre 캐러셀.
2026-12-22 사용자 피드백 반영: 23탄·ochre 캐러셀 모두 "마우스피스는 마찰을 줄여 치아 보호에 도움이 될 수 있다"로 마무리(한계 문구로 끝내면 내원 유도가 끊김). 단정 표현(효과 보장)은 피하고 "도움이 될 수 있다"까지만. 앞으로 장치·시술 소재도 한계로 끝내지 말고 이점(조건부)+상담 안내로 끝낼 것.

**23탄·이갈이 캐러셀 게시 완료 (2026-12-22):** 캐러셀(ochre) https://www.instagram.com/p/DhPlZBOgfwo/ (Media ID 18104483258106993, 치과지식 페이지 추가·커밋 035f719 푸시), 릴스 https://www.instagram.com/reel/DhPlebyTxdV/ (Media ID 18017811359768061), 블로그 https://healthydentalwonju.blogspot.com/2026/12/23.html (`scripts/geonchi23-post.html`). 사용자 "캐러셀 먼저 올리고, 건치 영상 올려줘"로 승인. 카카오 소식 3건(입냄새·잇몸 출혈 캐러셀, 이갈이 캐러셀 포함 총 3개 + 영상 22·23탄)은 로그인 필요로 미게시. 다음 게시는 캐러셀.

**24탄(연말 입속 마무리·스케일링/검진, custom) 제작 완료·미게시 (2026-12-23):** `assets/geonchi_shorts/ep24_build/ep24_v1.mp4` (34.3s), `build.py`, `caption.txt`. 컷 2개(달력/설명)+정지컷, ~65 크레딧. 짝 캐러셀(green 8장 `yearend_checkup_checklist`) 12/23 발행 https://www.instagram.com/p/DhSgTuygT21/ (Media ID 17940054879409852, 치과지식 추가·커밋 961e898 푸시). **사용자 지시: 24탄 영상은 2026-12-24(내일) 업로드** — 인스타 릴스+블로그(`geonchi24-post.html` 작성 필요). 올리기 전 재생 확인 여부 재확인. 카카오 소식 미게시.

**24탄 게시 완료 (2026-12-28, 월 — 정기 루틴 첫날):** 릴스 Media ID 18125563393952857, 블로그 `scripts/geonchi24-post.html`(캡처 `ep24_build/blog/ep24_01~04.jpg`). 사용자 "오늘 월요일은 지금 바로 해서 올리자"로 승인. 카카오 소식 미게시. **이후 월·목 영상/화·금 캐러셀 08:00 자동 게시 — `.claude/skills/daily-posting-routine/SKILL.md` 참고.** 다음은 화요일 캐러셀(navy).

**루틴 누락 보충 (2026-12-30):** 12/29(화) 자동 실행은 한글 프롬프트가 PowerShell 5.1 인자 인코딩에서 깨져 게시 없이 끝남(로그 `dental-blog-autopost/logs/daily-2026-12-29.log`). 러너를 ASCII 프롬프트+`RUN.md` 방식으로 수정. 놓친 화요일 캐러셀을 12/30에 보충 발행: 충치 진행 단계(navy) https://www.instagram.com/p/DhktKz7FBxs/ (Media ID 18159038056504251), 치과지식 페이지 추가. 다음: 12/31(목) 건치 영상 25탄.

**25탄(아이 첫 어금니 6세 구치·치아 홈 메우기, custom) 게시 완료 (2026-12-31, 목 — 정기 루틴):** 릴스 Media ID 18158931403513048, 블로그 `scripts/geonchi25-post.html`(캡처 `ep25_build/blog/`). 38.2s, 컷 2개+정지컷, ~65 크레딧, 첫 테이크. 카카오 소식 미게시. 다음은 금요일 캐러셀(wine).

**캐러셀 발행 (2027-01-01, 금 — 정기 루틴):** 치아 균열·균열치 증후군(wine, 8장 `cracked_tooth_guide`) https://www.instagram.com/p/DhoXDxcExgY/ (Media ID 18065102672804822), 치과지식 추가·커밋 361ea3e. 카카오 소식 미게시. 다음은 월요일 건치 영상, 다음 캐러셀 팔레트는 ochre.

**26탄(새해 인사·원주 건강한치과 어필, custom) 제작 완료·미게시 (2027-01-01):** `assets/geonchi_shorts/ep26_build/ep26_v1.mp4` (30.0s), `build.py`(ep25 복사+`patch.py`), `caption.txt`. 사용자 요청 "새해 복 많이 받으세요 영상, 원주에선 건강한치과~ 구강관리·입가 주름관리·임플란트" 반영. 한복 입은 건치 컷 2개(세배/엄지)+정지컷, ~65 크레딧, 첫 테이크. 표현은 "상담"까지만(효과·최상급 없음, "원주에선, 건강한치과!"는 브랜드 슬로건). 사용자 재생 확인 후 게시.

**26탄 게시 완료 (2027-01-01):** 릴스 Media ID 18620084263070625, 블로그 `scripts/geonchi26-post.html`(캡처 `ep26_build/blog/`). 사용자 "새해 영상 인스타랑 블로그에 올려줘"로 승인. 카카오 소식 미게시(영상은 사용자 수동). 다음 정기: 월요일 영상(새로 제작 필요), 화요일 캐러셀 ochre.
