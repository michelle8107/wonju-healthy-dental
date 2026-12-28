# 정기 게시 러너: 월·목 건치 영상, 화·금 캐러셀. 작업 스케줄러가 매일 08:00에 호출한다.
# 규칙: timeout + 프로세스 트리 종료 + 종료 후 잔여 프로세스 점검 (전역 CLAUDE.md)
$ErrorActionPreference = 'Continue'
$repo = 'D:\OneDrive\Claude_Dental Clinic'
$logDir = Join-Path $repo 'dental-blog-autopost\logs'
New-Item -ItemType Directory -Force $logDir | Out-Null
$today = Get-Date
$log = Join-Path $logDir ("daily-{0}.log" -f $today.ToString('yyyy-MM-dd'))

switch ([int]$today.DayOfWeek) {
  1 { $kind = '건치 영상(릴스)' }
  4 { $kind = '건치 영상(릴스)' }
  2 { $kind = '캐러셀' }
  5 { $kind = '캐러셀' }
  default { "[$($today)] 게시 요일 아님, 종료" | Out-File $log -Append -Encoding utf8; exit 0 }
}

$prompt = @"
오늘은 $($today.ToString('yyyy-MM-dd (dddd)'))이고 정기 게시 루틴 실행이다. 오늘 콘텐츠: $kind.
.claude/skills/daily-posting-routine/SKILL.md 를 Skill 도구로 읽고 그대로 따라 인스타그램(+블로그/치과지식 페이지)에 게시하라.
사용자에게 질문하지 말고(무인 실행), 안전 규칙의 중단 조건에 걸리면 게시하지 말고 사유를 출력하라.
카카오 소식은 시도하지 말 것. 끝나면 게시 URL·Media ID·사용 크레딧을 요약하라.
"@

"[$($today)] 시작: $kind" | Out-File $log -Append -Encoding utf8
Set-Location $repo
$errFile = "$log.err"
$p = Start-Process -FilePath 'claude' -ArgumentList @(
  '-p', $prompt,
  '--permission-mode', 'acceptEdits',
  '--allowedTools', 'Bash', 'PowerShell', 'Read', 'Write', 'Edit', 'Glob', 'Grep', 'Skill', 'WebFetch',
  'mcp__claude_ai_Higgsfield__*'
) -WorkingDirectory $repo -NoNewWindow -PassThru `
  -RedirectStandardOutput "$log.out" -RedirectStandardError $errFile

if (-not $p.WaitForExit(90 * 60 * 1000)) {
  "[$(Get-Date)] 90분 초과 → 프로세스 트리 종료" | Out-File $log -Append -Encoding utf8
  & taskkill /T /F /PID $p.Id | Out-Null
}
Get-Content "$log.out" -ErrorAction SilentlyContinue | Out-File $log -Append -Encoding utf8
"[$(Get-Date)] 종료 코드: $($p.ExitCode)" | Out-File $log -Append -Encoding utf8

# 잔여 프로세스 점검: ffmpeg 잔존 또는 메모리 4GB 초과 프로세스
$left = Get-Process ffmpeg -ErrorAction SilentlyContinue
if ($left) { $left | Stop-Process -Force; "ffmpeg 잔존 프로세스 종료: $($left.Id -join ',')" | Out-File $log -Append -Encoding utf8 }
$heavy = Get-Process | Where-Object { $_.WorkingSet64 -gt 4GB } | Select-Object Name, Id, @{n='GB';e={[math]::Round($_.WorkingSet64/1GB,1)}}
if ($heavy) { "메모리 4GB 초과: " + ($heavy | Out-String) | Out-File $log -Append -Encoding utf8 }
