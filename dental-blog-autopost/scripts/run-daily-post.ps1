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

# 프롬프트는 ASCII만 사용 (PowerShell 5.1 인자 인코딩이 한글을 깨뜨림 — 2026-12-29 첫 실행 실패 원인). 한글 지침은 RUN.md 파일에서 읽게 한다.
$kindEn = if ($kind -like '*영상*') { 'VIDEO' } else { 'CAROUSEL' }
$prompt = "Scheduled run on $($today.ToString('yyyy-MM-dd')). Today's content type: $kindEn. Read .claude/skills/daily-posting-routine/RUN.md with the Read tool and follow it exactly. Unattended: ask no questions."

"[$($today)] 시작: $kind" | Out-File $log -Append -Encoding utf8
Set-Location $repo
$errFile = "$log.err"
$p = Start-Process -FilePath 'claude' -ArgumentList @(
  '-p', ('"' + $prompt + '"'),
  '--permission-mode', 'acceptEdits',
  '--allowedTools', '"Bash,PowerShell,Read,Write,Edit,Glob,Grep,Skill,WebFetch,mcp__claude_ai_Higgsfield__*"'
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
