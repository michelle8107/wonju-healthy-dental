---
name: daily-posting-routine
description: 원주 건강한치과 정기 게시 루틴 — 월·목 건치 영상, 화·금 캐러셀, 매 08:00 자동 게시. 사용자가 "루틴", "정기 게시", "오늘 올릴 차례", "아침 8시 게시"를 말하거나, 스케줄러(run-daily-post.ps1)가 이 스킬로 실행될 때 사용.
---

# 정기 게시 루틴 (2026-12-28 사용자 지시로 시작)

## 일정 (요일 → 콘텐츠, 매일 08:00)
| 요일 | 콘텐츠 |
|---|---|
| 월 | 건치 영상(릴스) |
| 화 | 캐러셀 |
| 수 | 없음 |
| 목 | 건치 영상(릴스) |
| 금 | 캐러셀 |
| 토·일 | 없음 |

사용자 지시: "내가 말 안 해도 아침 8시에 꼭 올려." → **이 루틴으로 실행될 때는 게시 전 확인 질문을 하지 않는다**
(인스타 게시 취소 불가 규칙의 예외는 이 정기 루틴에 한해 사용자가 미리 승인한 것). 단, 아래 안전 점검을 통과해야 한다.

## 실행 순서
1. 오늘 요일 확인. 수·토·일이면 아무것도 안 하고 종료.
2. **이미 만들어 둔 미게시 콘텐츠가 있으면 그것부터** 쓴다 (`assets/geonchi_shorts/epNN_build/epNN_v1.mp4`가 있고
   geonchi-shorts SKILL.md에 "게시 완료"가 없는 것 / `assets/instagram_carousels/*`에 `caption.txt`는 있고 발행 기록이 없는 것).
   없으면 새로 제작:
   - 영상: `geonchi-shorts` 스킬 절차(Higgsfield seedance_2_5, 컷 2개+정지컷, ~65 크레딧, 첫 테이크만, 추측성 재생성 금지).
   - 캐러셀: `dental-blog-autopost` 스킬의 캐러셀 절차. 팔레트 순환 green → navy → wine → ochre → green…
     (직전 캐러셀 팔레트 확인: yearend_checkup = green, 다음은 navy).
3. 주제 선정: 최근 게시 주제(SKILL.md 기록, Redis `dental-blog:recent-topics`, `knowledge/carousels.json`)와
   겹치지 않게. 톤은 **학술적·의학적**(용어·검사 방법 포함, 치관주위염/치주탐침 검사 식).
4. 게시:
   - 영상: `publish-instagram.mjs` → 블로그 `geonchiNN-post.html` + `publish-geonchi-post.mjs`(라벨 "건치의 하루,구강관리").
   - 캐러셀: `publish-instagram-carousel.mjs` → `knowledge/carousels.json` 맨 앞에 추가 →
     `PYTHONIOENCODING=utf-8 python knowledge/build.py` → 커밋·푸시 → Redis 최근 주제 push.
5. 카카오 소식은 크롬 확장(건강한치과 브라우저, Connect 클릭 필요) 의존이라 **무인 실행에서는 시도하지 않는다.**
   로그에 "카카오 미게시"로 남기고, 사용자가 다음에 말하면 올린다(맵 OFF, 영상만 AI 표시 ON, 영상 업로드는 사용자 수동).
6. 기록: `geonchi-shorts/SKILL.md` 하단에 게시 완료(URL·Media ID) 한 줄, 캐러셀이면 커밋 해시도.
7. 마무리 점검: ffmpeg/python 등 남은 프로세스, 메모리 수십 GB 사용 프로세스 확인 → 있으면 종료/보고.

## 안전 규칙 (반드시)
- 전역 CLAUDE.md의 ffmpeg/subprocess 규칙: `-loop 1`+zoompan 금지, 모든 subprocess에 timeout, 트리 종료(`taskkill /T /F`).
- 의료광고법: 효능 보장·전후 비교·후기·가격/할인·최상급 금지. "안 아파요" 금지(덜 불편, 개인차).
- 마스코트는 "건치"(토순이 아님), "소아 진료". 태그에 #원주치과추천 금지.
- 장치·시술은 한계로 끝내지 말고 "도움이 될 수 있어요"+상담 안내로 마무리(단정 금지).
- 비밀번호·토큰 입력 금지. `.env.local` 커밋 금지.
- **중단 조건**(게시하지 말고 로그에 사유 기록): Higgsfield 잔액 부족/생성 실패 2회, 프레임·슬라이드 눈 확인에서 겹침·잘림 발견 후 수정 실패,
  인스타 토큰 오류. 실패해도 재시도 폭주 금지(크레딧 절약).
- 새 크레딧 지출은 영상 1건당 ~65 크레딧 한도 안에서만.

## 스케줄러
- `dental-blog-autopost/scripts/run-daily-post.ps1`이 요일을 보고 `claude -p`를 headless로 호출한다(타임아웃 90분, 프로세스 트리 종료, 로그 `dental-blog-autopost/logs/daily-YYYY-MM-DD.log`).
- Windows 작업 스케줄러 작업 이름: `Geonchi-Daily-Post` (월·화·목·금 08:00, 놓치면 PC 켜진 직후 실행, 절전 해제 요청).
- PC가 꺼져 있거나 로그아웃 상태면 실행되지 않는다. 확인: `schtasks /query /tn Geonchi-Daily-Post /v /fo list`.
- 중지/삭제: `schtasks /delete /tn Geonchi-Daily-Post /f`.

## 게시 이력 (이 루틴으로 올린 것)
- 2026-12-28(월) 건치 24탄: 릴스 Media ID 18125563393952857, 블로그 `geonchi24-post.html`. 카카오 미게시.
- 2026-12-31(목) 건치 25탄: 릴스 Media ID 18158931403513048, 블로그 `geonchi25-post.html`. 카카오 미게시.
